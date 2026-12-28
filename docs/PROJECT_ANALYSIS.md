# YT Research Hub — Project Analysis & Documentation

## 1. What We Built (Current State)

YT Research Hub is a full-stack SaaS web application designed for YouTube creators to research content topics, analyze competitor videos, and score video relevance using a hybrid NLP + engagement ranking pipeline.

### Backend Architecture (`backend/`)
- **Authentication (`accounts/`)**:
  - User registration (`POST /api/auth/register/`), JWT login (`POST /api/auth/login/`), token refresh (`POST /api/auth/token/refresh/`), and authenticated user profile (`GET /api/auth/me/`).
  - Built with Django REST Framework and `djangorestframework-simplejwt`.
- **Database Models (`research/models.py`)**:
  - `ResearchSession`: Tracks each user's topic research session (`user`, `original_query`, `created_at`).
  - `SearchQuery`: Stores expanded search queries linked to a `ResearchSession`.
  - `VideoResult`: Persists fetched YouTube video metadata (`video_id`, `title`, `description`, `channel_title`, `published_at`, `view_count`, `like_count`, `comment_count`, `duration`, `relevance_score`).
  - `Search`: Stores user keyword searches for paginated history and dashboard analytics.
- **Query Expansion Engine (`research/query_engine.py`)**:
  - Generates word permutations/combinations, appends YouTube-specific modifiers (`live`, `highlights`, `news`, `latest`, `analysis`, `shorts`, etc.), and applies generic search-intent patterns (`how to ...`, `best ...`, `... tutorial`, `... comparison`).
- **YouTube Data API v3 Service (`research/services/youtube_service.py`)**:
  - Queries YouTube Data API v3 (`search().list` and `videos().list`) for video snippets, thumbnails, durations, and engagement statistics (`viewCount`, `likeCount`, `commentCount`).
  - Includes an automatic fallback mock generator (`_get_mock_youtube_results`) when `YOUTUBE_API_KEY` is missing or API quota is exceeded.
- **Hybrid AI/NLP Relevance Scoring (`research/relevance.py` & `research/semantic_similarity.py`)**:
  - **Keyword Overlap & Engagement (`calculate_relevance_score`)**: Scores title/description keyword matches and view/like/comment engagement.
  - **TF-IDF Cosine Similarity (`calculate_text_similarity`)**: Expands common abbreviations (`ai`, `ml`, `dl`, `nlp`) and computes TF-IDF vector cosine similarity via `scikit-learn`.
  - **Semantic Similarity (`calculate_semantic_similarity`)**: Encodes topic and video text using `sentence-transformers` (`all-MiniLM-L6-v2` on PyTorch) and computes cosine similarity.
  - **Weighted Final Score (`calculate_final_score`)**: Combines `content_score` (10% keyword + 20% TF-IDF + 70% semantic) at 80% weight with `engagement_score` at 20% weight.
- **Research Analytics (`research/analytics.py`)**:
  - Computes `total_videos`, `average_relevance_score`, `average_views`, `average_likes`, `average_comments`, `average_engagement`, `highest_rated_video`, and `most_viewed_video`.
- **Context Analyzer (`research/context_analyzer.py`)**:
  - Standalone helper for extracting terms and classifying video context (`finance`, `education`, `technology`). *(Not yet wired into the main pipeline.)*
- **REST API & Pagination (`research/views.py`, `research/pagination.py`)**:
  - `POST /api/research/`: Executes the full research pipeline, persists results, and returns analytics + top 10 ranked videos.
  - `GET/POST /api/searches/` & `DELETE /api/searches/<id>/`: Paginated keyword history management.
  - `GET /api/history/` & `DELETE /api/history/<session_id>/`: Paginated `ResearchSession` history management.
  - `GET /api/dashboard/stats/` & `GET /api/dashboard/`: User search metrics, 7-day search trend, week-over-week comparison, top keywords, and recent searches.
- **Automated Tests (`accounts/tests.py`, `research/tests.py`)**:
  - API test coverage for registration, JWT login, profile retrieval, search creation/trimming/validation, pagination, user isolation on delete, and dashboard statistics.

### Frontend Architecture (`frontend/`)
- **Auth & API Layer (`src/context/AuthContext.tsx`, `src/services/api.ts`)**:
  - JWT access/refresh token storage in `localStorage` with Axios interceptors that automatically refresh expired access tokens on `401` responses and redirect to `/login` on failure.
- **Routing (`src/App.tsx`)**:
  - `ProtectedRoute` wrapper guarding `/dashboard`, `/research`, and `/history`, alongside public `/login` and `/register` routes.
