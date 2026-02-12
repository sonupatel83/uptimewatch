from fastapi import FastAPI
from dotenv import load_dotenv

from app.routers import monitors, checks
from app.scheduler import start_scheduler

from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI(title="UptimeWatch API")

app.include_router(monitors.router)
app.include_router(checks.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "ok"}

@app.on_event("startup")
def startup_event():
    start_scheduler()

