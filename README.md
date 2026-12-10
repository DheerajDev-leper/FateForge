# 🔮 FateForge – AI-Powered Interactive Story Generator

**Forge your own destiny, one choice at a time.**

FateForge is an AI-powered interactive storytelling application that generates unique, branching stories based on user-provided themes. Explore different narratives, make decisions, and experience multiple possible endings where every choice shapes your journey.

Powered by **Groq's Llama 3.3 70B**, FateForge transforms simple story ideas into structured, interactive adventures.

---

## ✨ Features

- **AI Story Generation:** Generate original stories using AI based on custom themes.
- **Interactive Storytelling:** Navigate through stories by selecting different choices.
- **Branching Narratives:** Each decision leads to different story paths and outcomes.
- **Multiple Endings:** Discover winning and alternative endings based on your choices.
- **Dynamic Story Structure:** Stories are generated with interconnected nodes and decision paths.
- **Asynchronous Generation:** Story generation runs in the background while job status is tracked.
- **Session Management:** Associate generated stories with individual user sessions.
- **Persistent Storage:** Store stories, story nodes, and generation jobs in a database.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Frontend | React 19, React Router |
| Frontend Tooling | Vite |
| Backend | Python, FastAPI |
| AI / LLM | Groq API, Llama 3.3 70B |
| AI Integration | LangChain, LangChain-Groq |
| Database | SQLite / SQLAlchemy |
| Data Validation | Pydantic |
| API Communication | REST API |
| Configuration | Python dotenv |

## 🏗️ Project Architecture

```text
FateForge/
│
├── backend/
│   ├── core/
│   │   ├── config.py
│   │   ├── models.py
│   │   ├── prompts.py
│   │   └── story_generator.py
│   │
│   ├── db/
│   │   └── database.py
│   │
│   ├── model/
│   │   ├── story.py
│   │   └── job.py
│   │
│   ├── routers/
│   │   ├── story.py
│   │   └── job.py
│   │
│   ├── schemas/
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   └── App.css
│   │
│   ├── package.json
│   └── vite.config.js
│
├── .env.example
└── README.md
```

## ⚙️ Getting Started

Follow these steps to run FateForge locally.

### 1. Clone the Repository

```bash
git clone https://github.com/DheerajDev-leper/FateForge.git

cd FateForge
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```


### 3. Environment Configuration

Create a `.env` file using the provided `.env.example` configuration.

Get your Groq API key from:

https://console.groq.com/keys

**Important:** Never commit your actual API key or `.env` file to GitHub.

### 4. Start the Backend

From the backend directory:

```bash
python main.py
```

The FastAPI server will start at:

http://localhost:8000

API documentation:

http://localhost:8000/docs

### 5. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local URL provided by Vite, usually:

http://localhost:5173

---

## 🔄 How It Works

1. **Enter a Theme:** Provide a theme or concept for your story.
2. **AI Generation:** FateForge sends the theme to the Groq-powered LLM.
3. **Story Creation:** The AI generates a structured narrative with branching choices and possible endings.
4. **Database Storage:** The generated story and its interconnected nodes are stored in the database.
5. **Explore Your Story:** Read the generated narrative and select available choices.
6. **Shape Your Destiny:** Continue exploring different branches until you reach an ending.

## 🔌 API Endpoints

The backend exposes REST API endpoints for story generation and job tracking.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/stories/create` | Start generating a new story |
| GET | `/api/stories/{story_id}/complete` | Retrieve the complete story |
| GET | `/api/jobs/{job_id}` | Retrieve story generation job status |

### Story Generation Example

**Request:**

```http
POST /api/stories/create
Content-Type: application/json
```

```json
{
  "theme": "A mysterious fantasy kingdom"
}
```

The API returns a generation job that can be tracked using its job ID.

**Job Status:**

```http
GET /api/jobs/{job_id}
```

Possible statuses include:

- `pending`
- `processing`
- `completed`
- `failed`

## 🧠 AI Implementation

FateForge uses LangChain to integrate Groq's Llama 3.3 70B model.

The story generation pipeline:

- Accepts a user-defined story theme.
- Constructs a prompt with structured output instructions.
- Uses Pydantic output parsing to validate the generated story.
- Converts the narrative into interconnected story nodes.
- Stores the story tree in the database.
- Provides the generated story for interactive exploration.


## 👨‍💻 Author

**Dheeraj Malviya**

- GitHub: [@DheerajDev-leper](https://github.com/DheerajDev-leper)

---


**FateForge – Your story. Your choices. Your destiny.** 🔮