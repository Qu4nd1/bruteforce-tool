from wordlist.reader import read_passwords
from protocoles.http import attempt_connection

def find_password(url, username, path):
    for password in read_passwords(path):
        if attempt_connection(url, username, password):
            return password
    return None
        
if __name__ == "__main__":
    print(find_password("http://localhost:8080", "admin", "wordlist/dictionnaries/rockyou.txt"))