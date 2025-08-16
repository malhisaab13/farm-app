from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from .database import SessionLocal, engine
from . import models, schemas, crud

app = FastAPI(title="Farm Backend")

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"ok": True}

@app.post("/crops", response_model=schemas.CropOut)
def create_crop(payload: schemas.CropCreate, db: Session = Depends(get_db)):
    return crud.create_crop(db, payload)

@app.get("/crops", response_model=list[schemas.CropOut])
def get_crops(db: Session = Depends(get_db)):
    return crud.list_crops(db)

@app.post("/seedings", response_model=schemas.SeedingOut)
def create_seeding(payload: schemas.SeedingCreate, db: Session = Depends(get_db)):
    return crud.create_seeding(db, payload)

@app.get("/seedings", response_model=list[schemas.SeedingOut])
def get_seedings(db: Session = Depends(get_db)):
    return crud.list_seedings(db)
