import os
import psycopg2
import redis
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "db"),
        port=5432,
        user=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD"),
        database=os.getenv("POSTGRES_DB", "postgres")
    )

def get_redis_client():
    return redis.Redis(
        host=os.getenv("REDIS_HOST", "redis"),
        port=6379,
        decode_responses=True
    )

@app.get("/")
async def get_students():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nom, promo FROM students")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    
    views = 0
    try:
        redis_client = get_redis_client()
        views = redis_client.incr("page_views")
    except:
        views = None
    
    students = []
    for row in rows:
        students.append({
            "id": row[0],
            "nom": row[1],
            "promo": row[2],
            "views": views
        })
    
    return students
