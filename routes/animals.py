from fastapi import APIRouter, HTTPException
import logging
from Models.models import Animal
from schemas import AnimalResponse

router = APIRouter()

# Примерная имитация БД животных
_fake_db = {
    1: Animal(id=1, name='Rex', age=5, adopted=False, health_status='healthy'),
    2: Animal(id=2, name='Molly', age=3, adopted=True, health_status='sick'),
}

@router.get("/{animal_id}", response_model=AnimalResponse)
def get_animal(animal_id: int):
    logger = logging.getLogger("animals")

    animal = _fake_db.get(animal_id)
    if not animal:
        logger.error(f"Animal with id={animal_id} not found")
        raise HTTPException(status_code=404, detail="Animal not found")

    # Проверка возраста
    if animal.age < 0:
        logger.error(f"Invalid age for animal id={animal_id}: {animal.age}")
        raise HTTPException(status_code=400, detail="Age cannot be negative")

    return animal
