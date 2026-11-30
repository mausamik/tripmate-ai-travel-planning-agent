# TripMate frontend

A small Streamlit interface for the TripMate AI travel planner, styled around a day-by-day itinerary with a conversational planning panel. Send a message such as `Plan 5 days in Manali for 2 people on a ₹30,000 budget` to populate the trip overview and sample schedule. This standalone prototype does not make backend or AI calls; its itinerary is example content until the planner backend is ready.

## Run locally

From the repository root, install the frontend dependency and start Streamlit:

```bash
python -m pip install -r frontend/requirements.txt
python -m streamlit run frontend/app.py
```

The frontend dependency is listed here instead of the root `requirements.txt`, so backend dependencies stay separate. The photos and optional Google Fonts are loaded from Unsplash and Google Fonts; the rest of the interface is provided by Streamlit and local CSS.

## Backend integration

When the backend is ready, replace the sample itinerary and local message handling in `app.py` with calls to its planning and refinement endpoints.
