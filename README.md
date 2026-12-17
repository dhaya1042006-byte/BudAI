# 🤖 BudAI

**BudAI** is a Windows-first personal AI desktop assistant combining a modern **React + TypeScript** web interface, a **Node.js + Express** backend powered by **Google Gemini**, persistent **JSON memory**, **PowerShell-based Windows system controls**, and a hands-free **Python voice assistant** with wake-word detection, local speech-to-text, desktop automation, and text-to-speech.

---

## ✨ Features

### 🎙️ Hands-Free Voice Assistant (`voice/`)
- **Dual Wake-Word Detection:** Activates on **"Hey Bud"**, **"Bud"**, **"BudAI"**, **"Hey BudAI"**, **"Hi Bud"**, **"Hey Buddy"**, or **"Hey Jarvis"** using a hybrid of `openwakeword` (`hey_jarvis`, `alexa`) and energy-triggered `faster-whisper` transcription.
- **Local Speech-to-Text (STT):** Uses `faster-whisper` (`base`, `int8` on CPU) with RMS silence filtering and common Whisper hallucination filtering.
- **Multi-Turn Conversation Mode:** Stays active for follow-up commands and automatically goes back to sleep after 2 silent/unclear turns—or immediately on saying `"bye"`, `"goodbye"`, `"sleep"`, `"stop listening"`, or `"cancel"`.
- **Natural Text-to-Speech (TTS):** Cleans Markdown, links, and formatting symbols before speaking responses aloud via Windows SAPI5 (`pyttsx3`).

### 🖥️ Desktop & Web Automation (`voice/commands/`)
- **App Launcher:** Open **Google Chrome**, **VS Code**, **Notepad**, and **Calculator** by voice.
- **Folder Navigation:** Open **Downloads**, **Documents**, **Desktop**, **Pictures**, **Music**, and **Videos** in File Explorer.
- **Browser & Quick Search:** Open **Google**, **YouTube**, **GitHub**, **ChatGPT**, or **Gmail**, or run direct searches (`"search google for ..."`, `"search youtube for ..."`, `"search chatgpt for ..."`).
- **Local File Search:** Search across your user home directory (`"open <filename>"`) and pick from multiple matches (`"open first"`, `"open second"`, `"open third"`).
- **System Power Actions:** Lock your PC, put it to sleep, restart, or shut down.

### 💬 Web Dashboard & Conversational AI (`src/` & `backend/`)
- **Modern Chat UI:** Built with React 19, TypeScript, and Vite, featuring the **BUD** orb dashboard (`AICore`), Markdown rendering (`react-markdown`), and syntax-highlighted code blocks (`react-syntax-highlighter`) with a one-click copy button.
- **Buddy-Style Persona:** Configured via `backend/prompts/systemPrompt.ts` to respond naturally like a supportive coding partner and friend.
- **Model Fallback Chain:** Automatically tries `gemini-2.5-flash` → `gemini-2.0-flash` → `gemini-1.5-flash` via `@google/genai`, with helpful handling for API quota/rate limits.
- **System Controls via Chat/API:** Control Windows **speaker volume** and **screen brightness** directly from chat or voice (e.g., `"set volume to 40"`, `"volume up"`, `"dim screen"`, `"set brightness to 70"`).

### 🧠 Persistent Memory System (`backend/memory/`)
- **Automatic Memory Extraction:** Analyzes incoming messages with Gemini (`gemini-3.6-flash` in `MemoryExtractor`) to extract long-term details (name, skills, projects, goals, preferences) while ignoring sensitive data like passwords and API keys.
- **Explicit Memory Commands:** Tell Bud `"remember my name is ..."` or `"remember i like ..."`, and ask `"what do you remember"` anytime.
- **Local JSON Storage:** Stores state across `conversation.json`, `profile.json`, `preferences.json`, and `projects.json`.

---

## 🏗️ Architecture

