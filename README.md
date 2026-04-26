# Voice-Based AI Agent

A personal AI assistant that uses voice commands to manage your To-Do list and remember important information about you. Powered by the **Groq API** (Llama 3) and featuring full voice integration.

## 🚀 Features

- **🎙️ Voice-Native**: Communicate using natural speech.
- **📝 To-Do Management**: Add, list, update, and delete tasks via voice commands.
- **🧠 Memory System**: The agent can remember details you tell it and recall them later.
- **⚡ High Performance**: Ultra-fast responses powered by Groq's Llama-3.3-70b-versatile model.

## 🛠️ Tech Stack

- **LLM**: Groq (Llama 3.3 70B)
- **Speech-to-Text**: Python `SpeechRecognition` library
- **Text-to-Speech**: `gTTS` (Google Text-to-Speech)
- **Audio Playback**: `pygame`, `pyaudio`
- **Logic**: Python 3.12+

## ⚙️ Setup

### 1. Prerequisites
Ensure you have Python installed and a [Groq API Key](https://console.groq.com/keys).

### 2. Installation
Clone the repository and install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the root directory and add your API key:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Running the Agent
Run the main script to start your assistant:
```bash
python main.py
```

## 📂 Project Structure

- `main.py`: Entry point for the voice loop.
- `agent.py`: Core AI logic and tool-calling configuration.
- `voice_handler.py`: Manages speech recognition and synthesis.
- `todo_tools.py`: Logic for task management.
- `memory_system.py`: Logic for storing and recalling user information.

## 🔒 Security Note
The `.env` file and local data files are excluded from version control to protect your API keys and privacy.
