import enum

from sqlalchemy import Column, Integer, String

from database import Base


class UserRole(enum.StrEnum):
    ADMIN = "admin"
    EDITOR = "editor"
    DESIGNER = "designer"
    AD_MANAGER = "ad_manager"
    GUEST_WRITER = "guest_writer"
    WEB_MEMBER = "web_member"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    role = Column(String, default=UserRole.WEB_MEMBER)
