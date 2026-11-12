import datetime
from decimal import Decimal, InvalidOperation

from flask import session

from dao.LoanDao import LoanDao
from dao.TransactionDao import TransactionDao
from model.Loan import Loan
from model.Transaction import Transaction


class transactionService:
    def __init__(self):
        pass

    def makeTransaction(self, loanId, amount, type):
        user = session.get('user')
        transaction = Transaction(loanId,
                                  user.get('id'),
                                  amount,
                                  type,
                                  datetime.date.today().strftime("%Y-%m-%d"))
        transactionDao = TransactionDao()
        try:
            try:
                amount = Decimal(amount)
            except (InvalidOperation, TypeError, ValueError):
                raise ValueError("Please enter a valid payment amount.")

            loanDao = LoanDao()
            loan = Loan.db_transfer(loanDao.getLoanById(loanId))
            if loan is None or loan.customerId != user.get("id"):
                raise ValueError("Loan not found or unavailable for repayment.")
            if not amount.is_finite() or amount <= 0:
                raise ValueError("Payment amount must be greater than zero.")
            if amount > loan.getBalance():
                raise ValueError("Unable to make a payment. Amount must be less than or equal to the outstanding balance.")

            if transactionDao.addTransaction(transaction):
                balance = loan.getBalance() - amount
                loanDao.updateLoan(loan, "balance", balance)
                if balance == 0:
                    loanDao.updateLoan(loan, "status", 3)
            else:
                raise ValueError("Unable to make a payment")

        except ValueError:
            raise
        except Exception:
            raise ValueError("Unable to make a payment")
