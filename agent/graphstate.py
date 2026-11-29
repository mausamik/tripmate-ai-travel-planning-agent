from typing import TypedDict, Annotated, Any
from operator import add

from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class TripMateState(TypedDict):

    # User input
    user_id: str
    user_query: str

    # Structured requirements
    trip_requirements: dict | None

    # Memory
    user_preferences: dict

    # Planning
    execution_plan: dict | None

    # Agent conversation
    messages: Annotated[list[AnyMessage], add_messages]

    # Tool observations
    tool_results: Annotated[list[dict], add]

    # Validation
    validation_errors: list[str]
    retry_count: int

    # Execution budgets
    step_count: int
    tool_call_count: int
    token_usage: int

    # Final response
    final_itinerary: dict | None

    status: str