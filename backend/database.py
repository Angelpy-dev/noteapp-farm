import os

# need pip install
from pymongo import AsyncMongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv

load_dotenv()

#this venv interpreter that works here: /workspaces/noteapp-farm/backend/venv/bin/python

MONGO_STRING=os.getenv("MONGO_STRING")
DB_NAME=os.getenv("DB_NAME")

#handling if env variabels are not found/wrong
if not MONGO_STRING or not DB_NAME:
    raise RuntimeError("MISSING MONGO_URL OR DB_NAME ENVIRONMENT VARIABLES")

#connecting to mongodb
try:
    client=AsyncMongoClient(MONGO_STRING)
    db=client[DB_NAME]
    #walau udah konek database belum muncull di atlas, kayaknya pas udah di pake(untuk create dll) baru dibuat
    print("Successfully connetced")
except PyMongoError as e:
    raise RuntimeError(f"MongoDB connection error: {e}")