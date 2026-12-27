from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from src.database import Base

class Workout(Base):
  __table_name__ = "workouts"
  
  id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
  activity: Mapped[str] = mapped_column(String, nullable=False)
  duration_minutes: Mapped[int] = mapped_column(Integer, nullable=False)
  notes: Mapped[str] = mapped_column(String, nullable=True)
  coach_feedback: Mapped[str] = mapped_column(String, nullable=True)
  mood: Mapped[str] = mapped_column(String, nullable=True)
  created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())