import uuid
import os
from fastapi import UploadFile
from app.core.config import settings

def get_storage_dir() -> str:
    return settings.STORAGE_DIR

def get_original_image_dir() -> str:
    return os.path.join(get_storage_dir(), "original")

def get_result_image_dir() -> str:
    return os.path.join(get_storage_dir(), "result")

def get_image_path(image_id: str, original: bool = True) -> str | None:
    dir_path = get_original_image_dir() if original else get_result_image_dir()
    # This is a simplified search. In a real scenario, you'd store the extension.
    for ext in ["png", "jpg", "jpeg", "webp"]:
        path = os.path.join(dir_path, f"{image_id}.{ext}")
        if os.path.exists(path):
            return path
    return None

async def save_upload_file(upload_file: UploadFile) -> tuple[str, str]:
    """Saves an uploaded file and returns the image_id and the full path."""
    ext = os.path.splitext(upload_file.filename)[1].lstrip('.')
    image_id = str(uuid.uuid4())
    
    original_dir = get_original_image_dir()
    os.makedirs(original_dir, exist_ok=True)
    
    file_path = os.path.join(original_dir, f"{image_id}.{ext}")
    
    with open(file_path, "wb") as buffer:
        buffer.write(await upload_file.read())
        
    return image_id, file_path

def copy_to_result(original_image_path: str) -> tuple[str, str]:
    """Copies an original image to the result directory and returns the result_id and path."""
    ext = os.path.splitext(original_image_path)[1].lstrip('.')
    result_id = str(uuid.uuid4())
    
    result_dir = get_result_image_dir()
    os.makedirs(result_dir, exist_ok=True)
    
    result_path = os.path.join(result_dir, f"{result_id}.{ext}")
    
    import shutil
    shutil.copy(original_image_path, result_path)
    
    return result_id, result_path

def save_result_image(image_data: bytes) -> tuple[str, str]:
    """Saves image binary data to the result directory and returns the result_id and path."""
    result_id = str(uuid.uuid4())
    ext = "png"  # Gemini API likely returns png
    
    result_dir = get_result_image_dir()
    os.makedirs(result_dir, exist_ok=True)
    
    result_path = os.path.join(result_dir, f"{result_id}.{ext}")
    
    with open(result_path, "wb") as buffer:
        buffer.write(image_data)
        
    return result_id, result_path