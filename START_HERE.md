# 🚀 DarwixTask - Getting Started Guide

Welcome to your AI-powered internship assessment codebase! This folder contains two complete projects:
1. **The Empathy Engine** (`empathy-engine/`) - Emotionally-aware Text-to-Speech service.
2. **The Pitch Visualizer** (`pitch-visualizer/`) - Storyboard generator using AI text-to-image tools.

Here is your step-by-step master guide on how to configure, start, and test both systems.

---

## 🎙 Project 1: The Empathy Engine

**What it does:** It takes input text, detects its core emotion (using AI NLP models), and synthesizes speech using context-aware voice adjustments. For example, happy text is read energetically and quickly, while frustrated text sounds slow and deliberate.

### Step 1: Initial Setup
1. Open your terminal/command prompt and navigate into the project directory:
   ```bash
   cd empathy-engine
   ```
2. Create and activate a Python virtual environment:
   - **Windows:** 
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - **Mac/Linux:** 
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: The app will automatically download necessary AI models like `vader_lexicon` or HuggingFace Transformer weights on the very first run. The first initialization might take a moment!)*

### Step 2: Running the System

You have two different ways to interact with the Empathy Engine:

**Option A: The Local CLI (Command Line Interface)**
To run the interactive Command Line application, execute:
```bash
python main.py --interactive
```
- The prompt will repeatedly ask you to enter text.
- Try entering a happy sentence, a frustrated sentence, or a concerned one.
- It will determine the emotion, dynamically scale the speaking parameters, print a dashboard summary to your terminal, and physically output the customized speech! You can optionally save the files if prompted.

**Option B: The Web Experience (Flask)**
To start the sleek web UI dashboard locally, execute:
```bash
python app.py
```
- Open your browser and go to: [http://127.0.0.1:5000](http://127.0.0.1:5000)
- Type your text into the interface, select your ML precision mode (Basic vs Advanced), and click **"Speak & Analyze"**.
- Your audio will securely generate and autoplay immediately on the page along with your confidence metrics.

---

## 🖼 Project 2: The Pitch Visualizer

**What it does:** It fragments long narrative pitches into semantic scenes, utilizes a Large Language Model to enrich those fragments into cinematic prompts, and generates consecutive image frames to create a dynamic Storyboard presentation.

### Step 1: API Key Configuration
Before starting this application, you must supply your keys to OpenAI and Hugging Face.
1. Open the `.env` file located inside `pitch-visualizer/.env`
2. Replace `your_openai_key_here` with a real OpenAI API Key.
3. Replace `your_huggingface_key_here` with a Hugging Face Inference Key (You can grab a free one from huggingface.co -> Settings -> Access Tokens).

### Step 2: Initial Setup
1. Open a new terminal and navigate to the directory:
   ```bash
   cd pitch-visualizer
   ```
2. Create and activate a Python virtual environment (if you haven't globally):
   - **Windows:** 
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - **Mac/Linux:** 
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Step 3: Running the System

Start the Flask-based storyboard orchestrator by running:
```bash
python app.py
```
- Open your browser and go to: [http://127.0.0.1:5001](http://127.0.0.1:5001) *(Note it hosts on port 5001 so you can safely run Project 1 simultaneously)*
- Enter a short narrative story. For example, a chronological customer case study.
- Select your preferred visual style (e.g., *Cinematic Film Still* or *Digital Art*).
- Choose the generation backend (DALL-E 3 for best results if your OpenAI key allows it, or Hugging Face for the free tier endpoint).
- Click **"Generate Storyboard"**.
- Wait for the pipeline to finish parsing and downloading the AI images. It will automatically redirect you to a rich HTML layout visualizing your entire scenario!

---
*Happy testing and good luck on your assessment submission!*
