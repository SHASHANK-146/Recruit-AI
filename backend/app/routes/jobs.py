from fastapi import APIRouter

print("Jobs router loaded")

router = APIRouter()

@router.get("/")
def get_jobs():
    return {"message": "Jobs API is working"}