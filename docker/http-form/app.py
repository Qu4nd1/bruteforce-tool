from flask import Flask, request          # Flask = le serveur ; request = la requete recue
import os

 
app = Flask(__name__)                      # cree l'application web
 
# valeur réécrite par build-all.sh
USERNAME = os.environ.get("TEST_USER", "admin")
PASSWORD = os.environ.get("TEST_PASSWORD", "password")
 
# Page HTML du formulaire : methode POST, deux champs username/password, un bouton submit.
LOGIN_FORM = """
<!doctype html>
<html>
  <body>
    <h2>Login</h2>
    <form method="post">
      <input name="username" placeholder="username">
      <input name="password" type="password" placeholder="password">
      <button type="submit">Login</button>
    </form>
  </body>
</html>
"""
 
@app.route("/login", methods=["GET", "POST"])   # une route, deux methodes
def login():
    if request.method == "POST":                 # le formulaire a ete soumis
        if request.form["username"] == USERNAME and request.form["password"] == PASSWORD:
            return "Welcome", 200                # bons identifiants -> 200
        return "Invalid credentials", 401        # mauvais -> 401
    return LOGIN_FORM                            # GET -> on affiche le formulaire
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)           # 0.0.0.0 = joignable depuis l'exterieur du conteneur
 
