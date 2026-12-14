import requests

def attempt_connection(host, port, username, password):
    url = (f"http://{host}:{port}/login")
    response = requests.post(url, data={"username": username, "password": password})
    return response.status_code == 200