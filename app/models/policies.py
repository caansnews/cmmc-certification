from sqlalchemy import Column, Integer, String, Text, ForeignKey, Table
from sqlalchemy.orm import relationship
from .common import Base, TimestampMixin

policy_control_link = Table(
    'policy_control_link',
    Base.metadata,
    Column('policy_id', Integer, ForeignKey('policies.id')),
    Column('control_id', Integer, ForeignKey('controls.id')),
)

class Policy(Base, TimestampMixin):
    __tablename__ = 'policies'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    category = Column(String(100), nullable=True)
    department = Column(String(100), nullable=True)
    type = Column(String(50), nullable=False)
    version = Column(String(50), nullable=True)
    document_path = Column(String(500), nullable=True)
    summary = Column(Text, nullable=True)

    controls = relationship('Control', secondary=policy_control_link, backref='policies')
