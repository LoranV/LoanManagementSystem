import mysql.connector


class Connection:

    __connection = None

    @staticmethod
    def createConnection():
        try:
            return mysql.connector.connect(
                host="localhost",
                user="root",
                password="123123",
                database="loan_management"
            )
        except mysql.connector.Error as err:
            print(err)
            return None

    @staticmethod
    def getConnection():

        if Connection.__connection is None:
            Connection.__connection = Connection.createConnection()

        return Connection.__connection