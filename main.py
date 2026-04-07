from fastapi import FastAPI
from routers.car_router import router

app = FastAPI()

app.include_router(router)

@app.get("/")
async def home():
    return {"message": "Bem Vindo a AutoCar, sua loja de automoveis"}