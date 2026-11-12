class Loan():
    def __init__(self, customerId, loanAmount, interest, period, startDate, status):
        self.id = None
        self.customerId = customerId
        self.loanAmount = loanAmount
        self.balance = loanAmount
        self.interest = interest
        self.period = period
        self.startDate = startDate
        self.status = status

    @staticmethod
    def db_transfer(row):
        if row is None:
            return None

        loan = Loan(
            row["customerId"],
            row["loanAmount"],
            row["interest"],
            row["period"],
            row["startDate"],
            row["status"]
        )
        loan.id = row["id"]
        loan.balance = row["balance"]
        return loan

    def setCustomerId(self, customerId):
        self.customerId = customerId

    def getCustomerId(self):
        return self.customerId

    def setLoanAmount(self, loanAmount):
        self.loanAmount = loanAmount

    def getLoanAmount(self):
        return self.loanAmount

    def setBalance(self, balance):
        self.balance = balance

    def getBalance(self):
        return self.balance

    def setInterest(self, interest):
        self.interest = interest

    def getInterest(self):
        return self.interest

    def setPeriod(self, period):
        self.period = period

    def getPeriod(self):
        return self.period

    def setStartDate(self, startDate):
        self.startDate = startDate

    def getStartDate(self):
        return self.startDate

    def setStatus(self, status):
        self.status = status

    def getStatus(self):
        return self.status
