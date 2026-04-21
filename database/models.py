from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    points = Column(Integer, default=0)

    reports = relationship("WasteReport", back_populates="user")

class WasteReport(Base):
    __tablename__ = "waste_reports"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    image_path = Column(String)
    predicted_type = Column(String, index=True) # Wet, Dry, Recyclable, Hazardous
    quantity = Column(Float) # in kg
    location_lat = Column(Float)
    location_lon = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="reports")

class CollectionTask(Base):
    __tablename__ = "collection_tasks"

    id = Column(Integer, primary_key=True, index=True)
    area = Column(String, index=True)
    priority = Column(String) # Low, Medium, High
    assigned_route = Column(String) # JSON or comma separated string of waypoints
