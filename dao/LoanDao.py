import mysql

from connection import ConnectionUtil


class LoanDao:
    def __init__(self):
        pass

    def addLoan(self, loan):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("INSERT INTO loans (customerId, loanAmount, interest, perios, startDate, status) VALUES "
                           "(%s, %s, %s, %s)", (loan.customerId, loan.loanAmount, loan.interest,
                                                loan.perios, loan.startDate, loan.status))
            print("Loan added successfully")
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to add loan {}".format(error))
            return False

    def getLoanById(self, id):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM loans WHERE id = %s", (id,))
        print("Loan with id {} was found".format(id))
        connection.commit()
        cursor.close()
        return cursor.fetchone()

    def getAllLoans(self):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM loans")
        loans = cursor.fetchall()
        connection.commit()
        return loans

    def updateLoan(self, loan, key, value):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("UPDATE loans SET %s = %s WHERE id = %s ", (key, value, loan.id))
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