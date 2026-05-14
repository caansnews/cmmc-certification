from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import relationship
from .common import Base, TimestampMixin

class PolicyException(Base, TimestampMixin):
    __tablename__ = 'policy_exceptions'

    id = Column(Integer, primary_key=True, index=True)
    policy_id = Column(Integer, ForeignKey('policies.id'), nullable=False)
    control_id = Column(Integer, ForeignKey('controls.id'), nullable=True)
    description = Column(Text, nullable=False)
    justification = Column(Text, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    approval_status = Column(String(50), default='pending')

    policy = relationship('Policy')
    control = relationship('Control')
