import os

from flask import Flask, render_template, request, session

from services.authService import authService
from services.infoService import infoService

app = Flask(__name__)
app.config['SECRET_KEY'] = "secret"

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

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    user = session.get("user")
    InfoService = infoService()
    if request.method == "GET":
        return render_template("dashboard.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper(),
                total_loans=InfoService.getTotalLoans(),
                active_loans=InfoService.getActiveLoans(),
                pending_loans=InfoService.getPendingLoans(),
                repaid_loans=InfoService.getRepaidLoans(),
                overdue_loans=InfoService.getOverdueLoans(),
                total_borrowers=InfoService.getTotalBorrowers(),
                total_outstanding=InfoService.getTotalOutstanding())
    return render_template("dashboard.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('user_name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper(),
                total_loans=InfoService.getTotalLoans(),
                active_loans=InfoService.getActiveLoans(),
                pending_loans=InfoService.getPendingLoans(),
                repaid_loans=InfoService.getRepaidLoans(),
                overdue_loans=InfoService.getOverdueLoans(),
                total_borrowers=InfoService.getTotalBorrowers(),
                total_outstanding=InfoService.getTotalOutstanding())

@app.route("/my-loans", methods=["GET", "POST"])
def loans():
    user = session.get("user")
    if request.method == "GET":
        return render_template("my_loans.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper())
    return render_template("my_loans.html")

@app.route("/admin/loans", methods=["GET", "POST"])
def admin_loans():
    user = session.get("user")
    if request.method == "GET":
        return render_template("admin_loans.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper())
    return render_template("admin_loans.html")

@app.route("/borrowers", methods=["GET", "POST"])
def borrowers():
    user = session.get("user")
    if request.method == "GET":
        return render_template("borrowers.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper())
    return render_template("borrowers.html")

@app.route("/payments", methods=["GET", "POST"])
def payments():
    user = session.get("user")
    if request.method == "GET":
        return render_template("payments.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper())
    return render_template("payments.html")

@app.route("/reports", methods=["GET", "POST"])
def reports():
    user = session.get("user")
    if request.method == "GET":
        return render_template("reports.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper())
    return render_template("reports.html")

@app.route("/profile", methods=["GET", "POST"])
def profile():
    user = session.get("user")
    if request.method == "GET":
        return render_template("profile.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper())
    return render_template("profile.html")

@app.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    if request.method == "GET":
        return render_template("index.html")
    return render_template("index.html")

if __name__ == "__main__":
    app.run()
