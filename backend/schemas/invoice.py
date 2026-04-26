from datetime import datetime

from pydantic import BaseModel


class InvoiceBase(BaseModel):
    client_name: str
    amount: float
    description: str | None = None
    status: str = "issued"


class InvoiceCreate(InvoiceBase):
    pass


class InvoiceResponse(InvoiceBase):
    id: int
    created_at: datetime
    issued_by_id: int

    class Config:
        from_attributes = True
