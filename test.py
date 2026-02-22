from fastapi import FastAPI,HTTPException, status

app = FastAPI()

@app.get("/ok", status_code=status.HTTP_200_OK)
async def piska():
    return {"status": "success"}

@app.get("/not-found", status_code=status.HTTP_404_NOT_FOUND)
async def popka():
    return {"status": "error"}
