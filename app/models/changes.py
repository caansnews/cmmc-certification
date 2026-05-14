from sqlalchemy import Column, Integer, String, Text, Date
from .common import Base, TimestampMixin

class ChangeRecord(Base, TimestampMixin):
    __tablename__ = 'changes'

    id = Column(Integer, primary_key=True, index=True)
    change_id = Column(String(50), unique=True, nullable=False)
    description = Column(Text, nullable=False)
    change_type = Column(String(50), nullable=False)
    effective_date = Column(Date, nullable=False)
    cmmc_scope_impact = Column(Text, nullable=True)
    status = Column(String(50), default='planned')
