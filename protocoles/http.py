import requests

def attempt_connection(host, port, username, password):
    url = (f"http://{host}:{port}")
    response = requests.get(url, auth=(username, password))
    return response.status_code == 200
    
if __name__ == "__main__":
    print("bon mdp:", attempt_connection("localhost", "8080", "admin", "password"))
    print("mauvais mdp:", attempt_connection("localhost", "8080", "admin", "test"))
