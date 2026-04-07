"""
tts_engine.py
Provides the TTSEngine class for playing and saving text-to-speech
with emotion-specific parameters.
"""

import subprocess
import json
import os
import sys
from config import get_scaled_voice_params

class TTSEngine:
    """
    Handles all text-to-speech operations with dynamic rate and volume adjustments.
    Uses ultra-fast lightweight subprocesses to completely bypass Windows COM freezing 
    while keeping latency down to milliseconds (prevents dragging in ML library overhead).
    """
    def __init__(self):
        """
        Initializes the engine paths.
        """
        self.worker_script = os.path.join(os.path.dirname(__file__), "tts_worker.py")

    def speak_with_emotion(self, text: str, emotion_result: dict) -> None:
        """
        Plays the speech with adjusted parameters based on the emotion.
        """
        emotion = emotion_result.get("emotion", "neutral")
        intensity = emotion_result.get("intensity", 0.0)
        params = get_scaled_voice_params(emotion, intensity)
        
        args = {
            "cmd": "speak",
            "text": text,
            "rate": params["rate"],
            "volume": params["volume"]
        }
        
        # Call entirely independent script; prevents ML reloading & freezes!
        subprocess.run([sys.executable, self.worker_script, json.dumps(args)], check=False)

    def save_to_file(self, text: str, emotion_result: dict, filename: str) -> str:
        """
        Saves the speech to a .wav file with adjusted parameters.
        """
        emotion = emotion_result.get("emotion", "neutral")
        intensity = emotion_result.get("intensity", 0.0)
        params = get_scaled_voice_params(emotion, intensity)
        
        args = {
            "cmd": "save",
            "text": text,
            "rate": params["rate"],
            "volume": params["volume"],
            "filename": filename
        }
        
        subprocess.run([sys.executable, self.worker_script, json.dumps(args)], check=False)
        return filename

    def get_voice_info(self) -> None:
        """
        Prints all available voices on the system.
        """
        import pyttsx3
        engine = pyttsx3.init()
        voices = engine.getProperty("voices")
        print("\nAvailable system voices:")
        for idx, voice in enumerate(voices):
            print(f"[{idx}] ID: {voice.id}")
            print(f"    Name: {voice.name}")
            print(f"    Languages: {voice.languages}")
            print(f"    Gender: {voice.gender}")
            print("-" * 30)
