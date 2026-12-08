import datetime

from flask import session, request

from dao.LoanDao import LoanDao
from model.Loan import Loan


class LoanService:
    def __init__(self):
        pass

    def applyLoan(self, amount, period, interest):
        user = session.get("user")
        loan = Loan(user.get("id"),
                    amount,
                    interest,
                    period,
                    datetime.date.today().strftime("%Y-%m-%d"),
                    1
                    )
        loanDao = LoanDao()
        try:
            return loanDao.addLoan(loan)
        except:
            raise ValueError("Unable to add loan")