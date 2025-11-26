from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel
from pydantic import ConfigDict


class GitHubReactions(BaseModel):
    plus_one: int = 0
    minus_one: int = 0
    laugh: int = 0
    confused: int = 0
    heart: int = 0
    hooray: int = 0
    rocket: int = 0
    eyes: int = 0


class GitHubUserRole(str, Enum):
    internal = "internal"
    external = "external"
    admin = "admin"


class UserBase(BaseModel):
    login: str
    role: GitHubUserRole
    last_reacted: Optional[datetime] = None
    reactions: Optional[GitHubReactions] = None


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    login: Optional[str] = None
    role: Optional[GitHubUserRole] = None
    last_reacted: Optional[datetime] = None
    reactions: Optional[GitHubReactions] = None


class UserOut(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
