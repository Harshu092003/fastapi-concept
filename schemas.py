from pydantic import BaseModel

class ItemBase(BaseModel):
    task: str
    
