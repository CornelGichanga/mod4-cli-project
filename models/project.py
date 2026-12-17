from utils.validators import validate_date


class Project:
    """Represents a project belonging to a User and containing Tasks."""

    _id_counter = 1
    all_projects = []

    def __init__(self, title: str, description: str, due_date: str, owner_id: int, project_id: int = None):
        if project_id is not None:
            self.id = project_id
            if project_id >= Project._id_counter:
                Project._id_counter = project_id + 1
        else:
            self.id = Project._id_counter
            Project._id_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner_id = owner_id
        self.tasks = []
        Project.all_projects.append(self)

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str):
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    @property
    def due_date(self) -> str:
        return self._due_date

    @due_date.setter
    def due_date(self, value: str):
        self._due_date = validate_date(value)

    def add_task(self, task):
        """Attach a Task instance to this project."""
        if task not in self.tasks:
            self.tasks.append(task)

    def to_dict(self) -> dict:
        """Serialize Project object to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_id": self.owner_id,
        }

    @classmethod
    def find_by_title(cls, title: str):
        """Find a project by case-insensitive title."""
        for project in cls.all_projects:
            if project.title.lower() == title.lower():
                return project
        return None

    @classmethod
    def clear_all(cls):
        """Reset class storage."""
        cls.all_projects.clear()
        cls._id_counter = 1

    def __str__(self) -> str:
        return f"[{self.id}] {self.title} (Due: {self.due_date}) - {len(self.tasks)} task(s)"
