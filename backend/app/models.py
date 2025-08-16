from sqlalchemy import Column, Integer, String
from .database import Base

class Crop(Base):
    __tablename__ = "crops"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    variety = Column(String(100), nullable=True)

from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Seeding(Base):
    __tablename__ = "seedings"
    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=True, index=True)
    tray_count = Column(Integer, nullable=True)
    notes = Column(String(255), nullable=True)

    # optional relationship (not required for your endpoints to work)
    crop = relationship("Crop", lazy="joined", viewonly=True)
