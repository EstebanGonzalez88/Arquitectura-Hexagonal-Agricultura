import pika
import json

def publicar_evento(data):

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host='localhost')
    )

    channel = connection.channel()

    channel.queue_declare(queue='siembras_eventos')

    channel.basic_publish(
        exchange='',
        routing_key='siembras_eventos',
        body=json.dumps(data)
    )

    connection.close()