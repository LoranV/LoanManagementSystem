from flask import session

from dao.CustomerDao import CustomerDao

class AuthDao:
    def __init__(self):
        pass

    def login(self, email, password):
        customerDao = CustomerDao()
        customer = customerDao.getCustomerByEmail(email)
        if customer is not None and customer.getPassword() == password:
            session["user"] = {
                "id": customer.id,
                "name" : customer.name,
                "is_admin": customer.isAdmin
            }
            return True
        else:
            return False

    def registration(self, customer):
        customerDao = CustomerDao()
        if customerDao.addCustomer(customer):
            return True
        else:
            return False

