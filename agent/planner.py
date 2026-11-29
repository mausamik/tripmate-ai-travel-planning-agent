from langchain_openai import ChatOpenAI

from schemas.plan_exe import ExecutionPlan
from config.settings import settings

from agent.prompts import PLANNER_SYSTEM_PROMPT


class TravelPlanner:

    def __init__(self):

        self.llm = ChatOpenAI(
            model=settings.OPENAI_MODEL,
            temperature=0
        )

        self.structured_llm = self.llm.with_structured_output(
            ExecutionPlan
        )

    def create_plan(
        self,
        trip_requirements: dict,
        user_preferences: dict
    ) -> ExecutionPlan:

        response = self.structured_llm.invoke([

            (
                "system",
                PLANNER_SYSTEM_PROMPT
            ),

            (
                "human",
                f"""
                Trip Requirements:
                {trip_requirements}

                User Preferences:
                {user_preferences}
                """
            )

        ])

        return response