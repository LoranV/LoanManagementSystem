from connection.ConnectionUtil import Connection


class infoService:
    def __init__(self):
        pass
    def getTotalLoans(self):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) from loans;")
        totalLoans = cursor.fetchone()[0]
        cursor.close()
        return totalLoans

    def getActiveLoans(self):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) from loans WHERE status = '1';")
        activeLoans = cursor.fetchone()[0]
        cursor.close()
        return activeLoans

    def getTotalLoansById(self, id):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) from loans WHERE customerId = %s;", (id, ))
        activeLoans = cursor.fetchone()[0]
        cursor.close()
        return activeLoans

    def getActiveLoansById(self, id):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) from loans WHERE status = '1' AND customerId = %s;", (id, ))
        activeLoans = cursor.fetchone()[0]
        cursor.close()
        return activeLoans

    def getPendingLoans(self):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) from loans WHERE status = '2';")
        pendingLoans = cursor.fetchone()[0]
        cursor.close()
        return pendingLoans

    def getRepaidLoans(self):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) from loans WHERE status = '3';")
        repairedLoans = cursor.fetchone()[0]
        cursor.close()
        return repairedLoans

    def getOverdueLoans(self):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) from loans WHERE status = '4';")
        overdueLoans = cursor.fetchone()[0]
        cursor.close()
        return overdueLoans

    def getPendingLoansById(self, id):
        connection = Connection.getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM loans WHERE status = '2' AND customerId = %s", (id,))
        pendingLoans = cursor.fetchone()[0]
        cursor.close()
        return pendingLoans

    def getRepaidLoansById(self, id):
        connection = Connection.getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM loans WHERE status = '3' AND customerId = %s", (id,))
        repaidLoans = cursor.fetchone()[0]
        cursor.close()
        return repaidLoans

    def getOverdueLoansById(self, id):
        connection = Connection.getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM loans WHERE status = '4' AND customerId = %s", (id,))
        overdueLoans = cursor.fetchone()[0]
        cursor.close()
        return overdueLoans

    def getTotalBorrowers(self):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) from customer WHERE isAdmin = '0';")
        totalBorrowers = cursor.fetchone()[0]
        cursor.close()
        return totalBorrowers

    def getTotalOutstanding(self):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT SUM(balance) from loans WHERE status = '1';")
        totalOutstanding = cursor.fetchone()[0]
        cursor.close()
        return totalOutstanding

    def getTotalOutstandingById(self, id):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT SUM(balance) from loans WHERE status = '1' AND customerId = %s;", (id, ))
        totalOutstanding = cursor.fetchone()[0]
        cursor.close()
        return totalOutstanding

    def getTotalRepaid(self, id):
        connection = Connection().getConnection()
        cursor = connection.cursor()
        cursor.execute("SELECT SUM(loanAmount) from loans WHERE status = '3' and customerId = %s;", (id, ))
        totalRepaid = cursor.fetchone()[0]
        cursor.close()
        return totalRepaid
