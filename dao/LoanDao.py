import mysql

from connection import ConnectionUtil


class LoanDao:
    def __init__(self):
        pass

    def addLoan(self, loan):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("INSERT INTO loans (customerId, loanAmount, balance, interest, period, startDate, status) VALUES "
                           "(%s, %s, %s, %s, %s, %s, %s)", (loan.customerId, loan.loanAmount, loan.balance,
                                                        loan.interest, loan.period, loan.startDate, loan.status))
            print("Loan added successfully")
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to add loan {}".format(error))
            return False

    def getLoanById(self, id):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM loans WHERE id = %s", (id,))
        print("Loan with id {} was found".format(id))
        loan = cursor.fetchone()
        connection.commit()
        cursor.close()
        return loan

    def getAllLoans(self):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT loans.*, customer.name AS borrower_name "
            "FROM loans "
            "LEFT JOIN customer ON customer.id = loans.customerId"
        )
        loans = cursor.fetchall()
        cursor.close()
        return loans

    def getAllLoansById(self, id):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM loans WHERE customerId = %s", (id,))
        loans = cursor.fetchall()
        cursor.close()
        print(loans)
        return loans

    def getAllActiveLoansById(self, id):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM loans WHERE customerId = %s AND status = 1", (id,))
        loans = cursor.fetchall()
        cursor.close()
        print(loans)
        return loans

    def updateLoan(self, loan, key, value):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute(f"UPDATE loans SET {key} = %s WHERE id = %s ", (value, loan.id))
            print("Loan with id {} was updated".format(loan.id))
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to update loan {}".format(error))
            return False

    def deleteLoan(self, loan):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("DELETE FROM loans WHERE id = %s", (loan.id,))
            print("Loan with id {} was deleted".format(loan.id))
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to delete loan {}".format(error))
            return False
