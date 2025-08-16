from sqlalchemy import Column, Integer, String, Date, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from .database import Base

class Crop(Base):
    __tablename__ = "crops"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    variety = Column(String(100), nullable=True)

    seedings = relationship("SeedingLog", back_populates="crop")

class SeedingLog(Base):
    __tablename__ = "seeding_logs"
    id = Column(Integer, primary_key=True)
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=False)
    trays = Column(Integer, nullable=False)
    date = Column(Date, nullable=False)
    location = Column(String(100), nullable=True)

    crop = relationship("Crop", back_populates="seedings")

class InventoryItem(Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True)
    item = Column(String(120), nullable=False)
    quantity = Column(Integer, nullable=False, default=0)
    unit = Column(String(20), nullable=True)
    supplier = Column(String(120), nullable=True)
    cost_per_unit = Column(Numeric(10,2), nullable=True)

class Worker(Base):
    __tablename__ = "workers"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    role = Column(String(80), nullable=True)
