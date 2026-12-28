# YT Research Hub

A full-stack SaaS platform for YouTube creators to research content topics, analyze competitor videos, and rank results using a hybrid NLP semantic-similarity and engagement scoring pipeline.

---

## Key Features

- **Topic Research & Query Expansion**: Automatically generates keyword permutations, YouTube intent patterns (`how to`, `best`, `tutorial`, `comparison`), and modifiers (`latest`, `analysis`, `shorts`) to discover high-signal videos.
- **YouTube Data API v3 Integration**: Fetches video metadata, thumbnails, durations, and engagement metrics (views, likes, comments), with an automatic fallback generator when no API key is configured or quota is reached.
- **Hybrid AI/NLP Relevance Scoring**: Ranks videos by combining:
  - **Semantic Similarity** (`sentence-transformers` `all-MiniLM-L6-v2` embeddings + cosine similarity)
  - **TF-IDF Similarity** (`scikit-learn` with domain abbreviation expansion)
  - **Keyword Overlap & Engagement Metrics** (views, likes, comments)
- **Research Analytics**: Calculates average views, engagement rate, average relevance score, highest-rated video, and most-viewed video per session.
- **Creator Dashboard & Search History**: Displays total searches, weekly activity with week-over-week comparison, 7-day search trend chart, top keywords, and paginated search history with delete support.
- **JWT Authentication**: User registration, login, protected routes, and automatic access-token refresh via Axios interceptors.

---

## Tech Stack

### Currently Implemented
- **Backend**: Python 3.13, Django 6.1, Django REST Framework, Simple JWT, Gunicorn
- **Database**: PostgreSQL 17
- **AI / NLP & APIs**: `sentence-transformers` (`all-MiniLM-L6-v2`), PyTorch, `scikit-learn` (TF-IDF & Cosine Similarity), YouTube Data API v3 (`google-api-python-client`)
- **Frontend**: React 19, TypeScript, Vite, React Router DOM, Axios
- **Containerization**: Docker, Docker Compose

### Planned Enhancements
- **AI Content Assistant**: LLM-powered video title, hook, and script outline generation
- **Trend Intelligence**: Google Trends integration and keyword competition scoring
- **Performance & Scale**: Redis caching, Celery background tasks, and GitHub Actions CI/CD

---

## Project Structure

```text
YT-Research-Hub/
├── backend/
│   ├── accounts/             # User registration, JWT auth, profile endpoints & tests
│   ├── config/               # Django settings, root URLs, WSGI/ASGI
│   ├── research/             # Research pipeline, NLP scoring, analytics, models & APIs
│   │   ├── services/         # YouTube Data API v3 client & research orchestration
│   │   ├── query_engine.py   # Multi-stage query expansion
│   │   ├── relevance.py      # Hybrid keyword + TF-IDF + semantic + engagement scoring
│   │   ├── semantic_similarity.py # SentenceTransformer embeddings
│   │   └── analytics.py      # Session-level video analytics
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── components/       # AppLayout, AuthLayout, Sidebar
│       ├── context/          # AuthContext (JWT state)
│       ├── pages/            # Dashboard, Research, History, Login, Register
│       └── services/         # Axios instance with token refresh + API clients
├── docs/
│   └── PROJECT_ANALYSIS.md   # Detailed architecture notes, gaps, and roadmap
└── docker-compose.yml        # PostgreSQL 17 + Django Gunicorn services
```

---

## Prerequisites

- **Python** 3.13+
- **Node.js** 20+
- **Docker Desktop** (for PostgreSQL or full backend containerization)
- *(Optional)* **YouTube Data API v3 Key** from Google Cloud Console (falls back to demo data if omitted)

---

## Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

POSTGRES_DB=yt_research
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your-secure-password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

# Optional: enables live YouTube Data API v3 results
YOUTUBE_API_KEY=your-youtube-data-api-key
```

Create a `frontend/.env` file:

```env
VITE_API_URL=http://127.0.0.1:8000/api
```

> **Note:** Never commit `.env` files or real API keys to version control.

---

## Running Locally

### 1. Start PostgreSQL
From the project root:

```powershell
docker compose up -d postgres
```

### 2. Start the Django Backend
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

*(Alternatively, run both PostgreSQL and the Django backend with `docker compose up --build`.)*

### 3. Start the React Frontend
In a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the Vite URL shown in the terminal (default: `http://localhost:5173`).

---

## API Endpoints

| Method | Endpoint | Purpose | Auth |
| --- | --- | --- | --- |
| `POST` | `/api/auth/register/` | Register a new user | Public |
| `POST` | `/api/auth/login/` | Obtain JWT access & refresh tokens | Public |
| `POST` | `/api/auth/token/refresh/` | Refresh an expired access token | Public |
| `GET` | `/api/auth/me/` | Get authenticated user details | JWT |
| `POST` | `/api/research/` | Run topic research, NLP scoring & analytics | JWT |
| `GET` | `/api/searches/` | Get paginated search keyword history | JWT |
| `POST` | `/api/searches/` | Save a search keyword | JWT |
| `DELETE` | `/api/searches/<id>/` | Delete a saved keyword | JWT |
| `GET` | `/api/dashboard/stats/` | Get dashboard KPIs, 7-day trend & top keywords | JWT |

---

## Running Tests

From the `backend/` directory:

```powershell
python manage.py test
```

From the `frontend/` directory:

```powershell
npm run build
npm run lint
```

---

## License

This project is open source and available under the [MIT License](LICENSE).
