from ftplib import FTP, error_perm

def attempt_connection(host, port, username, password):
    client = FTP()
    client.connect(host, port)
    try:
        client.login(username, password)
        client.quit()
        return True
    except error_perm:
        return False
