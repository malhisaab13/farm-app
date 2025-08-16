from sqlalchemy.orm import Session
from . import models, schemas

def create_crop(db: Session, data: schemas.CropCreate):
    crop = models.Crop(name=data.name, variety=data.variety)
    db.add(crop); db.commit(); db.refresh(crop)
    return crop

def list_crops(db: Session):
    return db.query(models.Crop).order_by(models.Crop.name).all()

def create_seeding(db: Session, data: schemas.SeedingCreate):
    seeding = models.SeedingLog(
        crop_id=data.crop_id,
        trays=data.trays,
        date=data.date,
        location=data.location,
    )
    db.add(seeding); db.commit(); db.refresh(seeding)
    return seeding

def list_seedings(db: Session):
    return db.query(models.SeedingLog).order_by(models.SeedingLog.date.desc()).all()
