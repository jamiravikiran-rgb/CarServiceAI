from fastapi import FastAPI
from backend.app.api.v1.routes import router

from backend.app.database.database import engine, Base
from backend.app.models.car import Car


app = FastAPI(title="Car Service AI",
              description="An AI-powered car service application",
              version="1.0.0")

# Create the database tables
Base.metadata.create_all(bind=engine)
#Car.__table__.create(engine, checkfirst=True)

app.include_router(router, prefix="/api/v1")
