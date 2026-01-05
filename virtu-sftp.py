#!/usr/bin/env python3

import paramiko

# If needed for debugging, this works:
# sftp atrai@ftp.itginc.com
# 
# if you have this in ~/.ssh/config
# Host ftp.itginc.com 
#   HostKeyAlgorithms ssh-rsa

class SFTP:
    hostname = 'ftp.itginc.com'
    username = 'atrai'
    password = 'lKNXD16k'
    port     = 10000
    def __new__(cls):
        paramiko.transport.Transport._preferred_keys = ['ssh-rsa']
        transport = paramiko.Transport((cls.hostname, cls.port))
        transport.connect(username=cls.username, password=cls.password)
        sftp = paramiko.SFTPClient.from_transport(transport)
        return sftp

if __name__ == '__main__':
    sftp = SFTP()
    for remote_path in sftp.listdir():
        print(remote_path)
        # sftp.get(remote_path, local_path)
