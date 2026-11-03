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
        cursor.execute("SELECT SUM(loanAmount) from loans WHERE status = '1';")
        totalOutstanding = cursor.fetchone()[0]
        cursor.close()
        return totalOutstanding

