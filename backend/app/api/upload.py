from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from app.services import file_service, data_service
import os

router = APIRouter()

@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    """
    Handles image upload.
    Saves the file to storage/original/{image_id}.{ext}
    Returns the image_id and original filename.
    """
    image_id, file_path = await file_service.save_upload_file(file)
    data_service.store_image_path(image_id, file_path)
    
    return {"image_id": image_id, "filename": file.filename}

@router.get("/image/original/{image_id}")
def get_original_image(image_id: str):
    """
    Returns the original uploaded image file.
    """
    path = data_service.get_image_path(image_id)
    if not path or not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Image not found")
    return FileResponse(path)
