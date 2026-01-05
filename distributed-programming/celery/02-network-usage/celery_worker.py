#!/usr/bin/env python3

# sudo systemctl start rabbitmq.service

import os
import re
import bs4
import time
import random
import celery
import requests
import collections

app = celery.Celery('celery_worker', backend='rpc://', broker='pyamqp://')

@app.task
def count_words(url):
    response = requests.get(url)
    page = response.content.decode()
    soup = bs4.BeautifulSoup(page, 'html.parser')
    words = re.findall(r'\w+', soup.text.lower())
    counter = collections.Counter(words)
    return counter

