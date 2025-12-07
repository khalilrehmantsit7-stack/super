# FIR-EZ Setup Guide

Follow these steps to initialize and run the project locally.

## 1. Initialize Git Repository
```bash
cd fir-ez
git init
git add .
git commit -m "Initial scaffold"
# Optional: Connect to GitHub
# git remote add origin git@github.com:<username>/fir-ez.git
# git branch -M main
# git push -u origin main
```

## 2. Environment Configuration
1.  Copy the example environment file:
    ```bash
    cp .env.example .env
    ```
    *(On Windows Command Prompt: `copy .env.example .env`)*
2.  Edit `.env` and set your passwords and API keys.
    *   For development, you can keep the default placeholders or set dummy values.

## 3. Run with Docker Compose
Build and start the services:
```bash
docker-compose up --build
```
*   **Frontend**: [http://localhost:3000](http://localhost:3000)
*   **Backend API**: [http://localhost:8000/docs](http://localhost:8000/docs)

## 4. Testing the API
You can use `curl` or the Swagger UI at `/docs`.

**Example: Create FIR (Text)**
```bash
curl -X POST "http://localhost:8000/api/v1/fir/create" \
 -H "Content-Type: application/x-www-form-urlencoded" \
 -d "text=My phone was stolen&language=en"
```

**Example: Check Status**
```bash
curl "http://localhost:8000/api/v1/fir/status/1"
```

## 5. Troubleshooting
*   **Database Connection**: If the backend fails to connect to the DB, ensure the `db` service is healthy. Docker Compose usually handles the startup order, but the DB might take a few seconds to be ready.
*   **Ports**: Ensure ports `3000` and `8000` are not occupied by other applications.
