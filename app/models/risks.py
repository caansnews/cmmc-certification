from sqlalchemy import Column, Integer, String, Text, ForeignKey, Table
from sqlalchemy.orm import relationship
from .common import Base, TimestampMixin

risk_control_link = Table(
    'risk_control_link',
    Base.metadata,
    Column('risk_id', Integer, ForeignKey('risks.id')),
    Column('control_id', Integer, ForeignKey('controls.id')),
)

class Risk(Base, TimestampMixin):
    __tablename__ = 'risks'

    id = Column(Integer, primary_key=True, index=True)
    risk_id = Column(String(50), unique=True, nullable=False)
    description = Column(Text, nullable=False)
    likelihood = Column(String(20), nullable=False)
    impact = Column(String(20), nullable=False)
    treatment = Column(String(50), nullable=False)

    controls = relationship('Control', secondary=risk_control_link, backref='risks')
