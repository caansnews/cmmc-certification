from sqlalchemy import Column, Integer, String, Date
from .common import Base, TimestampMixin

class TrainingRecord(Base, TimestampMixin):
    __tablename__ = 'training_records'

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String(50), nullable=False)
    employee_name = Column(String(255), nullable=False)
    course_name = Column(String(255), nullable=False)
    completion_date = Column(Date, nullable=False)
    evidence_path = Column(String(500), nullable=True)
