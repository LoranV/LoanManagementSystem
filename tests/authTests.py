import unittest

from dao.CustomerDao import CustomerDao
from model.Customer import Customer
from dao.AuthDao import AuthDao

class CustomerTest(unittest.TestCase):
    def setUp(self):
        self.customer = Customer(None,"Test", "test@gmail.com", Customer.hash_Password("123123"), False)
        self.authDao = AuthDao()
        self.customerDao = CustomerDao()

        pass

    def test_registerSuccessful(self):
        self.assertTrue(self.authDao.registration(self.customer))

    def tearDown(self):
        self.customerDao.deleteCustomer(self.customer)

#Should i make new db?