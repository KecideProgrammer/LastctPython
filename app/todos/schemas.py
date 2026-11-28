from typing import Optional

from pydantic import BaseModel


class TodoCreate(BaseModel):
    title: str
    description: str = ""


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    done: Optional[bool] = None


class TodoOut(BaseModel):
    id: int
    title: str
    description: str
    done: bool
    owner_id: int

    model_config = {"from_attributes": True}
