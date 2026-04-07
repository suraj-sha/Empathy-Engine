# The Empathy Engine 🎙

## About
The Empathy Engine is a smart service that detects the emotion present in text and speaks it out loud with context-aware voice adjustments. A text expressing "happy" emotions sounds energetic and fast, while "frustrated" text sounds slow and deliberate.

## Tech Stack
| Component | Technology | Why I chose it |
| :--- | :--- | :--- |
| **Logic Engine** | Python 3 | Excellent AI/ML library support, rapid prototyping. |
| **Emotion NLP** | NLTK (VADER) & Hugging Face Transformers | VADER for fast basic detection, distilroberta for granular robust detection. |
| **Text-to-Speech** | `pyttsx3` | Works completely offline, natively supports rate/volume adjustments. |
| **Web UI Backend** | Flask | Lightweight, fast setup for small interactive tools. |

## Setup
1. Clone the repository
2. Create virtual environment:
   - Mac/Linux: `python -m venv venv`
   - Windows: `python -m venv venv`
3. Activate it:
   - Mac/Linux: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
4. Install dependencies:
   `pip install -r requirements.txt`
5. *Note: Data downloads for NLTK and HF Models are handled automatically by the code initialization processes.*
6. Run the CLI Application:
   `python main.py --interactive`
   *Or run the Web Interface:*
   `python app.py`

## How It Works
1. **Input Capture**: Text enters via Flask endpoint or CLI arguments.
2. **Emotion Detection (`emotion_detector.py`)**: The text is fed into a Transformer model to gauge emotion & intensity.
3. **Voice Configuration (`config.py`)**: Intensity maps directly to a mathematical scale shifting playback speed & volume.
4. **TTS Engine (`tts_engine.py`)**: Renders speech using offline system voice with the computed parameters.

## Emotion-to-Voice Mapping
| Emotion | Rate (wpm) | Volume | Description |
| :--- | :--- | :--- | :--- |
| **happy** | 195 | 0.95 | Upbeat, energetic, fast-paced |
| **frustrated**| 130 | 0.80 | Slow, heavy, deliberate |
| **concerned** | 145 | 0.75 | Careful, measured, soft |
| **neutral**   | 160 | 0.85 | Calm, steady, balanced |

## Design Decisions
- **Offline Capable Defaults**: Both VADER and pyttsx3 run offline allowing full fallback if HuggingFace downloads fail.
- **Intensity formula matching**: Rate/Volume shifts aren't hardcoded values per emotion; they are mathematically scaled based on algorithmic confidence to prevent jumping erratically on weak emotion predictions.
- **Microservice UI**: The Flask app uses a self-contained HTML payload to stay minimal while remaining extremely readable without template loading directories overhead.
