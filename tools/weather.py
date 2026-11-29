import requests

from langchain.tools import tool
from pydantic import BaseModel, Field


class WeatherInput(BaseModel):

    destination: str = Field(
        description="City or destination name"
    )

    forecast_days: int = Field(
        default=3,
        ge=1,
        le=7
    )


@tool(args_schema=WeatherInput)
def get_weather(destination: str, forecast_days: int = 3) -> dict:
    """
    Retrieve weather forecast for a travel destination.
    """

    try:

        # Step 1: Geocode destination
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={
                "name": destination,
                "count": 1,
                "language": "en",
                "format": "json"
            },
            timeout=10
        )

        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return {
                "status": "error",
                "message": "Destination not found"
            }

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        # Step 2: Retrieve forecast
        weather_url = "https://api.open-meteo.com/v1/forecast"

        response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "daily": [
                    "temperature_2m_max",
                    "temperature_2m_min",
                    "precipitation_probability_max"
                ],
                "forecast_days": forecast_days,
                "timezone": "auto"
            },
            timeout=10
        )

        response.raise_for_status()

        weather = response.json()

        return {
            "status": "success",
            "destination": destination,
            "forecast": weather["daily"]
        }

    except requests.RequestException as e:

        return {
            "status": "error",
            "message": f"Weather API unavailable: {str(e)}"
        }