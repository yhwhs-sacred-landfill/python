#!/usr/bin/env python3

import pika

parameters = pika.ConnectionParameters('localhost')
connection = pika.BlockingConnection(parameters)
channel = connection.channel()

channel.queue_declare(queue = 'hello')

channel.basic_publish(
    exchange = '',
    routing_key = 'hello',
    body = 'Hello World!'
)

print("[+] Sent message")

connection.close()


