from datetime import datetime
from pydantic import BaseModel,ConfigDict
from app.database import get_db
import uuid
class BookResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:uuid.UUID
    title:str
    author:str|None=None
    summary:str|None=None
    created_at:datetime
class BookCreate(BaseModel):
    title:str
    author:str|None=None
    