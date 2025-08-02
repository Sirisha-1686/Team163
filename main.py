from fastapi import FastAPI
from llm_connector import router

app = FastAPI()
app.include_router(router)
