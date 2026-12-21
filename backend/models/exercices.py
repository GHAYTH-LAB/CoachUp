import uuid
from typing import TYPE_CHECKING, Literal

from sqlalchemy import ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.Base import Base

if TYPE_CHECKING:
    from backend.models.workout import Workout

Muscle_Group = Literal["chest", "back", "shoulders", "biceps", "triceps", "forearms",
                       "quads", "hamstrings", "glutes", "calves", "core", "full_body", "cardio"]

class Exercise(Base):
    __tablename__ = "exercises"
    __table_args__ = (UniqueConstraint("created_by", "name", name="uq_exercise_owner_name"),)

    exercise_id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    workout_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workout.workout_id"))
    workout: Mapped["Workout"] = relationship(back_populates="exercises")
    created_by: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("profiles.user_id", ondelete="CASCADE"), index=True) 
    name: Mapped[str] = mapped_column(String(150), index=True)
    primary_muscle: Mapped[Muscle_Group]
    video_url: Mapped[str | None] = mapped_column(Text)
