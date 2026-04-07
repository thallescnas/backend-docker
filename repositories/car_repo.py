from database import cars_collection
from bson import ObjectId

def create_car(car_dict):
    return cars_collection.insert_one(car_dict)

def get_all_cars():
    return list(cars_collection.find())

def get_car_by_id(car_id):
    return cars_collection.find_one({"_id": ObjectId(car_id)})

def update_car(car_id, car_dict):
    return cars_collection.update_one(
        {"_id": ObjectId(car_id)},
        {"$set": car_dict}
    )

def delete_car(car_id):
    return cars_collection.delete_one(
        {"_id": ObjectId(car_id)}
    )