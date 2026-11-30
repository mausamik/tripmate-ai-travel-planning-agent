"""
app.py
  |
  v
trip_service.py
  |
  v
graph.py
  |
  v
LangGraph execution
the existing streamlit form collects {
    "destination": destination,
    "duration_days": days,
    "travellers": travellers,
    "budget_per_person": budget,
    "interests": interests,
    "constraints": notes,
    "start_date": str(start)
}
the service will transform this to 
initial_state = {
    "user_id": "user_001",
    "user_query": "...",
    "trip_requirements": trip_requirements,
    "user_preferences": {},
    "execution_plan": None,
    "messages": [...],
    "tool_results": [],
    "validation_errors": [],
    "retry_count": 0,
    "step_count": 0,
    "tool_call_count": 0,
    "token_usage": 0,
    "final_itinerary": None,
    "status": "initialized"
}

then 
result = graph.invoke(
    initial_state,
    config={"recursion_limit": 20}
)
service returns result to streamlit

"""

