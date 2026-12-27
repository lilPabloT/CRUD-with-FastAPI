from fastapi import FastAPI
from routers.item import router as item_router

app = FastAPI()
app.include_router(item_router)

@app.get('/')
def home():
    return {"message": "Welcome to mi API"}
