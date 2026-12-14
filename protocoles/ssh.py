import paramiko

def attempt_connection(host, port, username, password):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(hostname = host, port = port, username = username, password = password)
        client.close()
        return True
    except paramiko.AuthenticationException:
        return False
