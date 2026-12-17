class Task:
    """Represents an actionable task within a project."""

    VALID_STATUSES = ("Pending", "In Progress", "Completed")
    _id_counter = 1
    all_tasks = []

    def __init__(self, title: str, project_id: int, assigned_to: list = None, status: str = "Pending", task_id: int = None):
        if task_id is not None:
            self.id = task_id
            if task_id >= Task._id_counter:
                Task._id_counter = task_id + 1
        else:
            self.id = Task._id_counter
            Task._id_counter += 1

        self.title = title
        self.project_id = project_id
        self.assigned_to = assigned_to if assigned_to is not None else []
        self.status = status
        Task.all_tasks.append(self)

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str):
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str):
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}.")
        self._status = value

    def mark_complete(self):
        """Update task status to Completed."""
        self.status = "Completed"

    def assign_contributor(self, username: str):
        """Add a contributor to this task (many-to-many support)."""
        if username not in self.assigned_to:
            self.assigned_to.append(username)

    def to_dict(self) -> dict:
        """Serialize Task object to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to,
        }

    @classmethod
    def find_by_id(cls, task_id: int):
        """Find a task by its numeric ID."""
        for task in cls.all_tasks:
            if task.id == task_id:
                return task
        return None

    @classmethod
    def clear_all(cls):
        """Reset class storage."""
        cls.all_tasks.clear()
        cls._id_counter = 1

    def __str__(self) -> str:
        assignees = ", ".join(self.assigned_to) if self.assigned_to else "Unassigned"
        return f"[{self.id}] {self.title} [{self.status}] (Assigned: {assignees})"
