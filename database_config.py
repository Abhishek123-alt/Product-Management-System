import os

from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
load_dotenv()  # take environment variables

client = None
db = None

def get_client():
    global client

    if client is None:
        client = AsyncIOMotorClient(os.getenv('MONGODB_URI'))

    return  client


def get_db():
    global db
    if db is None:
        db = get_client()[os.getenv('MONGODB_NAME')]

    return db
