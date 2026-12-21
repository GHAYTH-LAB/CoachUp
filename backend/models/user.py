import uuid
from datetime import datetime
from sqlalchemy import ForeignKey,func,Integer,Float,Text,String,Boolean
from sqlalchemy.orm import Mapped,mapped_column
from backend.models.Base import Base
from typing import Literal
class User(Base):
    __tablename__="users"
    user_id:Mapped[uuid.UUID]=mapped_column(primary_key=True,nullable=False)
    user_email:Mapped[Text]=mapped_column(nullable=False,unique=True)
    age:Mapped[int]=mapped_column(nullable=False,unique=False)
    favourite_routine:Mapped[Literal["push/pull/leg","upper/lower/upper","chest/back/legs"]]
    user_name:Mapped[Text]=mapped_column(nullable=False,unique=False)
    user_prename:Mapped[Text]=mapped_column(nullable=False,unique=False)
    sex:Mapped[Literal["Male","Female"]]=mapped_column(nullable=False,unique=False)
    