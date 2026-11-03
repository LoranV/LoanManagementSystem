from flask import render_template, app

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
            return render_template(
                "dashboard.html",
                total_loans=InfoService.getTotalLoans(),
                active_loans=InfoService.getActiveLoans(),
                pending_loans=InfoService.getPendingLoans(),
                repaid_loans=InfoService.getRepaidLoans(),
                overdue_loans=InfoService.getOverdueLoans(),
                total_borrowers=InfoService.getTotalBorrowers(),
                total_outstanding=InfoService.getTotalOutstanding()
            )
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
