from utils.validators import check_email, check_text


class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, val):
        self._name = check_text(val, "Name")

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, val):
        self._email = check_email(val)

