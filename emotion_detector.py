"""
emotion_detector.py
Provides the EmotionDetector class for analyzing text and extracting emotions.
Supports a basic VADER mode and an advanced Hugging Face Transformer mode.
"""

import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

class EmotionDetector:
    """
    Analyzes text to detect emotion and confidence intensity.
    """
    def __init__(self):
        """
        Initializes both the basic and advanced emotion detection models.
        """
        self.basic_analyzer = SentimentIntensityAnalyzer()
        self.advanced_pipeline = None
        
        # Try loading the Hugging Face pipeline, provide a clean fallback if missing
        try:
            from transformers import pipeline
            # top_k=None returns scores for all labels
            self.advanced_pipeline = pipeline(
                "text-classification", 
                model="j-hartmann/emotion-english-distilroberta-base", 
                top_k=None
            )
        except Exception as e:
            print(f"Warning: Failed to load advanced model ({e}). Will fallback to basic mode.")

    def detect_basic(self, text: str) -> dict:
        """
        Uses VADER (Mode A) to detect simple text polarity.
        """
        scores = self.basic_analyzer.polarity_scores(text)
        compound = scores.get('compound', 0.0)
        
        # Map compound score to emotion
        if compound >= 0.35:
            emotion = "happy"
            intensity = min(1.0, compound) # Normalize somewhat simply for VADER
        elif compound <= -0.35:
            emotion = "frustrated"
            intensity = min(1.0, abs(compound))
        else:
            emotion = "neutral"
            # In neutral cases, high intensity means very close to 0 compound score
            intensity = 1.0 - abs(compound)
            
        return {
            "emotion": emotion,
            "intensity": round(intensity, 2),
            "raw_scores": scores
        }

    def detect_advanced(self, text: str) -> dict:
        """
        Uses the Hugging Face transformer model (Mode B) to detect granular emotion.
        """
        if not self.advanced_pipeline:
            # Fallback securely if the pipeline failed to initialize
            return self.detect_basic(text)
            
        try:
            results = self.advanced_pipeline(text)
            # The result format for top_k=None is a list of lists of dicts
            scores = results[0]
            
            # Find the top predicted label
            top_result = max(scores, key=lambda x: x['score'])
            top_label = top_result['label']
            confidence = top_result['score']
            
            # Restructure the raw_scores for clean output
            raw_scores = {item['label']: item['score'] for item in scores}
            
            # Map granular emotions to our specific voice categories
            if top_label in ["joy", "surprise"]:
                emotion = "happy"
            elif top_label in ["anger", "disgust"]:
                emotion = "frustrated"
            elif top_label in ["fear", "sadness"]:
                emotion = "concerned"
            else:
                emotion = "neutral"
                
            return {
                "emotion": emotion,
                "intensity": round(confidence, 2),
                "raw_scores": raw_scores
            }
        except Exception as e:
            print(f"Error during advanced detection: {e}. Falling back to basic mode.")
            return self.detect_basic(text)

    def detect(self, text: str, mode: str = "advanced") -> dict:
        """
        Main entry point for emotion detection. 
        Defaults to the advanced model, dropping back smoothly if requested or needed.
        """
        if mode == "advanced" and self.advanced_pipeline:
            return self.detect_advanced(text)
        return self.detect_basic(text)
