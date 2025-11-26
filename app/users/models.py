from dataclasses import dataclass
import datetime
from enum import Enum


@dataclass
class GitHubReactions:
    plus_one: int = 0
    minus_one: int = 0
    laugh: int = 0
    confused: int = 0
    heart: int = 0
    hooray: int = 0
    rocket: int = 0
    eyes: int = 0


class GitHubUserRole(Enum):
    internal = "internal"
    external = "external"
    admin = "admin"


@dataclass
class GitHubUser:
    id: int
    login: str
    role: GitHubUserRole
    last_reacted: datetime.datetime
    reactions: GitHubReactions
