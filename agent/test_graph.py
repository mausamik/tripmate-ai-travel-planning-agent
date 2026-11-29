from agent.graph import graph

from langchain_core.messages import HumanMessage


initial_state = {

    "user_id": "user_001",

    "user_query": """
    Plan a 2-day trip to Matheran.

    Three travellers.

    Budget: 5000 INR per person.

    Interests: Nature and photography.

    Avoid crowded places.
    """,

    "trip_requirements": {

        "destination": "Matheran, Maharashtra, India",

        "duration_days": 2,

        "travellers": 3,

        "budget_per_person": 5000,

        "interests": [
            "nature",
            "photography"
        ],

        "constraints": [
            "Avoid crowded places"
        ]

    },

    "user_preferences": {},

    "execution_plan": None,

    "messages": [

        HumanMessage(
            content="""
            Plan a 2-day trip to Matheran.

            Three travellers.

            Budget: 5000 INR per person.

            Interests: Nature and photography.

            Avoid crowded places.
            """
        )

    ],

    "tool_results": [],

    "validation_errors": [],

    "retry_count": 0,

    "step_count": 0,

    "tool_call_count": 0,

    "token_usage": 0,

    "final_itinerary": None,

    "status": "initialized"

}


print("\n========== ADVENTUREMATE STARTED ==========\n")


result = graph.invoke(
    initial_state,
    config={
        "recursion_limit": 20
    }
)


print("\n========== EXECUTION COMPLETED ==========\n")


print("FINAL STATUS:")

print(result["status"])


print("\nEXECUTION PLAN:")

print(result["execution_plan"])


print("\nCONVERSATION HISTORY:\n")

for message in result["messages"]:

    print(f"\n{message.type.upper()}:")

    print(message.content)

    if getattr(message, "tool_calls", None):

        print("TOOL CALLS:", message.tool_calls)