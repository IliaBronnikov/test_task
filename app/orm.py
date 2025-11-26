from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Enum as SAEnum,
    JSON,
)
from sqlalchemy.orm import declarative_base
import enum

Base = declarative_base()


class GitHubUserRole(enum.Enum):
    internal = "internal"
    external = "external"
    admin = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    login = Column(String, nullable=False, unique=True)
    role = Column(SAEnum(GitHubUserRole), nullable=False)
    last_reacted = Column(DateTime, nullable=True)
    reactions = Column(JSON, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "login": self.login,
            "role": self.role.value if self.role else None,
            "last_reacted": (
                self.last_reacted.isoformat() if self.last_reacted else None
            ),
            "reactions": self.reactions,
        }
