from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import relationship
from .common import Base, TimestampMixin

class SSP(Base, TimestampMixin):
    __tablename__ = 'ssps'

    id = Column(Integer, primary_key=True, index=True)
    system_name = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    document_path = Column(String(500), nullable=True)

class POAM(Base, TimestampMixin):
    __tablename__ = 'poams'

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(String(50), unique=True, nullable=False)
    control_id = Column(Integer, ForeignKey('controls.id'), nullable=True)
    weakness_description = Column(Text, nullable=False)
    planned_actions = Column(Text, nullable=False)
    milestones = Column(Text, nullable=True)
    scheduled_completion_date = Column(Date, nullable=True)
    status = Column(String(50), default='open')

    control = relationship('Control')
