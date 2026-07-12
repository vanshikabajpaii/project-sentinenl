from fastapi import APIRouter
from app.services.weather_service import get_weather

router=APIRouter()

@router.get("/weather")
def weather():
    latitude=26.8467
    longitude=80.9462

    return get_weather(latitude, longitude)