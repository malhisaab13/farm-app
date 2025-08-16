from sqlalchemy.orm import Session
from . import models, schemas

def create_crop(db: Session, data: schemas.CropCreate) -> models.Crop:
    obj = models.Crop(name=data.name, variety=data.variety)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def list_crops(db: Session) -> list[models.Crop]:
    return db.query(models.Crop).all()

def create_seeding(db: Session, data: schemas.SeedingCreate) -> models.Seeding:
    obj = models.Seeding(
        crop_id=data.crop_id,
        tray_count=data.tray_count,
        notes=data.notes,
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def list_seedings(db: Session) -> list[models.Seeding]:
    return db.query(models.Seeding).all()
