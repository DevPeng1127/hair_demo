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
4.  ONLY change the hairstyle as described.
5.  Do NOT excessively alter the forehead or hairline.
6.  The result should look like a natural salon finish, minimizing any synthetic appearance.
7.  **CRITICAL: OUTPUT AN IMAGE ONLY. DO NOT RETURN TEXT.**
8.  If you cannot generate an image, return an error.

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

        # Handle transparency (Alpha channel)
        # If the image has an alpha channel (RGBA), composite it over a white background
        if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
            # Create a white background image
            background = Image.new('RGB', img.size, (255, 255, 255))
            # Paste the image on top of the background using the alpha channel as mask
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[3]) # 3 is the alpha channel
            img = background
        elif img.mode != 'RGB':
            # Convert other modes (like CMYK) to RGB
            img = img.convert('RGB')

        # Strengthen the prompt to enforce image generation
        full_prompt = (
            f"CHANGE THE HAIRSTYLE of the person in the image to: {style_prompt}.\n"
            f"{COMMON_INSTRUCTIONS}\n"
            "Generate a high-quality photo result."
        )

        # Attempt to use the configured model without forcing mime_type
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL_ID,
            contents=[full_prompt, img]
        )
        
        # Check response
        if not response.candidates:
             raise ValueError("Invalid response from Gemini API: No candidates found.")

        # Try to extract image data
        generated_image_data = None

        # Check for inline data (image)
        for part in response.candidates[0].content.parts:
            if hasattr(part, 'inline_data') and part.inline_data:
                generated_image_data = part.inline_data.data
                break

        if not generated_image_data:
             # If no image found, check if there is text explaining why
             text_content = ""
             for part in response.candidates[0].content.parts:
                 if hasattr(part, 'text') and part.text:
                     text_content += part.text

             # Log the text response for debugging but raise error to trigger fallback
             raise ValueError(f"Gemini returned text instead of image: {text_content[:100]}...")

        result_id, result_path = file_service.save_result_image(generated_image_data)
        data_service.store_result_path(result_id, result_path)

        logging.info(f"Successfully generated image {result_id} using Gemini model {settings.GEMINI_MODEL_ID}.")
        return result_id

    except Exception as e:
        logging.error(f"Gemini API call failed: {e}")
        # Fallback: Copy original image
        result_id, result_path = file_service.copy_to_result(original_image_path)
        data_service.store_result_path(result_id, result_path)
        return result_id
