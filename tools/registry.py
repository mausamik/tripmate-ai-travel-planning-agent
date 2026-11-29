## we register all the tools here so that they can be used in the pipeline

from tools.budgetest import estimate_budget
from tools.weather import get_weather
from tools.search_places import search_attractions

TOOLS = [
    get_weather, 
    search_attractions,
    estimate_budget
]

TOOL_REGISTRY = {
    tool.name: tool 
    for tool in TOOLS
}

def get_all_tools():
    return TOOLS 

def get_tool(tool_name: str):
    return TOOL_REGISTRY.get(tool_name)