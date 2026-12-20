Petit site Flask pour comprendre HTTP, les cookies et les sessions.

## Ce que fait le projet
- Page de connexion (POST /login) et page protégée
- Cookie de session : HttpOnly, SameSite=Lax (Secure en production)
- Mot de passe lu dans la variable d'environnement APP_PASSWORD, jamais dans le code

## Lancer
python3 -m venv venv && source venv/bin/activate
pip install flask
APP_PASSWORD="un-mot-de-passe-de-test" python3 app.py

## Ce que j'ai observé (outils de développement)
- Après la connexion : 302 + en-tête Set-Cookie
- Le navigateur renvoie ensuite Cookie: session_id=... à chaque requête
- Un cookie modifié à la main : le serveur ne le retrouve pas et déconnecte
- Mauvais mot de passe : 401, aucun cookie créé

## Limites (volontaires)
- Sessions en mémoire, sans expiration
- Pas de limitation des essais de connexion
- Serveur de développement, debug=True 