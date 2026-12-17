class Task:
    STATUSES = ("Pending", "In Progress", "Completed")
    next_id = 1
    tasks = []

    def __init__(self, title, project_id, assigned_to=None, status="Pending", task_id=None):
        if task_id is not None:
            self.id = task_id
            if task_id >= Task.next_id:
                Task.next_id = task_id + 1
        else:
            self.id = Task.next_id
            Task.next_id += 1

        self.title = title
        self.project_id = project_id
        self.assigned_to = assigned_to if assigned_to else []
        self.status = status
        Task.tasks.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, val):
        if not val or not val.strip():
            raise ValueError("Task title can't be blank.")
        self._title = val.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, val):
        if val not in self.STATUSES:
            raise ValueError(f"Invalid status '{val}'. Pick from: {', '.join(self.STATUSES)}")
        self._status = val

    def complete(self):
        self.status = "Completed"

    def assign(self, username):
        if username not in self.assigned_to:
            self.assigned_to.append(username)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to,
        }

    @classmethod
    def find_by_id(cls, task_id):
        for t in cls.tasks:
            if t.id == task_id:
                return t
        return None

    @classmethod
    def reset(cls):
        cls.tasks = []
        cls.next_id = 1

    def __str__(self):
        who = ", ".join(self.assigned_to) if self.assigned_to else "Nobody"
        return f"#{self.id} {self.title} [{self.status}] -> {who}"
