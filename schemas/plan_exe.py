from pydantic import BaseModel, Field


class PlanTask(BaseModel):

    task_id: str

    description: str

    tool_name: str | None = None

    depends_on: list[str] = []

    status: str = "pending"


class ExecutionPlan(BaseModel):

    tasks: list[PlanTask]

    reasoning: str