```text
┌───────────────────────────┐      ┌──────────────────────────────────┐
│   Web Dashboard (Vite)    │      │     Voice Assistant (Python)     │
│   http://localhost:5173   │      │  Wake Word: openwakeword + Whisper│
│   React 19 + TypeScript   │      │  Local Router (Apps/Files/System) │
└─────────────┬─────────────┘      └────────────────┬─────────────────┘
              │ POST /api/chat                      │ Fallback: POST /api/chat
              └──────────────────┬──────────────────┘
                                 ▼
              ┌─────────────────────────────────────┐
              │    Express Backend (Port 3001)      │
              │         backend/server.ts           │
              └───┬──────────────┬──────────────┬───┘
                  │              │              │
                  ▼              ▼              ▼
        ┌──────────────┐ ┌──────────────┐ ┌───────────────────────────┐
        │ Google Gemini│ │ JSON Memory  │ │ Windows System Control    │
        │ @google/genai│ │ profile/conv │ │ systemControl.ps1 (COM/WMI)│
        └──────────────┘ └──────────────┘ └───────────────────────────┘
```

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 19, TypeScript, Vite 8, `react-markdown`, `react-syntax-highlighter` |
| **Backend** | Node.js, Express 5, `tsx`, CORS, `dotenv`, `@google/genai` |
| **Voice / AI** | Python, `openwakeword`, `faster-whisper`, `sounddevice`, `numpy`, `pyttsx3`, `requests` |
| **OS Automation** | Windows PowerShell (`IAudioEndpointVolume` COM for volume, `WmiMonitorBrightnessMethods` for brightness), `ctypes`, `subprocess` |
| **Tooling** | ESLint 10, `typescript-eslint` |

---

## 📁 Project Structure

```text
BudAI/
├── BudAI-Launcher.bat               # One-click Windows launcher (Backend + UI + Voice)
├── package.json                     # Root scripts & Node dependencies
├── index.html                       # Web app entry HTML
├── vite.config.ts                   # Vite configuration
├── eslint.config.js                 # ESLint configuration
├── tsconfig.json                    # TypeScript project references
├── src/                             # React + TypeScript frontend
│   ├── App.tsx                      # Main layout & /api/chat integration
│   ├── components/
│   │   ├── background/Background.tsx
│   │   ├── chat/
│   │   │   ├── ChatWindow.tsx       # Markdown + Prism code highlighting
│   │   │   └── InputBar.tsx         # Message input bar
│   │   ├── dashboard/AICore.tsx     # BUD orb visual core
│   │   └── layout/Header.tsx        # Top header with logo
│   └── ...
├── backend/                         # Express + Gemini backend
│   ├── server.ts                    # API routes, system commands, Gemini fallback
│   ├── .env                         # GEMINI_API_KEY (not committed)
│   ├── memory/
│   │   ├── memory.ts                # JSON file read/write wrapper
│   │   ├── conversation.json        # Runtime chat history (gitignored)
│   │   ├── profile.json             # Long-term user profile
│   │   ├── preferences.json         # User preferences
│   │   └── projects.json            # User projects
│   ├── prompts/
│   │   └── systemPrompt.ts          # BudAI personality & behavior rules
│   └── services/
│       ├── memoryExtractor.ts       # Auto-extraction of long-term memories
│       ├── memoryService.ts         # Explicit "remember ..." / recall handlers
│       └── systemControlService.ts  # Node-to-PowerShell bridge for volume/brightness
└── voice/                           # Python voice assistant
    ├── bud.py                       # Wake-word loop, STT, conversation manager
    ├── backend.py                   # HTTP client for http://localhost:3001/api/chat
    ├── tts/
    │   └── speaker.py               # pyttsx3 speech output & text sanitization
    ├── commands/
    │   ├── router.py                # Command intent matching & routing
    │   ├── apps.py                  # Launch Chrome, VS Code, Notepad, Calculator
    │   ├── browser.py               # Open sites & run Google/YouTube/ChatGPT searches
    │   ├── files.py                 # Open standard Windows user folders
    │   ├── search.py                # Walk user home directory to locate & open files
    │   ├── system.py                # Lock, sleep, restart, shutdown, volume, brightness
    │   └── systemControl.ps1        # PowerShell helper for Windows audio & display
    └── venv/                        # Python virtual environment (gitignored)
```

---

## 🚀 Getting Started

### Prerequisites
- **Windows 10 / 11** (required for PowerShell COM/WMI controls, `ctypes.windll`, `os.startfile`, and `BudAI-Launcher.bat`)
- **Node.js** (v18+ recommended) and **npm**
- **Python** (3.10+ recommended) with a working microphone and speakers
- A **Google Gemini API Key**

---

### 1. Clone the Repository
```bash
git clone https://github.com/dhaya1042006-byte/BudAI.git
cd BudAI
```

### 2. Install Node.js Dependencies
```bash
npm install
```

### 3. Configure Environment Variables
Create `backend/.env` and add your Gemini API key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 4. Set Up the Python Voice Environment
Create a virtual environment inside `voice/venv` (matching the `dev:voice` script path `voice\venv\Scripts\python.exe`):
```powershell
python -m venv voice\venv
voice\venv\Scripts\activate
pip install openwakeword faster-whisper sounddevice numpy pyttsx3 requests
```
> **Note:** On the first run, `voice/bud.py` automatically downloads the `openwakeword` models and the `faster-whisper` `base` model.

---

## ▶️ Running BudAI