- **Pages (`src/pages/`)**:
  - `Research.tsx`: Topic search input, suggested topic chips, loading indicator, analytics summary bar, and responsive video result cards with thumbnails, relevance badges, engagement stats, and YouTube links.
  - `Dashboard.tsx`: KPI cards (total searches, weekly searches + % change, saved searches), 7-day search trend bar chart, top keywords, and recent searches.
  - `History.tsx`: Paginated search history list with delete actions.

### Infrastructure (`docker-compose.yml`, `backend/Dockerfile`)
- Containerized PostgreSQL 17 with healthchecks and a Gunicorn-served Django backend container.

---

## 2. What We Need to Do Now (Action Items & Roadmap)

### Immediate Pre-Push & Code Quality Tasks
1. **Add Environment Variable Templates**: Create `.env.example` (root) and `frontend/.env.example` so anyone cloning the repo knows the required keys (`SECRET_KEY`, `POSTGRES_*`, `YOUTUBE_API_KEY`, `VITE_API_URL`) without exposing real credentials.
2. **Initialize Git & Push to GitHub**: Run `git init`, verify `.gitignore` excludes `.env`, `venv/`, `node_modules/`, `db.sqlite3`, and `dist/`, then push to a new GitHub repository.
3. **Clean Up Duplicate Imports**:
   - `backend/research/views.py` (duplicate `Count`, `timezone`, `timedelta`, `TruncDate`, `APIView`, `status` imports).
   - `backend/research/services/research_service.py` (duplicate `search_youtube` import).
   - `backend/accounts/views.py` (duplicate `RegisterSerializer` import).
4. **Optimize Model Loading**: Lazy-load `SentenceTransformer("all-MiniLM-L6-v2")` in `backend/research/semantic_similarity.py` so Django management commands (`migrate`, `test`, `makemigrations`) do not load PyTorch/transformers at import time.
5. **Avoid Double Scoring**: In `backend/research/services/research_service.py`, reuse the `relevance_score` already computed in `research_topic()` instead of recalculating it inside `save_research_results()`.

### Short-Term Feature & Testing Improvements
1. **Interactive Session History**: Allow users on `History.tsx` to click a past `ResearchSession` and view its saved `VideoResult` cards and analytics without re-calling the YouTube API.
2. **Integrate `context_analyzer.py`**: Wire domain context detection (`finance`, `education`, `technology`) into the research pipeline or UI filters.
3. **Consolidate Legacy & Active Endpoints**: Either deprecate `/api/history/` & `/api/dashboard/` or align them with `/api/searches/` & `/api/dashboard/stats/`.
4. **Expand Test Coverage**: Add unit/integration tests for `query_engine.py`, `relevance.py`, `analytics.py`, and `POST /api/research/` (with mocked YouTube API responses), plus frontend component tests.

### Next-Phase Roadmap (Month 2+)
1. **AI Content & Script Assistant**: Integrate an LLM (e.g., Gemini API) to generate video titles, hooks, outlines, and content-gap recommendations from top-performing results.
2. **Google Trends & Keyword Difficulty**: Add trend velocity and competition metrics for researched keywords.
3. **Async Processing & Caching**: Introduce Redis + Celery for caching YouTube API responses and running heavy NLP scoring asynchronously.
4. **Full-Stack Deployment & CI/CD**: Add a frontend service to `docker-compose.yml`, configure GitHub Actions (`manage.py test`, `npm run build`, `eslint`), and deploy to a live URL for portfolio/resume showcase.

---

## 3. Tech Stack

### Currently Used
- **Backend**: Python 3.13, Django 6.1, Django REST Framework 3.18, Simple JWT (`djangorestframework_simplejwt`), Gunicorn
- **Database**: PostgreSQL 17 (`psycopg2-binary`)
- **AI / NLP & Data**: `sentence-transformers` (`all-MiniLM-L6-v2`), PyTorch, `scikit-learn` (TF-IDF & Cosine Similarity), `google-api-python-client` (YouTube Data API v3)
- **Frontend**: React 19, TypeScript, Vite 8, React Router DOM 7, Axios
- **DevOps**: Docker, Docker Compose

### Planned / Going to Use
- **Generative AI**: Gemini API / OpenAI API (for title, hook, and script generation)
- **Trend Data**: Google Trends API (`pytrends` / SerpAPI)
- **Caching & Background Tasks**: Redis, Celery
- **Data Visualization**: Recharts or Chart.js
- **CI/CD & Hosting**: GitHub Actions, Vercel / Netlify (Frontend), Render / Railway / AWS (Backend + PostgreSQL)
