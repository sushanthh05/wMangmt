import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from fastapi import FastAPI
from database.db import engine, Base, SessionLocal
from backend.routes.api import router
from database.models import User

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Intelligent Waste Management API")

# Setup dummy user on startup
@app.on_event("startup")
def startup_event():
    db = SessionLocal()
    if not db.query(User).filter(User.id == 1).first():
        dummy_user = User(name="Test Citizen", points=0)
        db.add(dummy_user)
        db.commit()
    db.close()

app.include_router(router)
