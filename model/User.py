class User:
    def __init__(self, id, name, email, password):
        self.id = id
        self.name = name
        self.email = email
        self.__password = password
        self.isAdmin = False

    def setName(self, name):
        self.name = name

    def getName(self):
        return self.name

    def setEmail(self, email):
        self.email = email

    def getEmail(self):
        return self.email

    def setPassword(self, __password):
        self.__password = __password

    def getPassword(self):
        return self.__password

    def setAdmin(self, isAdmin):
        self.isAdmin = isAdmin

    def getAdmin(self):
        return self.isAdmin
    