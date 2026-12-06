from fastapi import FastAPI
from db import get_connection
from psycopg.rows import dict_row


app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, Aurora Backend is running!"}

@app.get("/test-connection")
def test_connection():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT NOW();")
        db_time = cur.fetchone()[0]
        cur.close()
        conn.close()
        return {"status": "success", "database_time": str(db_time)}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/products")
def get_products():
    conn = get_connection()
    cur = conn.cursor(row_factory=dict_row)
    cur.execute("SELECT * FROM products;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows