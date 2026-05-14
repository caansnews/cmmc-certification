from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from .common import Base, TimestampMixin

class Control(Base, TimestampMixin):
    __tablename__ = 'controls'

    id = Column(Integer, primary_key=True, index=True)
    framework = Column(String(50), nullable=False)
    control_id = Column(String(50), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    cmmc_level = Column(Integer, nullable=True)
    domain = Column(String(50), nullable=True)
    nist_171_ref = Column(String(50), nullable=True)
    nist_53_ref = Column(String(50), nullable=True)

    examples = relationship('ControlExample', back_populates='control', cascade='all, delete-orphan')
    tests = relationship('ControlTest', back_populates='control', cascade='all, delete-orphan')

class ControlExample(Base, TimestampMixin):
    __tablename__ = 'control_examples'

    id = Column(Integer, primary_key=True, index=True)
    control_id_fk = Column(Integer, ForeignKey('controls.id'), nullable=False)
    example_text = Column(Text, nullable=False)

    control = relationship('Control', back_populates='examples')

class ControlTest(Base, TimestampMixin):
    __tablename__ = 'control_tests'

    id = Column(Integer, primary_key=True, index=True)
    control_id_fk = Column(Integer, ForeignKey('controls.id'), nullable=False)
    test_procedure = Column(Text, nullable=False)
    expected_evidence = Column(Text, nullable=False)

    control = relationship('Control', back_populates='tests')
