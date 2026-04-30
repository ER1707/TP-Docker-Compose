from fastapi import FastAPI, HTTPException
from motor.motor_asyncio import AsyncIOMotorClient
import mysql.connector
import os

app = FastAPI()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://admin:password@db_mongo:27017")
MYSQL_CONFIG = {
    'user': os.getenv("MYSQL_USER", "user"),
    'password': os.getenv("MYSQL_PASSWORD", "password"),
    'host': os.getenv("MYSQL_HOST", "db_mysql"),
    'database': os.getenv("MYSQL_DATABASE", "db")
}

@app.get("/posts")
async def get_posts():
    try:
        client = AsyncIOMotorClient(MONGO_URL)
        db = client.blog_db
        cursor = db.posts.find({}, {"_id": 0})
        posts = await cursor.to_list(length=100)
        return posts
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/users")
def get_users():
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nom, email FROM utilisateurs")
        users = cursor.fetchall()
        conn.close()
        return users
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    try:
        posts = await get_posts()
        users = get_users()
        return {"status": "OK", "database_mongo": "Connected", "database_mysql": "Connected"}
    except Exception:
        raise HTTPException(status_code=503, detail="Un service est indisponible")