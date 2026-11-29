"""
                  START
                    |
                    v
              PLANNER NODE
                    |
                    v
               AGENT NODE
                    |
                    v
             TOOLS CONDITION
                /       \
              YES        NO
               |          |
               v          v
           TOOL NODE      END
               |
               |
               v
           AGENT NODE
               |
               v
         TOOLS CONDITION
"""

from langgraph.graph import StateGraph, START, END 
from langgraph.prebuilt import (ToolNode, tools_condition)
from agent.graphstate import TripMateState
from agent.nodes import planner_node, agent_node
from tools.registry import get_all_tools

##init the graph - every node will operate on the tripmatestate
builder = StateGraph(TripMateState)

##register the nodes 
builder.add_node("planner", planner_node) ##generate execution plan
builder.add_node("agent", agent_node) ##decide next action
builder.add_node("tools", ToolNode(get_all_tools())) ##execute requested tools 

##register the edges
builder.add_edge(START, "planner")
builder.add_edge("planner", "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")

## compile the graph 
graph = builder.compile()


