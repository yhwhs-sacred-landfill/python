#!/usr/bin/env python3

import os
import sys
import json
import base64
import requests

#import twitter
#api = twitter.Api(consumer_key=[consumer key],
#                  consumer_secret=[consumer secret],
#                  access_token_key=[access token],
#                  access_token_secret=[access token secret])

#app name: illumi-nation
#api key: 4c2lHsRxMncTQEefjlWrZDn4u
#api secret key: TOhYhouNqvUPRJtVtDcJzuxoItumYDfhcCdmhuLQj4DQrkyxiQ
#bearer token: AAAAAAAAAAAAAAAAAAAAAHjKHgEAAAAArhPg0q4BxRd1E747uA1mHwhqXGo%3Db6KUleyCZv8Tj0OnMWZYHTZoIpMm2LXqhGxXQq3pzbLUMombGg

client_key = '4c2lHsRxMncTQEefjlWrZDn4u'
client_secret = 'TOhYhouNqvUPRJtVtDcJzuxoItumYDfhcCdmhuLQj4DQrkyxiQ'

key_secret = f'{client_key}:{client_secret}'.encode('ascii')
b64_encoded_key = base64.b64encode(key_secret)
b64_encoded_key = b64_encoded_key.decode('ascii')

bearer_token = 'AAAAAAAAAAAAAAAAAAAAAHjKHgEAAAAArhPg0q4BxRd1E747uA1mHwhqXGo%3Db6KUleyCZv8Tj0OnMWZYHTZoIpMm2LXqhGxXQq3pzbLUMombGg'
headers = {
    'Authorization': f'Bearer {bearer_token}'
}

# BEARER_TOKEN='AAAAAAAAAAAAAAAAAAAAAHjKHgEAAAAArhPg0q4BxRd1E747uA1mHwhqXGo'
# curl "https://api.twitter.com/2/users/by/username/TwitterDev" -H "Authorization: Bearer $BEARER_TOKEN"

base_url = 'https://api.twitter.com'
username = 'selfdeclaredref'
full_url = f'{base_url}/2/users/by/username/{username}'
response = requests.get(full_url, headers=headers)
content = response.content.decode()
packet = json.loads(content)
user_id = packet['data']['id']


headers = {
    'authorization': f'Bearer {bearer_token}',
    'content-type': f'application/json',
}

username = 'selfdeclaredref'
params = {
    "query": f"from:{username} lang:en",
    "maxResults": "100",
}

url = f'https://api.twitter.com/1.1/search/tweets.json?q=%40twitterdev&maxresults=100'
response = requests.get(url, headers=headers)
content = response.content.decode()
packet = json.loads(content)
statuses = packet['statuses']
search_metadata = packet['search_metadata']

