from repositories.car_repo import *
from schemas.car_schema import Car
from bson import ObjectId

def format_car(car):
    car["_id"] = str(car["_id"])
    return car

def create_car_service(car: Car):
    result = create_car(car.model_dump())
    return {"message": "car created", "id": str(result.inserted_id)}

def get_all_cars_service():
    cars = get_all_cars()
    return [format_car(car) for car in cars]

def get_car_by_id_service(car_id):
    try:
        car = get_car_by_id(car_id)
    except:
        return {"error": "Invalid ID"}
    if not car:
        return {"error": "car not found"}
    return format_car(car)

def update_car_service(car_id, car):
    try:
        result = update_car(car_id, car.model_dump())
    except:
        return {"error": "Invalid ID"}
    if result.matched_count == 0:
        return {"error": "car not found"}
    return {"message": "car Updated"}

def delete_car_service(car_id):
    try:
        result = delete_car(car_id)
    except:
        return {"error": "Invalid ID"}
    if result.deleted_count == 0:
        return {"error": "car not found"}
    return {"message": "car deleted"}