import json
import random
from typing import Dict, Any, List
from app.core.config import settings
from app.ai.style_service import get_style_ids, get_random_style

def get_consultation_from_openai(image_id: str, style_ids: List[str]) -> Dict[str, Any]:
    """
    Calls OpenAI to get a style recommendation.
    Returns a dictionary with "recommended_style_id" and "consultation_text".
    """
    if not settings.OPENAI_API_KEY:
        # Fallback to random if API key is not set
        random_style = get_random_style()
        return {
            "recommended_style_id": random_style["style_id"] if random_style else "default_style",
            "consultation_text": "AI is not configured. This is a random recommendation.\n- Reason: Because the stars aligned.\n- Tip: Trust your gut.\n- Warning: May cause fabulousness."
        }

    # TODO: Implement actual OpenAI API call
    # For now, we simulate a response
    
    # Simulate a JSON response from the LLM
    recommended_style_id = random.choice(style_ids)
    llm_response_json_str = json.dumps({
        "recommended_style_id": recommended_style_id,
        "consultation_text": (
            f"Based on our analysis, the '{recommended_style_id}' style would be a great fit.\n"
            "- **Reason**: This style complements your features and gives a modern look.\n"
            "- **Styling Tip**: Use a light-hold spray to maintain volume without stiffness.\n"
            "- **Caution**: Over-styling can lead to hair damage. Use heat protectant."
        )
    })

    try:
        response_data = json.loads(llm_response_json_str)
        # Validate the recommended_style_id from the LLM response
        if response_data.get("recommended_style_id") not in get_style_ids():
            raise ValueError("Invalid style_id from LLM")
        return response_data
    except (json.JSONDecodeError, ValueError):
        # Fallback if LLM response is malformed or invalid
        random_style = get_random_style()
        return {
            "recommended_style_id": random_style["style_id"] if random_style else "default_style",
            "consultation_text": "AI response was invalid. This is a fallback recommendation."
        }
