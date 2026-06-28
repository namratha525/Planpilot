# 🚀 Last-Minute Life Saver

An AI-powered productivity agent that proactively plans, schedules, prioritizes, and nudges you to complete tasks before deadlines.

## Problem Statement

Students, professionals, and entrepreneurs frequently miss deadlines. Existing tools rely on passive reminders. This app uses **autonomous AI agents** to actively help users plan and complete tasks.

## Solution Overview

A multi-agent AI system powered by Google Gemini that:
- **Plans** — Breaks goals into actionable subtasks with time estimates
- **Schedules** — Finds free slots in your Google Calendar and books them
- **Prioritizes** — Ranks tasks by urgency × importance × effort
- **Nudges** — Sends smart, context-aware reminders
- **Replans** — Automatically adjusts when tasks are missed

## Key Features

- 🤖 Chat-based AI assistant with natural language understanding
- 📋 Intelligent task decomposition and planning
- 📅 Google Calendar integration (read/write)
- ⚡ Real-time task prioritization ("What should I do now?")
- 🔄 Autonomous replanning when deadlines shift
- 📊 Visual dashboard with task tracking
- 🔐 Google Sign-In authentication

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React + Vite + Tailwind CSS |
| Backend | Python FastAPI |
| AI | Google Gemini 2.0 Flash |
| Database | Firebase Firestore |
| Auth | Firebase Auth (Google OAuth) |
| Calendar | Google Calendar API |
| Deployment | Google Cloud Run + Firebase Hosting |

## Google Technologies Used

1. **Gemini 2.0 Flash API** — Core AI reasoning and function calling
2. **Google Calendar API** — Schedule management
3. **Firebase Authentication** — Google Sign-In
4. **Cloud Firestore** — Task and user data storage
5. **Firebase Hosting** — Frontend deployment
6. **Google Cloud Run** — Backend deployment

## Architecture

```
User ←→ React Frontend ←→ FastAPI Backend ←→ Gemini AI
                                    ├── Orchestrator Agent
                                    ├── Planner Agent
                                    ├── Scheduler Agent
                                    ├── Prioritizer Agent
                                    └── Nudger Agent
```

## Setup

### Prerequisites
- Node.js 18+
- Python 3.11+
- Google Cloud account
- Firebase project

### Backend
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env  # Fill in your keys
uvicorn app.main:app --reload --port 8080
```

### Frontend
```bash
cd frontend
npm install
cp .env.example .env  # Fill in Firebase config
npm run dev
```

### Deploy
```bash
# Backend → Cloud Run
cd backend
gcloud run deploy lifesaver-api --source .

# Frontend → Firebase Hosting
cd frontend
npm run build
firebase deploy --only hosting
```

## Environment Variables

### Backend (.env)
- `GEMINI_API_KEY` — From Google AI Studio
- `GOOGLE_CLOUD_PROJECT` — Your GCP project ID

### Frontend (.env)
- `VITE_FIREBASE_*` — Firebase config values
- `VITE_API_URL` — Cloud Run backend URL

## License

MIT
