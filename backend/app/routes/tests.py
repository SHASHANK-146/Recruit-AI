from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_tests():
    return {"message": "Tests API is working"}