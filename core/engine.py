from wordlist.reader import read_passwords
from protocoles import http
from protocoles import ssh
# "ssh": ssh.attempt_connection
from protocoles import ftp
# "ftp": ftp.attempt_connection
dispatch = {"http": http.attempt_connection} # Ajouter les autres protocoles dès que prêt

def find_password(host, port, username, path, protocol):
    for password in read_passwords(path):
        if dispatch[protocol](host, port,  username, password):
            return password
    return None
        
if __name__ == "__main__":
    print(find_password("localhost", "8080", "admin", "wordlist/dictionnaries/rockyou.txt", "http"))