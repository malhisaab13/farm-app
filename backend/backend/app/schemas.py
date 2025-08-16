from pydantic import BaseModel
from datetime import date
from typing import Optional

class CropCreate(BaseModel):
    name: str
    variety: Optional[str] = None

class CropOut(BaseModel):
    id: int
    name: str
    variety: Optional[str] = None
    class Config: from_attributes = True

class SeedingCreate(BaseModel):
    crop_id: int
    trays: int
    date: date
    location: Optional[str] = None

class SeedingOut(BaseModel):
    id: int
    crop_id: int
    trays: int
    date: date
    location: Optional[str] = None
    class Config: from_attributes = True
