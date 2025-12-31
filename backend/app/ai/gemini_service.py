import logging
from app.core.config import settings
from app.services import file_service, data_service

# Import AI and Image libraries
import google.generativeai as genai
from PIL import Image

# Common instructions for the AI model
COMMON_INSTRUCTIONS = """
**MUST FOLLOW RULES:**
1.  Do NOT change the person's facial features, skin tone, expression, gaze, or perceived age.
2.  Do NOT change the background, clothing, or any accessories (e.g., glasses, earrings).
3.  Maintain the original lighting, color tone, and camera angle as much as possible.
4.  ONLY change the hairstyle.
5.  Do NOT excessively alter the forehead or hairline.
6.  The result should look like a natural salon finish, minimizing any synthetic appearance.

**Note on Watermarks**: The generated image may contain a SynthID watermark.
"""

def generate_image_with_gemini(image_id: str, style_prompt: str) -> str:
    """
    Generates a new image using the Gemini API.
    If GEMINI_API_KEY is not set or the API call fails, it creates a dummy result
    by copying the original image.
    Returns the result_id.
    """
    original_image_path = data_service.get_image_path(image_id)
    if not original_image_path:
        raise FileNotFoundError("Original image not found for this ID.")

    # Fallback to dummy if API key is not configured
    if not settings.GEMINI_API_KEY:
        logging.warning("GEMINI_API_KEY not set. Falling back to dummy image copy.")
        result_id, result_path = file_service.copy_to_result(original_image_path)
        data_service.store_result_path(result_id, result_path)
        return result_id

    try:
        # Configure the Gemini API
        genai.configure(api_key=settings.GEMINI_API_KEY)

        # Load the original image
        img = Image.open(original_image_path)

        # Create the full text prompt
        full_prompt = f"{style_prompt}\n\n{COMMON_INSTRUCTIONS}"

        # Call the model
        model = genai.GenerativeModel(settings.GEMINI_MODEL_ID)
        response = model.generate_content([full_prompt, img])

        # The response is expected to contain the image data directly in `response.parts[0].data`
        # as per documentation for image generation models.
        if not response.parts or not hasattr(response.parts[0], 'data'):
             raise ValueError("Invalid response from Gemini API: No image data found.")

        generated_image_data = response.parts[0].data

        # Save the new image
        result_id, result_path = file_service.save_result_image(generated_image_data)
        data_service.store_result_path(result_id, result_path)

        logging.info(f"Successfully generated image {result_id} using Gemini model {settings.GEMINI_MODEL_ID}.")
        return result_id

    except Exception as e:
        logging.error(f"Gemini API call failed: {e}. Falling back to dummy image copy.")
        # Fallback to dummy on any exception during the API call
        result_id, result_path = file_service.copy_to_result(original_image_path)
        data_service.store_result_path(result_id, result_path)
        return result_id
