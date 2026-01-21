from fastapi import FastAPI
from app.routers import items, auth, agent
from config.settings import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
)

app.include_router(auth.router)
app.include_router(items.router, prefix="/api/v1")
app.include_router(agent.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Hello from the professional project!"}

