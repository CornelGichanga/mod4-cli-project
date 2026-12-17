from models.person import Person


class User(Person):
    _next_id = 1

    def __init__(self, name, email, user_id=None):
        super().__init__(name, email)
        if user_id is not None:
            self.id = user_id
            if user_id >= User._next_id:
                User._next_id = user_id + 1
        else:
            self.id = User._next_id
            User._next_id += 1

        self.projects = []

    def link_project(self, project):
        if project not in self.projects:
            self.projects.append(project)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_json(cls, raw):
        return cls(name=raw["name"], email=raw["email"], user_id=raw["id"])

    def __str__(self):
        return f"#{self.id} {self.name} <{self.email}>"

