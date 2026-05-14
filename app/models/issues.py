from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import relationship
from .common import Base, TimestampMixin

class Issue(Base, TimestampMixin):
    __tablename__ = 'issues'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    control_id = Column(Integer, ForeignKey('controls.id'), nullable=True)
    policy_id = Column(Integer, ForeignKey('policies.id'), nullable=True)
    severity = Column(String(50), nullable=False)
    status = Column(String(50), default='open')
    target_date = Column(Date, nullable=True)

    control = relationship('Control')
    policy = relationship('Policy')
