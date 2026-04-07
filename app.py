"""
app.py
Flask Web Interface for the Empathy Engine.
"""

import os
from flask import Flask, request, jsonify, render_template_string
from emotion_detector import EmotionDetector
from tts_engine import TTSEngine
from config import get_scaled_voice_params

app = Flask(__name__)

# Ensure static folder exists for saving exported audio
os.makedirs("static", exist_ok=True)

# Initialize components
print("Initializing EmotionDetector and TTSEngine...")
try:
    detector = EmotionDetector()
    tts = TTSEngine()
except Exception as e:
    print(f"Error initializing components: {e}")
    detector = None
    tts = None

# Self-contained HTML Template with inline CSS
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Empathy Engine</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #121212;
            color: #e0e0e0;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .container {
            background-color: #1e1e1e;
            padding: 2rem;
            border-radius: 12px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
            width: 100%;
            max-width: 600px;
        }
        h1 {
            text-align: center;
            margin-top: 0;
            color: #ffffff;
            font-weight: 600;
        }
        textarea {
            width: 100%;
            height: 150px;
            background-color: #2a2a2a;
            color: #ffffff;
            border: 1px solid #3a3a3a;
            border-radius: 8px;
            padding: 1rem;
            font-size: 1rem;
            resize: vertical;
            margin-bottom: 1rem;
            box-sizing: border-box;
        }
        textarea:focus {
            outline: none;
            border-color: #5c6bc0;
        }
        .controls {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1rem;
        }
        select, button {
            padding: 0.75rem 1rem;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            cursor: pointer;
        }
        select {
            background-color: #2a2a2a;
            color: #ffffff;
            border: 1px solid #3a3a3a;
        }
        button {
            background-color: #5c6bc0;
            color: white;
            font-weight: bold;
            transition: background-color 0.2s;
        }
        button:hover {
            background-color: #3f51b5;
        }
        button:disabled {
            background-color: #555555;
            cursor: not-allowed;
        }
        #results {
            display: none;
            margin-top: 1.5rem;
            padding: 1.5rem;
            background-color: #252525;
            border-radius: 8px;
            border-left: 4px solid #5c6bc0;
        }
        .result-item {
            margin-bottom: 0.5rem;
            font-size: 1.1rem;
        }
        .value {
            font-weight: bold;
            color: #8c9eff;
        }
        audio {
            width: 100%;
            margin-top: 1rem;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎙 The Empathy Engine</h1>
        <textarea id="textInput" placeholder="Enter some text here to hear it spoken with emotion..."></textarea>
        <div class="controls">
            <select id="modeSelect">
                <option value="basic">Basic Mode (Faster)</option>
                <option value="advanced" selected>Advanced Mode (Better)</option>
            </select>
            <button id="analyzeBtn" onclick="analyzeAndSpeak()">Speak & Analyze</button>
        </div>
        
        <div id="results">
            <div class="result-item">Detected Emotion: <span id="resEmotion" class="value"></span></div>
            <div class="result-item">Confidence: <span id="resIntensity" class="value"></span></div>
            <div class="result-item">Voice Rate: <span id="resRate" class="value"></span> wpm</div>
            <div class="result-item">Voice Volume: <span id="resVolume" class="value"></span></div>
            <audio id="audioPlayer" controls></audio>
        </div>
    </div>

    <script>
        async function analyzeAndSpeak() {
            const text = document.getElementById('textInput').value.trim();
            const mode = document.getElementById('modeSelect').value;
            const btn = document.getElementById('analyzeBtn');
            const results = document.getElementById('results');
            const audioPlayer = document.getElementById('audioPlayer');
            
            if (!text) return;
            
            btn.disabled = true;
            btn.innerText = "Processing...";
            results.style.display = "none";
            
            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text, mode })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    document.getElementById('resEmotion').innerText = data.emotion;
                    document.getElementById('resIntensity').innerText = (data.intensity * 100).toFixed(1) + "%";
                    document.getElementById('resRate').innerText = data.rate;
                    document.getElementById('resVolume').innerText = data.volume.toFixed(2);
                    
                    // Force audio reload to bypass caching issues
                    audioPlayer.src = data.audio_url + "?t=" + new Date().getTime();
                    results.style.display = "block";
                    audioPlayer.play();
                } else {
                    alert("Error: " + data.error);
                }
            } catch (err) {
                alert("Failed to connect or process request.");
                console.error(err);
            } finally {
                btn.disabled = false;
                btn.innerText = "Speak & Analyze";
            }
        }
    </script>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    """Renders the main interaction page layout."""
    return render_template_string(HTML_TEMPLATE)

@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Accepts text and mode JSON via POST.
    Computes emotion, generates an audio file output, and returns emotion parameters.
    """
    if not detector or not tts:
        return jsonify({"error": "Machine Learning / TTS Components failed to initialize"}), 500
        
    data = request.json
    text = data.get("text", "")
    mode = data.get("mode", "advanced")
    
    if not text:
        return jsonify({"error": "Text is required"}), 400
        
    try:
        # Step 1: Detect Emotion & Intensity
        result = detector.detect(text, mode=mode)
        emotion = result["emotion"]
        intensity = result["intensity"]
        
        # Step 2: Extract scaled parameters
        params = get_scaled_voice_params(emotion, intensity)
        
        # Step 3: Speak to audio file
        filename = "output.wav"
        filepath = os.path.join("static", filename)
        tts.save_to_file(text, result, filepath)
        
        # Step 4: Respond to generic browser caller
        return jsonify({
            "emotion": emotion,
            "intensity": intensity,
            "rate": params["rate"],
            "volume": params["volume"],
            "audio_url": f"/static/{filename}"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000, threaded=False) # Fix for pyttsx3 threading issues
