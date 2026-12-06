import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    db_url = os.getenv("DATABASE_URL")
    return psycopg.connect(db_url)