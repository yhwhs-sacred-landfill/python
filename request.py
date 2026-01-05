#!/usr/bin/env python3

import io
import requests

# params are the GET parameters, not http headers
params = {'key1': 'value1', 'key2': 'value2'}
r = requests.get('https://httpbin.org/get', params=params)
print(f"response.url: {r.url}")

# binary response content
import PIL
img = PIL.Image.open(io.BytesIO(r.content))

# make requests and sessions
# log in to a website and steal this info from the 'payload' in dev tools
data = {
    'rcp_user_login': username,
    'rcp_user_pass': password,
    'rcp_action': 'login',
    'rcp_redirect': 'https://codepip.com/games/',
    'rcp_login_nonce': 'f3b9efd82e',
}
url = 'https://codepip.com/login/'
session = requests.Session()
response = session.post(url=url, data=data)
page = response.content.decode()

import bs4
soup = bs4.BeautifulSoup(page, 'html.parser')
un = soup.find('a', attrs={'id': 'username'})
assert un.text.strip() == username
