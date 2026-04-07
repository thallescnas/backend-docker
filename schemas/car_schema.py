from pydantic import BaseModel

class Car(BaseModel):
    model: str
    ano: int
    fabricante: str
    proprietario: str