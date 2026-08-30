from datetime import datetime
from pydantic import BaseModel,ConfigDict
from app.database import get_db
import uuid
class User(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:uuid.UUID
    email:str
    created_at:datetime
    full_name:str|None=None
    is_active:bool
    username:str
    updated_at:datetime

class UserCreate(BaseModel):
    email:str
    username:str
    password:str
    ful_name:str|None=None