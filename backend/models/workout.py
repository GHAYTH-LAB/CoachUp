from sqlalchemy import Integer,Float,Text,Boolean,func,ForeignKey,DateTime
from sqlalchemy.orm import mapped_column,Mapped,relationship
from datetime import datetime
import uuid
from typing import TYPE_CHECKING
from backend.models.Base import Base

if TYPE_CHECKING:
    from backend.models.exercices import Exercise

class Workout(Base):
    __tablename__="workout"
    workout_id:Mapped[uuid.UUID]=mapped_column(primary_key=True,default=uuid.uuid4,unique=True,nullable=False)
    exercises: Mapped[list["Exercise"]] = relationship(back_populates="workout")
    user_id:Mapped[uuid.UUID]=mapped_column(ForeignKey("users.user_id"))
    notes:Mapped[str|None]=mapped_column(unique=False,nullable=False)
    started_at:Mapped[datetime]=mapped_column(DateTime(timezone=True))
    ended_at:Mapped[datetime]=mapped_column(DateTime(timezone=True))
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now())
    
