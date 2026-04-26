from datetime import datetime

from pydantic import BaseModel

from models.article import ArticleStatus


class ImageBase(BaseModel):
    s3_url: str
    caption: str | None = None


class ImageCreate(ImageBase):
    pass


class ImageResponse(ImageBase):
    id: int
    article_id: int

    class Config:
        from_attributes = True


class ArticleBase(BaseModel):
    title: str
    content: str
    status: ArticleStatus = ArticleStatus.DRAFT


class ArticleCreate(ArticleBase):
    pass


class ArticleUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
    status: ArticleStatus | None = None


class ArticleResponse(ArticleBase):
    id: int
    created_at: datetime
    updated_at: datetime
    author_id: int
    images: list[ImageResponse] = []

    class Config:
        from_attributes = True
