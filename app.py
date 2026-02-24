from flask import Flask, request, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash


class User:
    """Model użytkownika aplikacji."""
    def __init__(self, username: str, password: str):
        self.username = username
        self.password_hash = generate_password_hash(password)

    def verify_password(self, password: str) -> bool:
        """Sprawdza poprawność hasła."""
        return check_password_hash(self.password_hash, password)


class AuthService:
    """Logika rejestracji, logowania i sesji użytkownika."""
    def __init__(self):
        self._users = {}  # pseudo-baza danych

    def register(self, username: str, password: str) -> bool:
        """Rejestruje nowego użytkownika, jeśli nie istnieje."""
        if username in self._users:
            return False
        self._users[username] = User(username, password)
        return True

    def authenticate(self, username: str, password: str) -> bool:
        """Sprawdza, czy istnieje użytkownik o podanym haśle."""
        if username not in self._users:
            return False
        return self._users[username].verify_password(password)

    def get_user(self, username: str):
        return self._users.get(username)


class AppController:
    """Warstwa kontrolera aplikacji."""
    def __init__(self, auth_service: AuthService):
        self.auth_service = auth_service

    def register_user(self, username, password):
        return self.auth_service.register(username, password)

    def login_user(self, username, password):
        return self.auth_service.authenticate(username, password)

    def current_user(self):
        return session.get("username")


# ------------------ Flask App ---------------------

app = Flask(__name__)
app.secret_key = "super-secret-key"

auth_service = AuthService()
controller = AppController(auth_service)


@app.route("/register", methods=["POST"])
def register():
    data = request.json
    created = controller.register_user(data["username"], data["password"])
    if created:
        return jsonify({"message": "Konto utworzone"}), 201
    return jsonify({"message": "Użytkownik już istnieje"}), 400


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    if controller.login_user(data["username"], data["password"]):
        session["username"] = data["username"]
        return jsonify({"message": "Zalogowano pomyślnie"})
    return jsonify({"message": "Błędne dane logowania"}), 401


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Wylogowano"})


@app.route("/profile", methods=["GET"])
def profile():
    user = controller.current_user()
    if not user:
        return jsonify({"message": "Brak dostępu — zaloguj się"}), 401
    return jsonify({"username": user})


if __name__ == "__main__":
    app.run(debug=True)
