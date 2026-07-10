from fastapi import HTTPException


class ResourceNotFoundException(HTTPException):
    def __init__(self, detail="Resource Not Found"):
        super().__init__(status_code=404, detail=detail)