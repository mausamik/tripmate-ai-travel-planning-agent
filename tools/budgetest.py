from langchain.tools import tool
from pydantic import BaseModel, Field


class BudgetInput(BaseModel):

    travellers: int = Field(ge=1)

    duration_days: int = Field(ge=1)

    accommodation_per_person_per_day: float = Field(ge=0)

    food_per_person_per_day: float = Field(ge=0)

    transport_per_person: float = Field(ge=0)

    activities_per_person: float = Field(ge=0)


@tool(args_schema=BudgetInput)
def estimate_budget(
    travellers: int,
    duration_days: int,
    accommodation_per_person_per_day: float,
    food_per_person_per_day: float,
    transport_per_person: float,
    activities_per_person: float
) -> dict:
    """
    Estimate total travel expenses for the group and per person.
    """

    accommodation = (
        accommodation_per_person_per_day * duration_days
    )

    food = food_per_person_per_day * duration_days

    total_per_person = (
        accommodation
        + food
        + transport_per_person
        + activities_per_person
    )

    group_total = total_per_person * travellers

    return {

        "status": "success",

        "per_person": round(total_per_person, 2),

        "group_total": round(group_total, 2),

        "breakdown": {

            "accommodation": accommodation,

            "food": food,

            "transport": transport_per_person,

            "activities": activities_per_person
        }
    }