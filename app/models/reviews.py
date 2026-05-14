from sqlalchemy import Column, Integer, String, Text, Date
from .common import Base, TimestampMixin

class InternalReview(Base, TimestampMixin):
    __tablename__ = 'internal_reviews'

    id = Column(Integer, primary_key=True, index=True)
    review_period = Column(String(50), nullable=False)
    scope = Column(Text, nullable=False)
    findings = Column(Text, nullable=True)
    improvements = Column(Text, nullable=True)
    completed_date = Column(Date, nullable=True)
