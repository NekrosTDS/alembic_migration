import logging
from fastapi import FastAPI

logging.basicConfig(level=logging.INFO)

from routes import animals, tasks

app = FastAPI()

app.include_router(animals.router, prefix="/animals", tags=["animals"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])

@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
