from database import Base
from sqlalchemy import (Integer,String,Column,Boolean)
import uuid

def users(Base):
    __tablename__ = 'Users'
    
    id = Integer(index=True,nullable=False)
    username = String(nullable=False)
    password = String(nullable=False)
    user_id = String(primary_key=True,unique=True,nullable=False)
    phone_no = String()
    email = String()
    address = String()
    age = Integer()
    date_of_birth = Integer()
    current_location = String()
    