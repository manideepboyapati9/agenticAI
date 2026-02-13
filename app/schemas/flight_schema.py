from pydantic import BaseModel

class FlightOption(BaseModel):
    airline: str
    price: float
    departure: str
    arrival: str
