import os

import flask
from flask import Flask, render_template, request, session, redirect

from dao.CustomerDao import CustomerDao
from dao.LoanDao import LoanDao
from dao.TransactionDao import TransactionDao
from model.Customer import Customer
from services.LoanService import LoanService
from services.authService import authService
from services.infoService import infoService
from services.transactionService import transactionService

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
    if user is None:
        return redirect("/login")

    InfoService = infoService()
    isAdmin = bool(user.get("is_admin"))
    customerId = user.get("id")
    name = user.get("name", "")

    return render_template(
        "dashboard.html",
        is_admin=isAdmin,
        user_name=name,
        user_initials="".join(word[0] for word in name.split()).upper(),
        total_loans=InfoService.getTotalLoans() if isAdmin else InfoService.getTotalLoansById(customerId),
        active_loans=InfoService.getActiveLoans() if isAdmin else InfoService.getActiveLoansById(customerId),
        pending_loans=InfoService.getPendingLoans() if isAdmin else InfoService.getPendingLoansById(customerId),
        repaid_loans=InfoService.getRepaidLoans() if isAdmin else InfoService.getRepaidLoansById(customerId),
        overdue_loans=InfoService.getOverdueLoans() if isAdmin else InfoService.getOverdueLoansById(customerId),
        total_borrowers=InfoService.getTotalBorrowers() if isAdmin else 0,
        total_outstanding=InfoService.getTotalOutstanding() if isAdmin else InfoService.getTotalOutstandingById(customerId),
        total_paid=InfoService.getTotalRepaid(customerId) if not isAdmin else 0,
    )

@app.route("/my-loans", methods=["GET", "POST"])
def loans():
    user = session.get("user")
    loanDao = LoanDao()
    loans = loanDao.getAllLoansById((user.get("id")))
    if request.method == "GET":
        return render_template("my_loans.html",
                               is_admin=user.get("is_admin"),
                               user_name=user.get('name'),
                               user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper(),
                               loans = loans)
    if request.method == "POST":
        amount = request.form.get("loanAmount")
        period = request.form.get("period")
        interest = request.form.get("interest")
        loanService = LoanService()
        if loanService.applyLoan(amount, period, interest):
            flask.flash("Loan applied", "success")
        return redirect("/my-loans")
    return render_template("my_loans.html", loans = loans)

@app.route("/admin/loans", methods=["GET", "POST"])
def admin_loans():
    user = session.get("user")
    loanDao = LoanDao()
    if request.method == "GET":
        return render_template("admin_loans.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper(),
                loans=loanDao.getAllLoans())
    return render_template("admin_loans.html")

@app.route("/borrowers", methods=["GET", "POST"])
def borrowers():
    user = session.get("user")
    customerDao = CustomerDao()
    if request.method == "GET":
        return render_template("borrowers.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper(),
                borrowers=customerDao.getAllCustomers())
    return render_template("borrowers.html")

@app.route("/payments", methods=["GET", "POST"])
def payments():
    user = session.get("user")
    loanDao = LoanDao()
    transactionDao = TransactionDao()
    if request.method == "GET":
        return render_template("payments.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper(),
                payable_loans=loanDao.getAllActiveLoansById(user.get("id")),
                payments=transactionDao.getAllTransactions() if user.get("is_admin") else transactionDao.getAllTransactionById(user.get("id")),)

    return render_template("payments.html")

@app.route("/payments/close", methods=["POST"])
def payment_close():
    loanId = request.form.get("loanId")
    paymentMethod = request.form.get("paymentMethod")
    if paymentMethod == "card":
        type = 1
    elif paymentMethod == "cash":
        type = 2
    loanDao = LoanDao()
    loan = loanDao.getLoanById(loanId)
    TransactionService = transactionService()
    TransactionService.makeTransaction(loanId, loan["balance"], type)
    return redirect("/payments")

@app.route("/payments/make", methods=["POST"])
def payment_make():
    user = session.get("user")
    if user is None:
        return redirect("/login")

    loanId = request.form.get("loanId")
    amount = request.form.get("amount")
    paymentMethod = request.form.get("paymentMethod")
    if paymentMethod == "card":
        type = 1
    elif paymentMethod == "cash":
        type = 2
    TransactionService = transactionService()
    try:
        if paymentMethod not in {"card", "cash"}:
            raise ValueError("Please select a payment method.")
        TransactionService.makeTransaction(loanId, amount, type)
    except ValueError as error:
        loanDao = LoanDao()
        transactionDao = TransactionDao()
        return render_template(
            "payments.html",
            error=str(error),
            is_admin=user.get("is_admin"),
            user_name=user.get("name"),
            user_initials="".join(word[0] for word in user.get("name", "").split()).upper(),
            payable_loans=loanDao.getAllActiveLoansById(user.get("id")),
            payments=transactionDao.getAllTransactions() if user.get("is_admin") else transactionDao.getAllTransactionById(user.get("id"))
        ), 400
    return redirect("/payments")
@app.route("/profile", methods=["GET", "POST"])
def profile():
    user = session.get("user")
    if request.method == "GET":
        return render_template("profile.html",
                is_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper())
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        customerDao = CustomerDao()
        customerDao.updateCustomer(user.get("id"), "name", name)
        customerDao.updateCustomer(user.get("id"), "email", email)
        user.update({"name": name, "email": email})
        return render_template("profile.html",
                s_admin=user.get("is_admin"),
                user_name=user.get('name'),
                user_initials="".join(word[0] for word in user.get("user_name").__str__().split()).upper())
    return render_template("profile.html")

@app.route("/profile/password", methods=["POST"])
def profile_password():
    user = session.get("user")
    if request.method == "POST":
        current_password = request.form.get("current_password")
        new_password = request.form.get("new_password")
        confirm_password = request.form.get("confirm_password")
        print(current_password, new_password, confirm_password)
        if new_password == confirm_password:
            customerDao = CustomerDao()
            if customerDao.getCustomerById(user.get("id")).getPassword() == Customer.hash_Password(current_password):
                customerDao.updateCustomer(user.get("id"), "password", Customer.hash_Password(new_password))
    return redirect("/profile")

@app.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    if request.method == "GET":
        return render_template("index.html")
    return render_template("index.html")

if __name__ == "__main__":
    app.run()
