"""
@tool--> Converts a Python function into a tool
bind_tools()-->	Makes tools available to the LLM ## implemnting here 
ToolNode-->	Executes tool calls inside LangGraph
"""

from langchain_openai import ChatOpenAI

from langchain_core.messages import SystemMessage

from config.settings import settings

from agent.graphstate import TripMateState

from agent.planner import TravelPlanner

from agent.prompts import REACT_SYSTEM_PROMPT

from tools.registry import get_all_tools


# Initialize LLM
llm = ChatOpenAI(
    model=settings.OPENAI_MODEL,
    temperature=0
)


# Bind available tools
tools = get_all_tools()

llm_with_tools = llm.bind_tools(tools)


# Initialize planner
planner = TravelPlanner()


# --------------------------------
# NODE 1: PLANNER
# --------------------------------

def planner_node(state: TripMateState):

    print("\n--- PLANNER NODE EXECUTED ---")

    trip_requirements = state["trip_requirements"]

    user_preferences = state.get(
        "user_preferences",
        {}
    )

    plan = planner.create_plan(
        trip_requirements,
        user_preferences
    )

    print("Execution plan generated!")

    return {

        "execution_plan": plan.model_dump(),

        "status": "planning_completed"

    }


# --------------------------------
# NODE 2: REACT AGENT
# --------------------------------

def agent_node(state: TripMateState):

    print("\n--- REACT AGENT EXECUTED ---")

    execution_plan = state.get(
        "execution_plan",
        {}
    )

    system_message = SystemMessage(

        content=f"""
        {REACT_SYSTEM_PROMPT}

        Current Execution Plan:

        {execution_plan}

        User Requirements:

        {state.get("trip_requirements", {})}

        User Preferences:

        {state.get("user_preferences", {})}

        Tool Results:

        {state.get("tool_results", [])}

        Validation Errors:

        {state.get("validation_errors", [])}
        """

    )

    messages = [
        system_message,
        *state.get("messages", [])
    ]

##LLM RECEIVES sys instuction, user requiremnets, execution plan, prev conversation, prev tool observations, available tool definitions
    response = llm_with_tools.invoke(messages)

    print("Agent response generated!")

    if response.tool_calls:

        print("Tool calls requested:")

        for tool_call in response.tool_calls:

            print(tool_call["name"])

    return {

        "messages": [response],

        "step_count": state.get("step_count", 0) + 1,

        "status": "agent_executing"

    }