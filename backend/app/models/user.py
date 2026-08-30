from datetime import datetime
from pydantic import BaseModel,ConfigDict
from app.database import get_db,Base
import uuid
from sqlalchemy import Boolean, Column, DateTime, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
class User(Base):
    __tabelname__="users"
    id=Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4,index=True)
    email=Column(String,unique=True,nullable=False,index=True)
    username=Column(String,unique=True,nullable=False,index=True)
    password=Column(String,nullable=False)
    full_name=Column(String,nullable=False)
    is_active=Column(Boolean,default=True,nullable=False)
    created_at=Column(DateTime,default=datetime.utcnow)
    updated_at=Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
    books = relationship("Book", back_populates="owner", cascade="all, delete-orphan")