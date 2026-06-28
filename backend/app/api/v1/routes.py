from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.database.database import get_db
from backend.app.models.car import Car
from backend.app.schemas.car import CarCreate, CarResponse      

router = APIRouter()

@router.get("/")
def home():
    return {"message": "Welcome to Car Service AI"} 

@router.get("/health")
def health():
    return {
        "status": "Running",
        "application": "Car Service AI"
    }

@router.get("/cars")
def get_cars(db: Session = Depends(get_db)):
    return db.query(Car).all()

@router.post("/cars")
def add_car(car: CarCreate, db: Session = Depends(get_db)):
    new_car = Car(brand=car.brand, model=car.model, year=car.year, price=car.price)
    db.add(new_car)
    db.commit()
    db.refresh(new_car)

    return {"message": "Car added successfully", "data": new_car}    