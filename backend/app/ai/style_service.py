import json
import os
from typing import List, Dict, Any, Optional
import random

def _load_styles() -> List[Dict[str, Any]]:
    path = os.path.join(os.path.dirname(__file__), "..", "data", "styles.json")
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

STYLES = _load_styles()

def get_all_styles() -> List[Dict[str, Any]]:
    return STYLES

def get_style_by_id(style_id: str) -> Optional[Dict[str, Any]]:
    for style in STYLES:
        if style['style_id'] == style_id:
            return style
    return None

def get_random_style() -> Optional[Dict[str, Any]]:
    if not STYLES:
        return None
    return random.choice(STYLES)

def get_style_ids() -> List[str]:
    return [style['style_id'] for style in STYLES]
