# TripMate frontend

A small Streamlit interface for the TripMate AI travel planner. It is a standalone frontend prototype: the trip form and sample itinerary are usable without a running backend, and the refinement box records local notes without making API calls.

## Run locally

From the repository root, install the frontend dependency and start Streamlit:

```bash
python -m pip install -r frontend/requirements.txt
python -m streamlit run frontend/app.py
```

The frontend dependency is listed here instead of the root `requirements.txt`, so backend dependencies stay separate. The photos and optional Google Fonts are loaded from Unsplash and Google Fonts; the rest of the interface is provided by Streamlit and local CSS.

## Backend integration

When the backend is ready, replace the sample data and local note handling in `app.py` with calls to its itinerary and refinement endpoints.
