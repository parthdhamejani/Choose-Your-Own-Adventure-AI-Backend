
# Choose Your Own Adventure AI

An interactive, AI-driven storytelling web application where users provide a theme, and the AI dynamically generates branching story paths, options, and outcomes. Built with a FastAPI backend and a React + Vite frontend.

---

## Tech Stack

- **Frontend**: React, Vite, JavaScript, CSS
- **Backend**: FastAPI, Uvicorn, Python 3.13
- **Database & ORM**: SQLite, SQLAlchemy
- **Package Managers**: uv / pip (Backend), npm (Frontend)

---

## Features

- **Dynamic Story Generation**: Generates narrative nodes and branching user choices on the fly using LLMs.
- **Theme Customization**: Enter custom prompts or themes to spin up unique adventures.
- **Async Job & State Handling**: Tracks story progression and loading states seamlessly.
- **Persistent Storage**: Saves adventures and node trees into SQLite via SQLAlchemy.

---

## Project Structure

```text
choose-your-own-adventure-ai/
├── backend/
│   ├── core/               # Story generation logic, prompts, configuration
│   ├── db/                 # Database initialization and sessions
│   ├── models/             # SQLAlchemy ORM models (Story, Job, etc.)
│   ├── routers/            # FastAPI API route handlers
│   ├── schemas/            # Pydantic schemas for data validation
│   ├── main.py             # FastAPI entry point
│   ├── requirements.txt    # Python dependencies
│   └── databse.db          # SQLite database
├── frontend/
│   ├── src/
│   │   ├── components/     # React components (StoryGame, StoryGenerator, etc.)
│   │   ├── App.jsx         # Main React application component
│   │   └── util.js         # API base URL and shared utilities
│   ├── package.json        # Frontend dependencies and scripts
│   └── vite.config.js      # Vite build configuration
└── README.md
```

---

## Getting Started Locally

### Prerequisites
- Python 3.10+
- Node.js 18+ and npm

---

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   # On macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate

   # On Windows
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in `backend/` and configure your API keys:
   ```env
   OPENAI_API_KEY=your_api_key_here
   ```

5. Start the FastAPI development server:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```
   The API documentation will be available at `http://localhost:8000/docs`.

---

### Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env` file in `frontend/`:
   ```env
   VITE_API_BASE_URL=http://localhost:8000
   ```

4. Start the Vite development server:
   ```bash
   npm run dev
   ```

---

## Deployment

### Backend (Render / Railway)
- **Root Directory**: `backend`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- **Environment Variables**: Add all necessary API keys.

### Frontend (Vercel / Netlify)
- **Root Directory**: `frontend`
- **Build Command**: `npm run build`
- **Output Directory**: `dist`
- **Environment Variables**:
  - `VITE_API_BASE_URL`: Your deployed backend URL (e.g., `https://your-api.onrender.com`)
