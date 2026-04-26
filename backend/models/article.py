import enum
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class ArticleStatus(enum.StrEnum):
    DRAFT = "draft"
    CHIEF_REVIEW = "chief_review"
    PROOFREADING = "proofreading"
    DESIGN_SUBMISSION = "design_submission"
    PRINTED = "printed"  # Equals to Web Published


class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    content = Column(String, nullable=False)
    status = Column(String, default=ArticleStatus.DRAFT)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    author_id = Column(Integer, ForeignKey("users.id"))
    author = relationship("User")

    images = relationship("Image", back_populates="article")


class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    s3_url = Column(String, nullable=False)
    caption = Column(String)

    article_id = Column(Integer, ForeignKey("articles.id"))
    article = relationship("Article", back_populates="images")
