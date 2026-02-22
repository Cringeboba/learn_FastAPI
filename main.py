from fastapi import FastAPI, HTTPException, status
from router import router as tasks_router

app = FastAPI()

app.include_router(tasks_router)
