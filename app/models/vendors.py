from sqlalchemy import Column, Integer, String, Text, Date
from .common import Base, TimestampMixin

class Vendor(Base, TimestampMixin):
    __tablename__ = 'vendors'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    criticality = Column(String(50), nullable=False)
    services = Column(Text, nullable=True)
    has_cui_access = Column(String(5), nullable=False)
    attestation_type = Column(String(100), nullable=True)
    attestation_expiry = Column(Date, nullable=True)
