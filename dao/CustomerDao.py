import mysql

from connection import ConnectionUtil
from model.Customer import Customer


class CustomerDao:
    def __init__(self):
        pass

    def addCustomer(self, customer):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("INSERT INTO customer (name, email, password, isAdmin) VALUES "
                           "(%s, %s, %s, %s)", (customer.getName(), customer.getEmail(), customer.getPassword(), customer.isAdmin))
            print("Customer added successfully")
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to add customer {}".format(error))
            return False

    def getCustomerByEmail(self, email):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM customer WHERE email = %s", (email,))
        print("Customer with email {} was found".format(email))
        customer = cursor.fetchone()
        cursor.close()
        return Customer.db_transfer(customer)

    def getCustomerById(self, id):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM customer WHERE id = %s", (id,))
        print("Customer with id {} was found".format(id))
        customer = cursor.fetchone()
        cursor.close()
        return Customer.db_transfer(customer)

    def getAllCustomers(self):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT c.id, c.name, c.email, "
            "COUNT(l.id) AS loan_count, "
            "COALESCE(SUM(l.balance), 0) AS outstanding "
            "FROM customer AS c "
            "LEFT JOIN loans AS l ON l.customerId = c.id "
            "WHERE c.isAdmin = 0 "
            "GROUP BY c.id, c.name, c.email"
        )
        customers = cursor.fetchall()
        cursor.close()
        return customers

    def updateCustomer(self, customerId, key, value):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute(f"UPDATE customer SET {key} = %s WHERE id = %s ", (value, customerId))
            print("Customer with id {} was updated".format(customerId))
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to update customer {}".format(error))
            return False

    def deleteCustomer(self, customer):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("DELETE FROM customer WHERE email = %s", (customer.getEmail(),))
            print("Customer with email {} was deleted".format(customer.getEmail()))
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to delete customer {}".format(error))
            return False
