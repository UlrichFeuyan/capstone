from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum, Boolean, JSON
from sqlalchemy.orm import relationship
from .database import Base
import datetime


class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, nullable=False)  # 'admin' or 'shareholder'
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    shareholder_profile = relationship("ShareholderProfile", back_populates="user", uselist=False)
    audit_events = relationship("AuditEvent", back_populates="user")


class ShareholderProfile(Base):
    __tablename__ = 'shareholder_profiles'
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), unique=True, nullable=False)
    full_name = Column(String, nullable=False)
    contact_email = Column(String, nullable=False)
    identification_number = Column(String, nullable=True)
    
    user = relationship("User", back_populates="shareholder_profile")
    share_issuances = relationship("ShareIssuance", back_populates="shareholder", lazy="selectin")


class ShareIssuance(Base):
    __tablename__ = 'share_issuances'
    
    id = Column(Integer, primary_key=True, index=True)
    shareholder_id = Column(Integer, ForeignKey('shareholder_profiles.id'), nullable=False)
    number_of_shares = Column(Integer, nullable=False)
    price_per_share = Column(Float, nullable=False)
    issue_date = Column(DateTime, default=datetime.datetime.utcnow)
    certificate_generated = Column(Boolean, default=False)
    
    shareholder = relationship("ShareholderProfile", back_populates="share_issuances")


class AuditEvent(Base):
    __tablename__ = 'audit_events'
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    event_type = Column(String, nullable=False)
    event_time = Column(DateTime, default=datetime.datetime.utcnow)
    details = Column(JSON)
    
    user = relationship("User", back_populates="audit_events")
