from fastapi import FastAPI

from backend.app.api.health import router as health_router

app = FastAPI(title="AxisFlow API", version="0.1.0")
app.include_router(health_router, prefix="/api")


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "AxisFlow API online"}
