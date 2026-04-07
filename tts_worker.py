import sys
import json
import pyttsx3

def main():
    if len(sys.argv) < 2:
        return
        
    try:
        data = json.loads(sys.argv[1])
        cmd = data.get("cmd")
        text = data.get("text")
        rate = data.get("rate", 160)
        volume = data.get("volume", 0.85)
        
        engine = pyttsx3.init()
        engine.setProperty("rate", rate)
        engine.setProperty("volume", volume)
        
        if cmd == "speak":
            engine.say(text)
        elif cmd == "save":
            engine.save_to_file(text, data.get("filename", "output.wav"))
            
        engine.runAndWait()
    except Exception as e:
        print(f"Worker Error: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
