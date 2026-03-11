import mysql.connector

def get_connection():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="885810123",
        database="agricultura",
        port=3307
    )

    return conn