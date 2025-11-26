from fastapi import FastAPI
from .routes import router as api_router
from .deps import init_app

app = FastAPI(title="Multi-Tenant Helpdesk - FastAPI")

@app.on_event("startup")
async def startup_event():
    await init_app(app)

app.include_router(api_router, prefix="/api")
