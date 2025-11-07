import asyncio
import logging

from fastapi import FastAPI

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
logger.addHandler(handler)

app = FastAPI()

@app.get("/")
async def hello_world():
    logger.info("Hello, World!")
    return {"message": "Hello, World!"}
