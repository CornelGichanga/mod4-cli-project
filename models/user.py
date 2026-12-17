from models.person import Person


class User(Person):
    next_id = 1
    users = []

    def __init__(self, name, email, user_id=None):
        super().__init__(name, email)
        if user_id is not None:
            self.id = user_id
            if user_id >= User.next_id:
                User.next_id = user_id + 1
        else:
            self.id = User.next_id
            User.next_id += 1

        self.projects = []
        User.users.append(self)

    def add_project(self, project):
        if project not in self.projects:
            self.projects.append(project)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
        }

    @classmethod
    def find_by_name(cls, name):
        for u in cls.users:
            if u.name.lower() == name.lower():
                return u
        return None

    @classmethod
    def reset(cls):
        cls.users = []
        cls.next_id = 1

    def __str__(self):
        return f"#{self.id} {self.name} ({self.email}) - {len(self.projects)} project(s)"
