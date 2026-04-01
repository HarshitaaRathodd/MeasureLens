from fastapi import APIRouter, UploadFile, File
from app.services.preprocess import process_image

router = APIRouter()

@router.post("/measure")
async def measure(file: UploadFile = File(...)):
    result = process_image(file)
    return {"result": result}
