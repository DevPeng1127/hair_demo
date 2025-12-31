from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services import data_service
from app.ai import style_service, gemini_service

router = APIRouter()

class ComposeRequest(BaseModel):
    image_id: str
    style_id: str

class ComposeResponse(BaseModel):
    result_id: str

@router.post("/compose", response_model=ComposeResponse)
def compose_image(request: ComposeRequest):
    """
    Generates a new image by composing the original image with a selected style.
    - If GEMINI_API_KEY is set, it calls the AI to generate the image.
    - Otherwise, it creates a dummy result by copying the original.
    """
    # Validate image_id
    if not data_service.get_image_path(request.image_id):
        raise HTTPException(status_code=404, detail="Image ID not found.")

    # Validate style_id
    style = style_service.get_style_by_id(request.style_id)
    if not style:
        raise HTTPException(status_code=400, detail="Style ID not found.")

    # Combine prompts for the generative AI
    base_prompt = "Keep the person's face and background, but change only the hair style as described."
    full_prompt = f"{style['compose_prompt']}. {base_prompt}"

    # Generate the image
    result_id = gemini_service.generate_image_with_gemini(
        image_id=request.image_id,
        style_prompt=full_prompt
    )

    # Store metadata for the result
    consultation = data_service.get_consultation(request.image_id)
    consultation_text = consultation["consultation_text"] if consultation else "N/A"
    
    data_service.store_result_metadata(
        result_id=result_id,
        image_id=request.image_id,
        style_id=request.style_id,
        consultation_text=consultation_text
    )

    return ComposeResponse(result_id=result_id)
