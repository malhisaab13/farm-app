from pydantic import BaseModel

class CropCreate(BaseModel):
    name: str
    variety: str | None = None

class CropOut(CropCreate):
    id: int
    class Config:
        from_attributes = True

class SeedingCreate(BaseModel):
    crop_id: int | None = None
    tray_count: int | None = None
    notes: str | None = None

class SeedingOut(SeedingCreate):
    id: int
    class Config:
        from_attributes = True
