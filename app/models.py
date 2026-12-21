from sqlalchemy import Column, String, Float, Text
from app.database import Base

class Payment(Base):
    __tablename__ = "payments"

    idempotency_key = Column(String(100), primary_key=True)
    payment_id = Column(String(100), nullable=False)
    amount = Column(Float, nullable=False)
    status = Column(String(20), nullable=False)
    response_json = Column(Text, nullable=False)
