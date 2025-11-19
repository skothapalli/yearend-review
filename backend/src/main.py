from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import sessionmaker
from database import engine, SessionLocal
from routes import auth, assessment, review

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(assessment.router)
app.include_router(review.router)

@app.on_event("startup")
def startup():
    # Create the database tables
    pass

@app.on_event("shutdown")
def shutdown():
    pass