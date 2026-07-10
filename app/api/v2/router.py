from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def version_two():

    return {
        "message": "Enterprise ERP API Version 2"
    }