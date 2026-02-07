# Handwriting Recognition App

This Streamlit app uses a local Ollama model (like `qwen3-vl:2b`) to transcribe handwritten text from images.

## Setup

### 1. Install Python

It seems Python is not installed or not in your PATH. Please install it:
- Download from [python.org](https://www.python.org/downloads/).
- **Important**: During installation, check the box **"Add Python to PATH"**.

### 2. Install Dependencies

Open your terminal (PowerShell or Command Prompt) and run:
```bash
pip install -r requirements.txt
```

### 3. Install & Run Ollama

- Download and install [Ollama](https://ollama.com/).
- Run the server: `ollama serve` (usually runs in background).
- Pull the model (if you haven't):
  ```bash
  ollama pull qwen3-vl:2b
  ```

## Running the App

Run the following command in your terminal:

```bash
streamlit run app.py
```

## Configuration

- **Model Name**: You can change the model name in the sidebar (default: `qwen3-vl:2b`).
- **Server URL**: Default is `http://localhost:11434`.
