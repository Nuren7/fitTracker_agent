from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict


class WorkoutCreate(BaseModel):
    activity: str = Field(..., description="Type of workout")
    duration_minutes: int = Field(
        ..., gt=0, description="Duration of workout in minutes"
    )
    notes: str | None = Field(None, description="Additional notes about the workout")


class WorkoutResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    activity: str
    duration_minutes: int
    notes: str | None
    coach_feedback: str | None
    mood: str | None
    created_at: datetime

class AskRequest(BaseModel):
  prompt: str
  
  
class AskResponse(BaseModel):

  workout_id: int
  answer: str
  model_used: str
  tokens_used: int
  tools_called: list[str] = Field(default_factory=list)