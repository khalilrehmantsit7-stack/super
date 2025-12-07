# FIR-EZ

Multilingual Voice/Text FIR Web App MVP.

## Tech Stack
- **Frontend**: React (Vite)
- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **Infrastructure**: Docker, Docker Compose, GitHub Actions

## Prerequisites
- Docker & Docker Compose installed.
- VS Code with Dev Containers extension (optional but recommended).

## Quick Start (Dev Container)
1. Open this folder in VS Code.
2. Click "Reopen in Container" when prompted.
3. The environment will be set up automatically with Python, Node, and Docker.

## Quick Start (Docker Compose)

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd fir-ez
   ```

2. **Set up Environment Variables**
   - Copy `.env.example` to `.env` (if using dotenv) or edit `docker-compose.yml` directly.
   - Replace placeholders like `{{POSTGRES_PASSWORD}}` with secure values.

3. **Run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

4. **Access the App**
   - Frontend: `http://localhost:3000`
   - Backend API Docs: `http://localhost:8000/docs`

## Key Endpoints
- `POST /api/v1/fir/create`: Submit FIR (Voice/Text)
- `GET /api/v1/fir/status/{id}`: Check status & download PDF

## Development Flow
- **Backend**: `backend/app` contains the API logic. Services for Speech, Translation, and PDF are in `backend/app/services`.
- **Frontend**: `frontend/src` contains the React app. `RecordForm.jsx` handles input.

## Security
See `SECURITY.md` for the security checklist.
