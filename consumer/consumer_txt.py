import pika
import json

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)

channel = connection.channel()

channel.queue_declare(queue='siembras_eventos')

def callback(ch, method, properties, body):

    data = json.loads(body)

    texto = f"Evento: {data['evento']} | Cultivo: {data['cultivo']} | Hectareas: {data['hectareas']} | Fecha: {data['fecha']}\n"

    with open("registro_siembra.txt", "a") as archivo:
        archivo.write(texto)

    print("Evento procesado:", texto)


channel.basic_consume(
    queue='siembras_eventos',
    on_message_callback=callback,
    auto_ack=True
)

print("Esperando eventos...")

channel.start_consuming()