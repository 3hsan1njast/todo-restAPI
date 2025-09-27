from fastapi import FastAPI
from database import create_db_and_tables
from routes.auth import router as auth_router
from routes.tasks import router as tasks_router
import uvicorn

app = FastAPI(title="Todo List API")

app.include_router(auth_router)
app.include_router(tasks_router)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

if __name__ == "__main__":
    uvicorn.run(app, port=8000)