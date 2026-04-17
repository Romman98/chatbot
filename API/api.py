from fastapi import FastAPI 
from openapi import generate_sql 
from openapi import generate_answer 
import mysql.connector 

app = FastAPI() 

def get_connection(): 
    return mysql.connector.connect( 
        user="root", 
        password="password", 
        host="localhost", 
        database="sales" 
    ) 

def open_connection(): 
    cnx = get_connection() 
    cursor = cnx.cursor() 
    return cnx, cursor 

def close_connection(cnx, cursor): 
    cnx.close() 
    cursor.close() 

@app.get("/query")
def query(q: str):
    sql = generate_sql(q)

    cnx, cursor = open_connection()
    cursor.execute(sql)

    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    close_connection(cnx, cursor)

    # structured result for LLM
    result = [dict(zip(columns, row)) for row in rows]

    answer = generate_answer(q, result)

    return {
        "answer": answer
    }