from sqlmodel import SQLModel, Field
from uuid import uuid4

class User(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    username: str = Field(unique=True, index=True)
    password: str = Field(min_length=8)