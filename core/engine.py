from wordlist.reader import read_passwords, count_passwords
from protocoles import http
from protocoles import http_form
from protocoles import ssh
from protocoles import ftp
dispatch = {"http": http.attempt_connection, "http_form": http_form.attempt_connection, "ssh": ssh.attempt_connection, "ftp": ftp.attempt_connection} # Ajouter les autres protocoles dès que prêt

def find_password(host, port, username, path, protocol):
    width = 30
    total = count_passwords(path)
    for index, password in enumerate(read_passwords(path), start=1):
        if dispatch[protocol](host, port,  username, password):
            print()
            return password
        pourcent = int((index/total)*100)
        filled = int(pourcent / 100 * width)
        progression = f'[{"#"*filled}{"-"*(width-filled)}] ({pourcent}/100)'
        if index%50 == 0:
            print(f"\r{progression}", end="", flush=True)
    return None
        
if __name__ == "__main__":
    print(find_password("localhost", "8080", "admin", "wordlist/dictionnaries/rockyou.txt", "http"))
# [##############--------------------] (42/100)