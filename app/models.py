"""
Application models.
"""

import datetime
import enum

from dataclasses import dataclass


@dataclass
class GitHubReactions:
    """
    GitHub reactions counter.

    https://docs.github.com/en/rest/reactions/reactions?apiVersion=2022-11-28
    """

    plus_one: int
    minus_one: int
    laugh: int
    confused: int
    heart: int
    hooray: int
    rocket: int
    eyes: int


class GitHubUserRole(enum.Enum):
    internal = "internal"
    external = "external"
    admin = "admin"


@dataclass
class GitHubUser:
    """
    GitHub user stats.
    """

    id: int
    login: str
    role: GitHubUserRole
    last_reacted: datetime.datetime
    reactions: GitHubReactions
