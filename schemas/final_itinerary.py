from pydantic import BaseModel, Field


class Activity(BaseModel):

    name: str

    location: str

    time: str

    description: str

    estimated_cost: float = Field(ge=0)


class DayPlan(BaseModel):

    day: int

    activities: list[Activity]


class Itinerary(BaseModel):

    destination: str

    duration_days: int

    summary: str

    days: list[DayPlan]

    estimated_budget_per_person: float

    weather_summary: str

    assumptions: list[str] = []