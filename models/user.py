from models.person import Person


class User(Person):
    """Represents a system user who owns projects."""

    _id_counter = 1
    all_users = []

    def __init__(self, name: str, email: str, user_id: int = None):
        super().__init__(name, email)
        if user_id is not None:
            self.id = user_id
            if user_id >= User._id_counter:
                User._id_counter = user_id + 1
        else:
            self.id = User._id_counter
            User._id_counter += 1

        self.projects = []
        User.all_users.append(self)

    def add_project(self, project):
        """Associate a Project instance with this user."""
        if project not in self.projects:
            self.projects.append(project)

    def to_dict(self) -> dict:
        """Serialize User object to dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
        }

    @classmethod
    def find_by_name(cls, name: str):
        """Find a user by case-insensitive name."""
        for user in cls.all_users:
            if user.name.lower() == name.lower():
                return user
        return None

    @classmethod
    def clear_all(cls):
        """Reset class storage (useful for reloading/testing)."""
        cls.all_users.clear()
        cls._id_counter = 1

    def __str__(self) -> str:
        return f"[{self.id}] {self.name} ({self.email}) - {len(self.projects)} project(s)"
