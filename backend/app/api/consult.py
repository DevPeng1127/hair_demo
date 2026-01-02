from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services import data_service
from app.ai import style_service, openai_service

router = APIRouter()

class ConsultRequest(BaseModel):
    image_id: str

class ConsultResponse(BaseModel):
    recommended_style_id: str
    recommended_style_name: str  # Added field for Korean name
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

    # Get the style object to retrieve the Korean name
    style_obj = style_service.get_style_by_id(recommended_id)
    # Fallback name if style not found (should not happen usually)
    style_name = style_obj["name_ko"] if style_obj else recommended_id

    # Replace all style IDs in the text with their Korean names
    all_styles = style_service.get_all_styles()
    for style in all_styles:
        # Replace 'style_id' with 'name_ko'
        # Also handle cases where ID might be quoted or not
        text = text.replace(f"'{style['style_id']}'", style['name_ko'])
        text = text.replace(f'"{style["style_id"]}"', style['name_ko'])
        text = text.replace(style['style_id'], style['name_ko'])

    # Store the consultation result
    data_service.store_consultation(
        image_id=request.image_id,
        recommended_style_id=recommended_id,
        consultation_text=text,
    )

    return ConsultResponse(
        recommended_style_id=recommended_id,
        recommended_style_name=style_name,
        consultation_text=text,
    )
