# Desktop AI Voice Assistant

A Python-powered desktop voice assistant that combines speech recognition, local large language models, and a React-based interface to create an interactive desktop assistant.

The application uses **Ollama and Llama 3.2** for local AI-powered conversations and supports voice commands for interacting with desktop applications and system features.

## Features

- **Voice Interaction:** Speech recognition for capturing and processing spoken commands.
- **Wake Word Detection:** Uses OpenWakeWord to detect the "Hey Jarvis" activation phrase.
- **Local AI Integration:** Connects to Ollama to run Llama 3.2 locally for natural language understanding and conversational responses.
- **Structured AI Actions:** Processes structured model responses to determine whether to generate a conversational response or execute a supported desktop action.
- **Desktop Automation:** Supports launching applications, opening folders, and retrieving system battery information.
- **Real-Time Communication:** Uses FastAPI and WebSockets to communicate between the Python backend and React frontend.
- **Conversation History:** Uses SQLite to persist conversations and messages between sessions.
- **Interactive Interface:** React frontend displays assistant activity and status updates, including idle, listening, processing, and speaking states.

## Tech Stack

| Category | Technologies |
|---|---|
| Frontend | React, TypeScript, CSS |
| Backend | Python, FastAPI |
| AI / LLM | Ollama, Llama 3.2 |
| Speech Recognition | SpeechRecognition, PyAudio |
| Wake Word Detection | OpenWakeWord |
| Database | SQLite |
| Communication | WebSockets |
| Development Tools | Git, VS Code |

## Architecture

The application is organized into a Python backend responsible for speech processing, AI interactions, and desktop actions, alongside a React frontend responsible for displaying the assistant interface.

The general workflow is:

1. **Wake Word Detection:** OpenWakeWord monitors for the activation phrase.
2. **Speech Recognition:** Once activated, the speech recognition service captures and transcribes the user's spoken command.
3. **AI Processing:** The backend sends the recognized input to the locally hosted Llama 3.2 model through Ollama.
4. **Action Dispatching:** Structured AI responses are interpreted by the action dispatcher to determine whether a desktop action should be executed.
5. **Response Delivery:** The assistant generates a response and communicates status updates to the frontend through WebSockets.
6. **Conversation Persistence:** Conversations and messages are stored in SQLite for future reference.

## Project Structure

```text
desktop-voice-assistant/
│
├── backend/
│   ├── ai/
│   ├── services/
│   ├── main-assistant.py
│   ├── action_dispatcher.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── README.md
```

*Note: The directory structure may evolve as development continues.*

## Getting Started

### Prerequisites

- Python 3.13
- Node.js and npm
- Ollama
- A microphone for voice interaction

### 1. Clone the Repository

```bash
git clone https://github.com/KSparks04/desktop-voice-assistant.git
cd desktop-voice-assistant
```

### 2. Set Up the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Ollama

Install Ollama and download the Llama 3.2 model:

```bash
ollama pull llama3.2:3b
```

Ensure Ollama is running locally before starting the application.

### 4. Set Up the Frontend

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
npm install
```

### 5. Run the Application

Start the Python backend:

```bash
uvicorn app:app --reload
```

Start the React development server:

```bash
npm run dev
```

The frontend can then be accessed through the local development URL provided by Vite.

<img width="849" height="431" alt="Screenshot 2026-12-16 200108" src="https://github.com/user-attachments/assets/8b7629bf-b788-4bc2-a754-758cc08ca068" />

<img width="483" height="316" alt="Screenshot 2026-12-16 200137" src="https://github.com/user-attachments/assets/f601f858-6101-41e4-94ad-3f1d4a34600c" />

## Future Improvements

- Improve wake-word detection reliability and reduce false activations.
- Expand supported desktop actions and system integrations.
- Improve conversational context management and follow-up interactions.
- Further refine the desktop interface and user experience.

## Project Status

This project is actively under development. Core functionality for voice interaction, local LLM integration, desktop actions, and frontend communication has been implemented.
