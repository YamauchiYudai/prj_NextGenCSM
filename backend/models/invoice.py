from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String

from database import Base


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    description = Column(String)
    status = Column(String, default="issued")  # issued, paid, cancelled
    created_at = Column(DateTime, default=datetime.utcnow)

    issued_by_id = Column(Integer, ForeignKey("users.id"))
