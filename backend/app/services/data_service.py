from typing import Dict, Any, Optional

# In-memory storage using dictionaries
image_path_db: Dict[str, str] = {}  # image_id -> filepath
result_path_db: Dict[str, str] = {} # result_id -> filepath
consultation_db: Dict[str, Dict[str, Any]] = {} # image_id -> {recommended_style_id, consultation_text}
result_metadata_db: Dict[str, Dict[str, Any]] = {} # result_id -> {image_id, result_id, style_id, consultation_text}


def store_image_path(image_id: str, filepath: str):
    image_path_db[image_id] = filepath

def get_image_path(image_id: str) -> Optional[str]:
    return image_path_db.get(image_id)

def store_result_path(result_id: str, filepath: str):
    result_path_db[result_id] = filepath

def get_result_path(result_id: str) -> Optional[str]:
    return result_path_db.get(result_id)

def store_consultation(image_id: str, recommended_style_id: str, consultation_text: str):
    consultation_db[image_id] = {
        "recommended_style_id": recommended_style_id,
        "consultation_text": consultation_text,
    }

def get_consultation(image_id: str) -> Optional[Dict[str, Any]]:
    return consultation_db.get(image_id)

def store_result_metadata(result_id: str, image_id: str, style_id: str, consultation_text: str):
    result_metadata_db[result_id] = {
        "image_id": image_id,
        "result_id": result_id,
        "style_id": style_id,
        "consultation_text": consultation_text,
    }

def get_result_metadata(result_id: str) -> Optional[Dict[str, Any]]:
    return result_metadata_db.get(result_id)
