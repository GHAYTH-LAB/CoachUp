from __future__ import annotations
from sqlalchemy import CheckConstraint, Integer,Float,Text,String,Boolean,func,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column
from datetime import datetime
import uuid
from typing import Literal
from backend.models.Base import Base
class Trainer(Base):
    __table_args__ = (CheckConstraint("length(phone_number) = 8", name="ck_trainer_phone_number_length"),)

    trainer_id:Mapped[uuid.UUID]=mapped_column(primary_key=True,unique=True,nullable=False)
    trainer_name:Mapped[Text]=mapped_column(nullable=False,unique=False)
    trainer_prename:Mapped[Text]=mapped_column(nullable=False,unique=False)
    trainer_age:Mapped[Integer]=mapped_column(nullable=False,unique=False)
    user_id:Mapped[uuid.UUID]=mapped_column(ForeignKey("users.user_id"),nullable=True)
    phone_number:Mapped[str]=mapped_column(String(8),nullable=False,unique=True)
    description:Mapped[Text]=mapped_column(nullable=False,unique=False)
    years_of_experience:Mapped[int]=mapped_column(nullable=False,unique=False)