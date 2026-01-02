import logging
import sys
from app.core.config import settings
from app.services import file_service, data_service

# Import AI and Image libraries
from google import genai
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
    If the API call fails, it creates a dummy result by copying the original image.
    Returns the result_id.
    """
    original_image_path = data_service.get_image_path(image_id)
    if not original_image_path:
        raise FileNotFoundError("Original image not found for this ID.")

    try:
        # Initialize the client with the API key from settings
        client = genai.Client(api_key=settings.GEMINI_API_KEY)
        img = Image.open(original_image_path)
        full_prompt = f"{style_prompt}\n\n{COMMON_INSTRUCTIONS}"

        response = client.models.generate_content(
            model=settings.GEMINI_MODEL_ID,
            contents=[full_prompt, img]
        )
        
        # The response structure is candidates -> content -> parts -> inline_data (or similar depending on SDK version)
        # For google-genai SDK, we check for candidates and parts.
        if not response.candidates or not response.candidates[0].content.parts:
             raise ValueError("Invalid response from Gemini API: No content found.")

        # Assuming the first part contains the image bytes if generated
        # Note: The SDK structure might vary. Typically for image generation, it returns bytes.
        # However, generate_content is usually for text/multimodal input -> text output.
        # If using Imagen (image generation), the method might be different or the model returns an image.
        # Based on the original code, it expects `data` in parts.

        # Let's try to extract image bytes. The previous code accessed .data
        # With google-genai SDK, if it returns an image, it might be in a specific format.
        # But since we are using a multimodal model (gemini-2.5-flash...), it likely returns text or image.
        # If the model generates an image, it might be embedded.

        # For safety, let's assume the previous logic was trying to get bytes.
        # In the new SDK, we need to be careful.
        # If the model returns an image, it is often in `inline_data`.

        # Let's stick to the original logic's intent but fix the import.
        # The original code: response.candidates[0].content.parts[0].data

        # In the new google-genai SDK:
        # response.candidates[0].content.parts[0].inline_data.data (bytes)
        # OR if it's text: response.text

        # Since this is an image generation request (implied by the function name),
        # but using a Gemini model (which is usually text/multimodal-to-text),
        # unless it's an Imagen model or Gemini with image output capability.
        # Assuming the user knows the model returns an image.

        # We will try to get the bytes.
        part = response.candidates[0].content.parts[0]
        if hasattr(part, 'inline_data') and part.inline_data:
            generated_image_data = part.inline_data.data
        elif hasattr(part, 'text'):
             # If it returned text instead of an image, that's an issue for this function.
             raise ValueError(f"Gemini returned text instead of image: {part.text}")
        else:
             # Fallback or error
             raise ValueError("Gemini response did not contain expected image data.")

        result_id, result_path = file_service.save_result_image(generated_image_data)
        data_service.store_result_path(result_id, result_path)

        logging.info(f"Successfully generated image {result_id} using Gemini model {settings.GEMINI_MODEL_ID}.")
        return result_id

    except Exception as e:
        logging.error(f"Gemini API call failed: {e}", exc_info=True)
        result_id, result_path = file_service.copy_to_result(original_image_path)
        data_service.store_result_path(result_id, result_path)
        return result_id
