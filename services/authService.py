from flask import render_template, app, session, redirect, url_for

from dao.CustomerDao import CustomerDao
from dao.AuthDao import AuthDao
from model.Customer import Customer
from services.infoService import infoService


class authService:
    def __init__(self):
        pass
    def login(self, email, password):
        authDao = AuthDao()
        InfoService = infoService()
        if not email or not password:
            print("Email and password are required")
            raise ValueError("Email and password are required")
        if authDao.login(email, Customer.hash_Password(password)):
            user = session.get("user")
            print(user)
            print(user.get("name"))
            print(user.get("is_admin"))
            return redirect("/dashboard")
        else:
            print("Email or password is invalid")
            raise ValueError("Invalid email or password")

    def registration(self, name, email, password):
        customerDao = CustomerDao()
        customer = Customer(None, name, email, Customer.hash_Password(password), False)
        if customerDao.addCustomer(customer):
            return render_template("index.html")
        else:
            print("Cannot register a customer")
            raise ValueError("Cannot register a customer")
