from sqlalchemy import Column, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship
from .common import Base

class EvidenceTaskItem(Base):
    __tablename__ = "evidence_task_items"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("evidence_tasks.id"), nullable=False)

    requirement = Column(Text, nullable=False)
    order = Column(Integer, nullable=False, default=1)

    task = relationship("EvidenceTask", back_populates="items")
