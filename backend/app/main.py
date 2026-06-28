from fastapi import FastAPI
from backend.app.api.v1.routes import router

app = FastAPI(title="Car Service AI",
              description="An AI-powered car                      service application",
              version="1.0.0")

app.include_router(router, prefix="/api/v1")