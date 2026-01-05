#!/usr/bin/env python2

# Note: this IS working correctly, but since both accounts are on the same host (my server), it only does the last one.
# You can get sround this by placing a botnetCommand('uname -a') line after EACH call to addClient()

import pxssh

class Client:

    def __init__(self, host, user, password, port=22):
        self.host = host
        self.user = user
        self.password = password
        self.port = port
        self.session = self.connect()

    def connect(self):
        try:
            s = pxssh.pxssh()
            s.login(self.host, self.user, self.password, port=self.port)
            return s
        except Exception, e:
            print e
            print '[-] Error Connecting'

    def send_command(self, cmd):
        self.session.sendline(cmd)
        self.session.prompt()
        return self.session.before

def botnetCommand(command):
    for client in botNet:
        output = client.send_command(command)
    print '[*] Output from ' + client.host
    print '[+] ' + output + '\n'

def addClient(host, user, password, port=22):
    client = Client(host, user, password, port)
    botNet.append(client)

botNet = []
password = raw_input('Gimmie yo password: ')
addClient('68.108.249.206', 'jason', password, port=666)
addClient('192.168.0.2'   , 'erin', 'b33n3b33n3')
botnetCommand('uname -a')
