from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_ats():
    return {"message": "ATS API is working"}