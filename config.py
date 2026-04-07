"""
config.py
Defines the emotion-to-voice mapping and scaling logic for the Text-to-Speech (TTS) engine.
"""

EMOTION_VOICE_MAP = {
    "happy": {
        "rate": 195,
        "volume": 0.95,
        "description": "Upbeat, energetic, fast-paced"
    },
    "frustrated": {
        "rate": 130,
        "volume": 0.80,
        "description": "Slow, heavy, deliberate"
    },
    "concerned": {
        "rate": 145,
        "volume": 0.75,
        "description": "Careful, measured, soft"
    },
    "neutral": {
        "rate": 160,
        "volume": 0.85,
        "description": "Calm, steady, balanced"
    }
}

def get_scaled_voice_params(emotion: str, intensity: float) -> dict:
    """
    Calculates the scaled rate and volume based on emotion and intensity.
    
    Args:
        emotion (str): The detected emotion category.
        intensity (float): The confidence score / intensity of the emotion (0.0 to 1.0).
        
    Returns:
        dict: A dictionary containing the scaled "rate" and "volume".
    """
    if emotion not in EMOTION_VOICE_MAP:
        emotion = "neutral"
        
    base_rate = EMOTION_VOICE_MAP[emotion]["rate"]
    base_volume = EMOTION_VOICE_MAP[emotion]["volume"]
    
    # Neutral baselines required for scaling
    neutral_rate = 160
    neutral_volume = 0.85
    
    # Intensity scaling formula: neutral + (base - neutral) * intensity
    scaled_rate = int(neutral_rate + (base_rate - neutral_rate) * intensity)
    scaled_volume = neutral_volume + (base_volume - neutral_volume) * intensity
    
    return {
        "rate": scaled_rate,
        # Ensure volume stays within the valid 0.0 to 1.0 range
        "volume": max(0.0, min(1.0, scaled_volume)) 
    }
