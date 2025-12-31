from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from typing import List, Dict, Any
from app.services import data_service
from app.ai import style_service
import os

router = APIRouter()

@router.get("/image/result/{result_id}")
def get_result_image(result_id: str):
    """
    Returns the generated result image file.
    """
    path = data_service.get_result_path(result_id)
    if not path or not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Result image not found")
    return FileResponse(path)

@router.get("/styles", response_model=List[Dict[str, Any]])
def get_styles():
    """
    Returns the list of all available hair styles from styles.json.
    """
    return style_service.get_all_styles()

@router.get("/result/{result_id}")
def get_result_details(result_id: str):
    """
    (Optional) Returns a consolidated object with all details for a given result.
    """
    metadata = data_service.get_result_metadata(result_id)
    if not metadata:
        raise HTTPException(status_code=404, detail="Result not found")
    
    # You might want to add original image URL and result image URL here as well
    # For example:
    # metadata['original_image_url'] = f"/api/upload/image/original/{metadata['image_id']}"
    # metadata['result_image_url'] = f"/api/result/image/result/{metadata['result_id']}"

    return metadata
