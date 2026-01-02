import json
import random
from typing import Dict, Any, List
from openai import OpenAI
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
            "consultation_text": "AI 설정이 되어있지 않습니다. 랜덤 추천입니다.\n- 이유: 운명이 이 스타일을 선택했습니다.\n- 팁: 자신감을 가지세요!\n- 주의: 너무 멋져질 수 있습니다."
        }

    client = OpenAI(api_key=settings.OPENAI_API_KEY)

    # Construct the prompt
    styles_str = ", ".join(style_ids)
    system_prompt = (
        "You are a professional hair stylist consultant. "
        "Analyze the user's request and recommend the best hair style from the provided list. "
        "You MUST respond in Korean."
    )
    
    user_prompt = (
        f"Here is the list of available hair styles: [{styles_str}]. "
        "Please recommend one style that would best fit the user. "
        "Consider the user's face shape, personal color, and overall vibe to make the best recommendation. "
        "(Since we are currently simulating the analysis, assume a common face shape like oval or round that fits the style well). "
        "Provide the response in the following JSON format:\n"
        "{\n"
        '  "recommended_style_id": "ONE_OF_THE_STYLE_IDS",\n'
        '  "consultation_text": "Detailed consultation in Korean. Include Reason (mentioning face shape/color), Styling Tip, and Caution."\n'
        "}\n"
        "The 'consultation_text' should be friendly, professional, and written in Korean."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo", # Or gpt-4o if available/preferred
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.7,
        )

        content = response.choices[0].message.content
        if not content:
             raise ValueError("Empty response from OpenAI")

        response_data = json.loads(content)

        # Validate the recommended_style_id from the LLM response
        if response_data.get("recommended_style_id") not in style_ids:
            # If LLM hallucinates a style ID, fallback to a random valid one but keep the text if possible
            valid_style = random.choice(style_ids)
            response_data["recommended_style_id"] = valid_style

        return response_data

    except Exception as e:
        print(f"OpenAI API Error: {e}")
        # Fallback if API fails
        random_style = get_random_style()
        return {
            "recommended_style_id": random_style["style_id"] if random_style else "default_style",
            "consultation_text": "AI 분석 중 오류가 발생했습니다. 대신 이 스타일을 추천해 드려요!\n(오류 내용: API 호출 실패)"
        }
