"""
SEARCH PLACES 
    GEOAPIFY API 
        GEODECODING 
        PLACES 

2 API CALLS -> GEOCODING , PLACES 
GEOCODING -> CONVERTS MATHERAN INTO LATITUDE , LONGITUDE 
PLACES -> The Places API supports geographical filters using a circle:
filter=circle:longitude,latitude,radius
"""

import os
import requests

from dotenv import load_dotenv
from langchain.tools import tool
from pydantic import BaseModel, Field

load_dotenv()

GEOAPIFY_API_KEY = os.getenv("GEOAPIFY_API_KEY")


class AttractionInput(BaseModel):

    destination: str = Field(
        description="Travel destination including city and country"
    )

    interests: list[str] = Field(
        description="User interests like nature, photography, viewpoints"
    )

    radius: int = Field(
        default=10000,
        description="Search radius in meters",
        ge=1000,
        le=50000
    )


@tool(args_schema=AttractionInput)
def search_attractions(
    destination: str,
    interests: list[str],
    radius: int = 10000
) -> dict:
    """
    Discover real-world tourist attractions using Geoapify.
    """

    if not GEOAPIFY_API_KEY:
        return {
            "status": "error",
            "message": "Geoapify API key is missing"
        }

    try:

        # STEP 1: GEOCODING

        geocode_url = "https://api.geoapify.com/v1/geocode/search"

        geo_response = requests.get(
            geocode_url,
            params={
                "text": destination,
                "format": "json",
                "apiKey": GEOAPIFY_API_KEY
            },
            timeout=15
        )

        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if not geo_data.get("results"):

            return {
                "status": "error",
                "message": "Destination not found"
            }

        location = geo_data["results"][0]

        latitude = location["lat"]
        longitude = location["lon"]

        # STEP 2: PLACES SEARCH

        places_url = "https://api.geoapify.com/v2/places"

        categories = [
            "tourism.attraction",
            "tourism.sights",
            "tourism.attraction.viewpoint"
        ]

        places_response = requests.get(
            places_url,
            params={
                "categories": ",".join(categories),

                "filter": f"circle:{longitude},{latitude},{radius}",

                "bias": f"proximity:{longitude},{latitude}",

                "limit": 30,

                "apiKey": GEOAPIFY_API_KEY
            },
            timeout=20
        )

        places_response.raise_for_status()

        places_data = places_response.json()

        # STEP 3: EXTRACT RELEVANT INFORMATION

        attractions = []

        for feature in places_data.get("features", []):

            properties = feature.get("properties", {})

            attractions.append({

                "name": properties.get("name"),

                "address": properties.get("formatted"),

                "latitude": properties.get("lat"),

                "longitude": properties.get("lon"),

                "categories": properties.get("categories", []),

                "distance_meters": properties.get("distance"),

                "place_id": properties.get("place_id")

            })

        # STEP 4: RETURN STRUCTURED DATA

        return {

            "status": "success",

            "destination": destination,

            "coordinates": {
                "latitude": latitude,
                "longitude": longitude
            },

            "interests": interests,

            "attractions": attractions,

            "count": len(attractions)

        }

    except requests.RequestException as e:

        return {
            "status": "error",
            "message": str(e)
        }
