from fastapi import FastAPI
import sqlite3 

DB_NAME = 'Library.db'
app = FastAPI()


@app.get('/getAll/')
def select_all_book():
    query = 'SELECT * FROM Book'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    result = cursor.execute(query).fetchall()
    conn.close()
    return {'result' : result}

@app.get('/')
def home():
    return {'test':'test'}