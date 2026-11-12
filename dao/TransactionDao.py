import mysql

from connection import ConnectionUtil


class TransactionDao:
    def __init__(self):
        pass

    def addTransaction(self, transaction):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("INSERT INTO transaction (customerId, loanId, amount, transactionType, date) VALUES "
                           "(%s, %s, %s, %s, %s)", (transaction.customerId, transaction.loanId,
                                                transaction.amount, transaction.transactionType, transaction.date))
            print("Transaction added successfully")
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to add transaction {}".format(error))
            return False

    def getTransactionById(self, id):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM transaction WHERE id = %s", (id,))
        print("Transaction with id {} was found".format(id))
        connection.commit()
        cursor.close()
        return cursor.fetchone()

    def getAllTransactions(self):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT t.*, c.name AS borrower_name "
            "FROM `transaction` AS t "
            "LEFT JOIN customer AS c ON c.id = t.customerId"
        )
        transactions = cursor.fetchall()
        cursor.close()
        return transactions

    def getAllTransactionById(self, id):
        connection = ConnectionUtil.Connection.getConnection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM transaction WHERE customerId = %s", (id,))
        transactions = cursor.fetchall()
        connection.commit()
        return transactions

    def updateTransaction(self, loan, key, value):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("UPDATE transaction SET %s = %s WHERE id = %s ", (key, value, transaction.id))
            print("Transaction with id {} was updated".format(loan.id))
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to update loan {}".format(error))
            return False

    def deleteTransaction(self, transaction):
        try:
            connection = ConnectionUtil.Connection.getConnection()
            cursor = connection.cursor()
            cursor.execute("DELETE FROM transaction WHERE id = %s", (transaction.id,))
            print("Transaction with id {} was deleted".format(transaction.id))
            connection.commit()
            cursor.close()
            return True
        except mysql.connector.Error as error:
            print("Unable to delete transaction {}".format(error))
            return False
