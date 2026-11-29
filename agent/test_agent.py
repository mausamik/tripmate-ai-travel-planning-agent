from agent.nodes import planner_node, agent_node


# Sample state
state = {

    "user_id": "user_001",

    "user_query": """
    Plan a 2-day trip to Matheran.
    Three travellers.
    Budget 5000 per person.
    Interested in nature and photography.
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

    "messages": [],

    "tool_results": [],

    "validation_errors": [],

    "retry_count": 0,

    "step_count": 0,

    "tool_call_count": 0,

    "token_usage": 0,

    "final_itinerary": None,

    "status": "initialized"

}


# TEST PLANNER

print("\n========== PLANNER TEST ==========")

planner_result = planner_node(state)

state.update(planner_result)

print("\nGENERATED PLAN:")

print(state["execution_plan"])


# TEST AGENT

print("\n========== AGENT TEST ==========")

from langchain_core.messages import HumanMessage

state["messages"] = [

    HumanMessage(
        content=state["user_query"]
    )

]

agent_result = agent_node(state)

print("\nAGENT RESPONSE:")

for message in agent_result["messages"]:

    print(message)
