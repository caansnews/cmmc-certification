from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import relationship
from .common import Base, TimestampMixin

class EvidenceTask(Base, TimestampMixin):
    __tablename__ = 'evidence_tasks'

    id = Column(Integer, primary_key=True, index=True)
    control_id = Column(Integer, ForeignKey('controls.id'), nullable=False)
    policy_id = Column(Integer, ForeignKey("policies.id"), nullable=True)
    frequency = Column(String(50), nullable=True)
    owner = Column(String(255), nullable=True)
    department = Column(String(100), nullable=False)
    assignee = Column(String(255), nullable=True)
    checklist = Column(Text, nullable=True)
    interview_questions = Column(Text, nullable=True)
    due_date = Column(Date, nullable=True)
    status = Column(String(50), default='open')
    policy = relationship("Policy")
    evidence_path = Column(String(500), nullable=True)

    control = relationship('Control')
    items = relationship('EvidenceTaskItem', back_populates='task')
