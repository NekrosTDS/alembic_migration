from pydantic import BaseModel, Field
from typing import Optional

class AnimalResponse(BaseModel):
    id: int
    name: str
    age: int = Field(..., ge=0)  # age не може бути від'ємним
    adopted: bool
    health_status: Optional[str] = 'unknown'

    class Config:
        orm_mode = True


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool

    class Config:
        orm_mode = True

