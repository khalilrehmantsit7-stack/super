from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import v1

app = FastAPI(title="FIR-EZ API", version="0.1.0")

# CORS Configuration
origins = [
    "http://localhost:3000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(v1.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to FIR-EZ API"}
