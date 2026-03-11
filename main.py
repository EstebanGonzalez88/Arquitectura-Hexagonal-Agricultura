from fastapi import FastAPI
from application.siembra_service import crear_siembra
from infrastructure.database import get_connection

app = FastAPI()

@app.post("/siembras")

def crear(cultivo:str, hectareas:int, fecha:str):

    return crear_siembra(cultivo, hectareas, fecha)


@app.get("/siembras")

def listar():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM siembras")

    data = cursor.fetchall()

    return data