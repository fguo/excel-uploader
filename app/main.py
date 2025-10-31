from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Excel Generator API",
    description="An API to generate Excel files from JSON data",
    version="1.0.0"
)

app.include_router(router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the Excel Generator API"}