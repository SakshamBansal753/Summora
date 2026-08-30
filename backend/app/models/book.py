from datetime import datetime
from pydantic import BaseModel,ConfigDict
from app.database import get_db,Base
import uuid
from sqlalchemy import Boolean, Column, DateTime, String,Text,ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
class Book(Base):
    __tablename__="books"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)
    author = Column(String, nullable=True)
    file_path = Column(String, nullable=False)
    summary = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
 
    owner = relationship("User", back_populates="books")