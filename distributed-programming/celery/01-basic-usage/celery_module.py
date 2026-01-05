#!/usr/bin/env python3

# Start whichever broker you've chosen
#
# sudo systemctl start rabbitmq.service

from celery import Celery

# Set the first argument to the name of the current module.
# This is only needed so that names can be automatically
# generated when the tasks are defined in the __main__ module.
# 
# The second argument is the broker keyword argument, specifying
# the URL of the message broker you want to use. Here using RabbitMQ
# (also the default option). See Choosing a Broker above for more
# choices - for RabbitMQ you can use amqp://localhost, or for Redis
# you can use redis://localhost.

# app = Celery('celery_module', broker = 'pyamqp://guest@localhost//')
app = Celery('celery_module', backend='rpc://', broker='pyamqp://')

@app.task
def add(x, y):
    return x + y
