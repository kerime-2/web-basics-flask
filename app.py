import os
import secrets
from flask import Flask, request, make_response, redirect

app = Flask(__name__)

sessions = {}  # identifiant de session -> nom de l'utilisateur (en mémoire)

FORM = """
<h1>Connexion</h1>
<form method="post" action="/login">
  <input name="username" placeholder="Nom"><br>
  <input name="password" type="password" placeholder="Mot de passe"><br>
  <button>Se connecter</button>
</form>
"""

@app.route("/")
def accueil():
    sid = request.cookies.get("session_id")
    user = sessions.get(sid)
    if user:
        return f"Bonjour {user} ! <a href='/logout'>Se déconnecter</a>"
    return FORM

@app.route("/login", methods=["POST"])
def login():
    attendu = os.environ.get("APP_PASSWORD")  # le mot de passe n'est PAS dans le code
    if (not attendu
            or request.form.get("username") != "demo"
            or request.form.get("password") != attendu):
        return "Identifiants incorrects", 401
    sid = secrets.token_hex(16)
    sessions[sid] = "demo"
    resp = make_response(redirect("/"))
    resp.set_cookie("session_id", sid, httponly=True, samesite="Lax", secure=False)
    return resp

@app.route("/logout")
def logout():
    sessions.pop(request.cookies.get("session_id"), None)
    resp = make_response(redirect("/"))
    resp.delete_cookie("session_id")
    return resp

if __name__ == "__main__":
    app.run(debug=True)