from dao.CustomerDao import CustomerDao

class AuthDao:
    def __init__(self):
        pass

    def login(self, email, password):
        customerDao = CustomerDao()
        customer = customerDao.getCustomerByEmail(email)
        if customer is not None and customer.getPassword() == password:
            return True
        else:
            return False

    def registration(self, customer):
        customerDao = CustomerDao()
        if customerDao.addCustomer(customer):
            return True
        else:
            return False

