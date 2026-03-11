from infrastructure.database import get_connection
from infrastructure.rabbitmq import publicar_evento


def crear_siembra(cultivo, hectareas, fecha):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO siembras (cultivo, hectareas, fecha)
    VALUES (%s,%s,%s)
    """

    cursor.execute(query,(cultivo,hectareas,fecha))

    conn.commit()

    evento = {
        "evento": "siembra_creada",
        "cultivo": cultivo,
        "hectareas": hectareas,
        "fecha": fecha
    }

    publicar_evento(evento)

    return {"mensaje":"siembra registrada"}