#!/usr/bin/python3

# http: bare-bones http library
import http
http.client.ACCEPTED  == 202
http.client.NOT_FOUND == 404
c = http.client.HTTPConnection('www.google.com')
c.host == 'www.google.com'
c.port == 80
c.connect()
c.request('GET', '/index.html')
r = c.getresponse()
r.getheaders()
# [('Cache-Control', 'no-cache'),
#  ('Content-Length', '2539'),
#  ('Content-Type', 'text/html'),
#  ('Date', 'Thu, 25 Sep 2014 20:40:09 GMT'),
#  ('Expires', '0')]
r.headers['Cache-Control'] == 'no-cache'
r.reason == 'OK'
r.code == 200
r.getcode() == 200
page = r.read().decode()

