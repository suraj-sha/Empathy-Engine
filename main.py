"""
main.py
CLI interface for the Empathy Engine.
"""

import os
import argparse
from datetime import datetime
import nltk

from emotion_detector import EmotionDetector
from tts_engine import TTSEngine
from config import get_scaled_voice_params

# Auto-download required NLTK data on first run
nltk.download('vader_lexicon', quiet=True)

def print_summary(emotion: str, intensity: float, rate: int, volume: float):
    """
    Prints a formatted summary box for the detected emotion.
    """
    print("┌─────────────────────────────────────┐")
    print(f"│ Detected Emotion : {emotion:<17}│")
    print(f"│ Confidence       : {intensity * 100:>4.1f}%            │")
    print(f"│ Voice Rate       : {rate:<3} wpm            │")
    print(f"│ Voice Volume     : {volume:<4.2f}                │")
    print("└─────────────────────────────────────┘")

def process_text(text: str, detector: EmotionDetector, tts: TTSEngine, mode: str, interactive: bool = False, save_only: bool = False):
    """
    Analyzes text, prints output, and speaks or saves the audio.
    """
    try:
        # Detect emotion
        result = detector.detect(text, mode=mode)
        emotion = result["emotion"]
        intensity = result["intensity"]
        
        # Get actual voice parameters for display
        params = get_scaled_voice_params(emotion, intensity)
        
        # Print summary
        print_summary(emotion, intensity, params["rate"], params["volume"])
        
        if save_only:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"output_{timestamp}.wav"
            tts.save_to_file(text, result, filename)
            print(f"Audio saved to: {filename}")
        else:
            tts.speak_with_emotion(text, result)
            
            if interactive:
                # Offer to save if not already purely saving
                choice = input("Save audio? (y/n): ").strip().lower()
                if choice == 'y':
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"output_{timestamp}.wav"
                    tts.save_to_file(text, result, filename)
                    print(f"Audio saved to: {filename}")
                    
    except Exception as e:
        print(f"Error processing text: {e}")

def main():
    """
    Entry point that configures and executes CLI args logic.
    """
    parser = argparse.ArgumentParser(description="Empathy Engine - Emotionally-aware Text-to-Speech")
    parser.add_argument("--text", type=str, help="The text to analyze and speak.")
    parser.add_argument("--save", action="store_true", help="Save the audio to a file instead of speaking.")
    parser.add_argument("--mode", type=str, choices=["basic", "advanced"], default="advanced", 
                        help="Choose emotion detection mode (basic/advanced). Default is advanced.")
    parser.add_argument("--interactive", action="store_true", help="Start the interactive REPL loop.")
    
    args = parser.parse_args()
    
    # Show help if no action requested
    if not any([args.text, args.interactive]):
        parser.print_help()
        return

    print("Initializing Empathy Engine components...")
    
    try:
        detector = EmotionDetector()
        tts = TTSEngine()
    except Exception as e:
        print(f"Initialization Failed: {e}")
        return
        
    if args.interactive:
        print("\n--- Empathy Engine Interactive Mode ---")
        while True:
            try:
                text = input("\nEnter text (or 'quit' to exit): ").strip()
                if text.lower() == 'quit':
                    break
                if not text:
                    continue
                    
                process_text(text, detector, tts, args.mode, interactive=True)
            except KeyboardInterrupt:
                print("\nExiting interactive mode.")
                break
            except EOFError:
                print("\nExiting interactive mode.")
                break
    elif args.text:
        process_text(args.text, detector, tts, args.mode, interactive=False, save_only=args.save)

if __name__ == "__main__":
    main()
