from flask import Flask, render_template, request

from services.authService import authService

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("index.html")

    email = request.form.get("email", "")
    password = request.form.get("password", "")
    AuthService = authService()
    try:
        return AuthService.login(email, password)
    except ValueError as error:
        return render_template("index.html", error=str(error)), 401

@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]
    AuthService = authService()
    try:
        return AuthService.registration(name, email, password)
    except ValueError as error:
        return render_template("index.html", error=str(error)), 401

if __name__ == "__main__":
    app.run()
