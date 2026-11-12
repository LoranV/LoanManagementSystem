import hashlib

from model.User import User


class Customer(User):
    def __init__(self, id, name, email, password, isAdmin):
        super().__init__(id, name, email, password)
        self.isAdmin = isAdmin

    @staticmethod
    def hash_Password(value):
        return hashlib.sha256(value.encode()).hexdigest()

    @classmethod
    def db_transfer(cls, row):
        if row is None:
            return None

        if isinstance(row, dict):
            return cls(
                row["id"],
                row["name"],
                row["email"],
                row["password"],
                row["isAdmin"]
            )

        return cls(row[0], row[1], row[2], row[3], row[4])
