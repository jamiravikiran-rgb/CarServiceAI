from fastapi import APIRouter
from backend.app.schemas.car import Car

router = APIRouter()

cars = []   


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
def get_cars():
    return cars

@router.post("/cars")
def add_car(car: Car):
    cars.append(car)
    return {"message": "Car added successfully", "data": car}    