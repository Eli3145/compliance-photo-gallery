from fastapi import FastAPI
from app.routers import property

app = FastAPI(title="Compliance Photo Gallery API")

app.include_router(property.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Compliance Photo Gallery API"}
