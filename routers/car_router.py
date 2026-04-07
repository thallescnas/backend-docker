from fastapi import APIRouter
from schemas.car_schema import Car
from services.car_service import *

router = APIRouter()
#GET/All cars
@router.get("/cars")
def list_cars():
    return get_all_cars_service()

#POST - CREATE CAR
@router.post("/cars")
def create_car(car: Car):
    return create_car_service(car)
    
#GET - CAR BY ID
@router.get("/cars/{car_id}")
def get_car(car_id: str):
    return get_car_by_id_service(car_id)

#UPDATE
@router.put("/cars/{car_id}")
def update_car(car_id: str, car: Car):
    return update_car_service(car_id, car)

#DELETE
@router.delete("/cars/{car_id}")
def delete_car(car_id: str):
    return delete_car_service(car_id)