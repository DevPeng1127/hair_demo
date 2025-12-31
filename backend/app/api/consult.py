from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services import data_service
from app.ai import style_service, openai_service

router = APIRouter()

class ConsultRequest(BaseModel):
    image_id: str

class ConsultResponse(BaseModel):
    recommended_style_id: str
    consultation_text: str

@router.post("/consult", response_model=ConsultResponse)
def consult_hair(request: ConsultRequest):
    """
    Provides a hair style consultation based on an uploaded image.
    - If OPENAI_API_KEY is set, it calls the LLM to get a recommendation.
    - Otherwise, it returns a random recommendation.
    The result is stored in memory.
    """
    if not data_service.get_image_path(request.image_id):
        raise HTTPException(status_code=404, detail="Image ID not found.")

    style_ids = style_service.get_style_ids()
    if not style_ids:
        raise HTTPException(status_code=500, detail="Styles not loaded.")

    consultation_result = openai_service.get_consultation_from_openai(
        request.image_id, style_ids
    )
    
    recommended_id = consultation_result["recommended_style_id"]
    text = consultation_result["consultation_text"]

    # Store the consultation result
    data_service.store_consultation(
        image_id=request.image_id,
        recommended_style_id=recommended_id,
        consultation_text=text,
    )

    return ConsultResponse(
        recommended_style_id=recommended_id,
        consultation_text=text,
    )
