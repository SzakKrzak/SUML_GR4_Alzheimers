from fastapi import FastAPI

from backend.app.routers import diagnose

app = FastAPI(
    telemetry={
        "tracing": False,
        "exclude": lambda scope: scope["path"] == "/health",
    }
)

app.include_router(diagnose.router)

@app.get("/")
async def root():
    return {}

@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok"}