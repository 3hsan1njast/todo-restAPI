from sqlmodel import SQLModel, Field
from typing import Optional
from uuid import uuid4

class Task(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    username: str = Field(index=True)
    body: str = Field(default=None)
    completed: bool = Field(default=False)
    date: Optional[str] = Field(default=None)