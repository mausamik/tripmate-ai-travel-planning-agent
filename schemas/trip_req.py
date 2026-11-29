from pydantic import BaseModel, Field
from typing import Optional


class TripRequirements(BaseModel):

    destination: str

    duration_days: int = Field(ge=1, le=30)

    travellers: int = Field(ge=1)

    budget_per_person: float = Field(gt=0)

    interests: list[str] = []

    constraints: list[str] = []

    start_date: Optional[str] = None