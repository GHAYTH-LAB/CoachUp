"""Nutrition entries logged by CoachUp users."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Literal

from sqlalchemy import CheckConstraint, DateTime, Float, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.Base import Base


MealType = Literal["breakfast", "lunch", "dinner", "snack"]


class Nutrition(Base):
    """A food item and its nutrition values, recorded for a user's meal."""

    __tablename__ = "nutrition"
    __table_args__ = (
        CheckConstraint("calories >= 0", name="ck_nutrition_calories_nonnegative"),
        CheckConstraint("protein_g >= 0", name="ck_nutrition_protein_nonnegative"),
        CheckConstraint("carbohydrates_g >= 0", name="ck_nutrition_carbs_nonnegative"),
        CheckConstraint("fat_g >= 0", name="ck_nutrition_fat_nonnegative"),
        CheckConstraint("quantity > 0", name="ck_nutrition_quantity_positive"),
    )

    nutrition_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, default=uuid.uuid4, nullable=False
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False, index=True
    )
    meal_type: Mapped[MealType] = mapped_column(String(20), nullable=False)
    food_name: Mapped[str] = mapped_column(String(150), nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    serving_unit: Mapped[str] = mapped_column(String(40), nullable=False, default="serving")
    calories: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    protein_g: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    carbohydrates_g: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    fat_g: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    consumed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