### Option A: One-Click Desktop Launcher (Recommended on Windows)
Double-click **`BudAI-Launcher.bat`** (or run it from Command Prompt). It starts all three services automatically:
1. **BudAI Backend** on `http://localhost:3001`
2. **BudAI Web UI** on `http://localhost:5173`
3. **BudAI Voice Assistant** listening for `"Hey Bud"`

### Option B: Run Manually in Separate Terminals
```bash
# Terminal 1 — Start the Express backend (port 3001)
npm run dev:backend

# Terminal 2 — Start the React web dashboard (port 5173)
npm run dev

# Terminal 3 — Start the Python voice assistant
npm run dev:voice
```

### Build & Lint Scripts
```bash
npm run lint     # Run ESLint across TypeScript/TSX files
npm run build    # Type-check with tsc -b and bundle frontend with Vite
npm run preview  # Preview the production Vite build
```

---

## 🗣️ Supported Commands

### Wake Words
Say any of the following to enter conversation mode:
- `"Hey Bud"` / `"Bud"` / `"Hi Bud"` / `"Hey Buddy"`
- `"BudAI"` / `"Hey BudAI"`
- `"Hey Jarvis"`

### Voice Command Examples (`voice/commands/router.py`)
| Category | Example Phrases |
| :--- | :--- |
| **Applications** | `"open chrome"`, `"open vs code"`, `"open notepad"`, `"open calculator"` |
| **Folders** | `"open downloads"`, `"open documents"`, `"open desktop"`, `"open pictures"`, `"open music"`, `"open videos"` |
| **Websites** | `"open google"`, `"open youtube"`, `"open github"`, `"open chatgpt"`, `"open gmail"` |
| **Web Search** | `"search google for <query>"`, `"search youtube for <query>"`, `"search chatgpt for <query>"` |
| **File Search** | `"open <filename>"` → if multiple matches appear, say `"open first"`, `"open second"`, or `"open third"` |
| **Power / Session** | `"lock"`, `"sleep"`, `"restart"`, `"shutdown"` |
| **End Voice Session** | `"bye"`, `"goodbye"`, `"sleep"`, `"stop listening"`, `"cancel"` |

### Chat & Backend Commands (`backend/server.ts`)
| Category | Example Prompts |
| :--- | :--- |
| **Volume Control** | `"set volume to 60"`, `"volume up"`, `"turn up volume"`, `"volume down"`, `"lower volume"` |
| **Brightness Control** | `"set brightness to 80"`, `"brightness up"`, `"brighter"`, `"brightness down"`, `"dim screen"` |
| **Memory** | `"remember my name is Alex"`, `"remember i like Python"`, `"what do you remember"` |
| **General AI Chat** | Any coding, debugging, brainstorming, or conversational prompt falls back to Gemini with conversation history |

---

## ⚙️ Voice Tuning Constants (`voice/bud.py`)

If you want to tune sensitivity for your microphone or room noise, adjust these constants in `voice/bud.py`:
- `SAMPLE_RATE = 16000` — Audio capture sample rate (Hz)
- `COMMAND_DURATION = 5` — Seconds recorded per voice command turn
- `WAKE_THRESHOLD = 0.35` — `openwakeword` score threshold
- `MIN_TRIGGER_COUNT = 2` — Consecutive frames above `WAKE_THRESHOLD`
- `SILENCE_RMS_THRESHOLD = 250` — Minimum RMS energy to treat a command recording as non-silent
- `SPEECH_RMS_THRESHOLD = 300` — RMS threshold for buffering speech chunks during wake-word listening
- `MAX_INACTIVE_TURNS = 2` — Silent/unclear turns before returning to wake-word standby

---

## 🔧 Troubleshooting

- **Backend returns `"Sorry, I couldn't connect to my AI core."` or `"Backend error"`**
  - Ensure `npm run dev:backend` is running on port `3001` (`http://localhost:3001`).
- **Gemini rate limit or API error**
  - Verify `GEMINI_API_KEY` is set in `backend/.env` and check your Gemini API quota.
- **`Hey Bud` wake word not triggering**
  - Check your default Windows recording device and speak clearly for at least ~0.5 seconds. If your mic is quiet or room noise is high, adjust `SPEECH_RMS_THRESHOLD` in `voice/bud.py`.
- **Voice assistant only prints text without speaking**
  - Make sure Windows TTS voices are available and `pyttsx3` is installed in `voice\venv`. `voice/tts/speaker.py` initializes `pyttsx3` per utterance to avoid Windows SAPI5 event-loop lockups.
- **Brightness control doesn't change on an external desktop monitor**
  - `WmiMonitorBrightnessMethods` in `systemControl.ps1` natively supports laptop/internal displays; external monitors without DDC/WMI support may not respond to WMI brightness calls.
