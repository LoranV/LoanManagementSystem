class Transaction():
    def __init__(self, loanId, customerId, amount, transactionType, date):
        self.id = None
        self.customerId = customerId
        self.loanId = loanId
        self.amount = amount
        self.transactionType = transactionType
        self.date = date

    def setLoanId(self, loanId):
        self.loanId = loanId

    def getLoanId(self):
        return self.loanId

    def setAmount(self, amount):
        self.amount = amount

    def getAmount(self):
        return self.amount

    def setTransactionType(self, transactionType):
        self.transactionType = transactionType

    def getTransactionType(self):
        return self.transactionType

    def setDate(self, date):
        self.date = date

    def getDate(self):
        return self.date