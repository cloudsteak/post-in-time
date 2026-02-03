# PostInTime by CloudMentor

> **Schedule and automatically post videos to Instagram and TikTok with descriptions, hashtags, and first comments.**

![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

---

## 📖 Overview

PostInTime is a web application that allows content creators to schedule video posts to Instagram and TikTok with customizable descriptions, hashtags, and automatic first comments. Built for Kubernetes deployment with a focus on scalability and multi-tenant support.

### Key Features

- 🎥 **Video Upload & Scheduling** - Upload videos and schedule them for future posting
- 📱 **Multi-Platform Support** - Instagram and TikTok integration
- 👥 **Multi-Tenant** - Multiple users with isolated workspaces
- 🔐 **Google OAuth Authentication** - Secure login with Google Sign-In
- 💬 **First Comment Automation** - Automatically post a comment 5 minutes after publishing
- ☁️ **AWS S3 Integration** - Temporary video storage to minimize infrastructure costs
- 🚀 **Kubernetes Ready** - Designed for Civo Kubernetes deployment

---

## 🏗️ Architecture

### Tech Stack

**Backend:**
- FastAPI (Python 3.12)
- SQLAlchemy 2.0 (ORM)
- PostgreSQL 15 (Database)
- Redis (Cache & Queue)
- Celery (Background Tasks)
- Boto3 (AWS S3)

**Frontend** _(Coming Soon)_:
- Next.js 14+
- NextAuth.js (Google OAuth)
- TypeScript
- Tailwind CSS

**Infrastructure:**
- Kubernetes (Civo)
- Docker
- ArgoCD (GitOps Deployment)
- GitHub Actions (CI/CD)

### Project Structure

```
post-in-time/
├── backend/
│   ├── src/
│   │   ├── api/v1/routes/      # API endpoints
│   │   ├── core/               # Config, database, security
│   │   ├── models/             # SQLAlchemy models
│   │   ├── schemas/            # Pydantic schemas
│   │   ├── services/           # Business logic
│   │   ├── tasks/              # Celery tasks
│   │   └── main.py             # FastAPI app
│   ├── tests/                  # Unit tests
│   ├── Dockerfile
│   └── .env.example
├── frontend/                   # Next.js app (TBD)
├── k8s/                        # Kubernetes manifests
│   ├── backend/
│   ├── celery/
│   ├── redis/
│   └── postgres/
├── docs/                       # Documentation
├── pyproject.toml              # Python dependencies
└── docker-compose.yml          # Local development
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+** (3.12 recommended)
- **UV** (Python package manager)
- **Docker & Docker Compose**
- **PostgreSQL 15**
- **Redis 7**

### Installation

1. **Clone the repository:**

```bash
git clone https://github.com/cloudsteak/post-in-time.git
cd post-in-time
```

2. **Install UV:**

```bash
# macOS - Homebrew
brew install uv

# Linux/macOS - Official installer
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or via pip
pip install uv
```

3. **Initialize Python environment:**

```bash
# Create virtual environment with Python 3.12
uv venv --python 3.12

# Install dependencies
uv sync
```

4. **Setup environment variables:**

```bash
cp backend/.env.example backend/.env
# Edit backend/.env with your credentials
```

5. **Start services with Docker Compose:**

```bash
docker-compose up -d
```

6. **Access the application:**

- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

---

## 🐳 Docker Deployment

### Build Backend Image

```bash
docker build -t postintime-backend:latest -f backend/Dockerfile .
```

### Run Full Stack

```bash
docker-compose up -d
```

### Services

- **Backend API:** `http://localhost:8000`
- **PostgreSQL:** `localhost:5432`
- **Redis:** `localhost:6379`
- **Celery Worker:** Background tasks
- **Celery Beat:** Task scheduler

---

## 🔧 Development

### Database Migrations

```bash
# Create migration
uv run alembic revision --autogenerate -m "Description"

# Apply migration
uv run alembic upgrade head
```

### Running Tests

```bash
uv run pytest backend/tests/
```

### Code Formatting

```bash
uv run black backend/src
uv run ruff backend/src
```

---

## 🌐 API Endpoints

### Health & Status

- `GET /` - Root endpoint
- `GET /health` - Health check (for Kubernetes)

### Authentication _(Coming Soon)_

- `POST /api/v1/auth/google` - Google OAuth login
- `POST /api/v1/auth/refresh` - Refresh access token
- `POST /api/v1/auth/logout` - Logout

### Social Accounts _(Coming Soon)_

- `POST /api/v1/social/instagram/connect` - Connect Instagram account
- `POST /api/v1/social/tiktok/connect` - Connect TikTok account
- `GET /api/v1/social/accounts` - List connected accounts

### Scheduled Posts _(Coming Soon)_

- `POST /api/v1/posts` - Create scheduled post
- `GET /api/v1/posts` - List scheduled posts
- `GET /api/v1/posts/{id}` - Get post details
- `PUT /api/v1/posts/{id}` - Update scheduled post
- `DELETE /api/v1/posts/{id}` - Delete scheduled post

---

## 📦 Database Schema

### Tables

- **users** - User accounts (Google OAuth)
- **social_accounts** - Connected Instagram/TikTok accounts
- **scheduled_posts** - Video posts with scheduling info
- **post_logs** - Action history for posts

---

## 🔐 Environment Variables

See `backend/.env.example` for required environment variables:

- **Database:** `DATABASE_URL`
- **Redis:** `REDIS_URL`
- **AWS S3:** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_S3_BUCKET`
- **Google OAuth:** `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`
- **Instagram API:** `INSTAGRAM_CLIENT_ID`, `INSTAGRAM_CLIENT_SECRET`
- **TikTok API:** `TIKTOK_CLIENT_KEY`, `TIKTOK_CLIENT_SECRET`

---

## 🚀 Deployment

### Kubernetes (Civo)

_Deployment manifests and Helm charts will be in a separate repository._

**Deployment components:**
- Backend API (2 pods)
- Celery Worker (2 pods)
- Celery Beat (1 pod)
- PostgreSQL (StatefulSet)
- Redis (StatefulSet)

---

## 🗺️ Roadmap

### MVP (Phase 1)
- [x] Project structure & setup
- [x] Backend skeleton (FastAPI, models, database)
- [x] Docker configuration
- [ ] Google OAuth authentication
- [ ] Instagram API integration
- [ ] TikTok API integration
- [ ] Video upload to S3
- [ ] Post scheduling
- [ ] First comment automation
- [ ] Frontend (Next.js)

### Phase 2
- [ ] MFA support
- [ ] Analytics dashboard
- [ ] Batch upload
- [ ] Template management
- [ ] Retry mechanism for failed posts

---

## 📝 License

MIT License - see [LICENSE](LICENSE) for details.

---

## 👥 Credits

**Created by [CloudMentor](https://cloudmentor.com)**

---

## 📧 Support

For questions and support, please open an issue on GitHub.
