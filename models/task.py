from utils.validators import check_text


class Task:
    _next_id = 1
    STATUS_OPTIONS = ("Pending", "In Progress", "Completed")

    def __init__(self, title, project_id, assigned_to=None, status="Pending", task_id=None):
        self.title = check_text(title, "Task title")
        self.project_id = project_id
        self.assigned_to = assigned_to if assigned_to else []
        self.status = status

        if task_id is not None:
            self.id = task_id
            if task_id >= Task._next_id:
                Task._next_id = task_id + 1
        else:
            self.id = Task._next_id
            Task._next_id += 1

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, val):
        if val not in self.STATUS_OPTIONS:
            raise ValueError(f"Invalid status '{val}'. Pick from: {', '.join(self.STATUS_OPTIONS)}")
        self._status = val

    def finish(self):
        self.status = "Completed"

    def serialize(self):
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to,
            "status": self.status
        }

    @classmethod
    def from_json(cls, raw):
        return cls(
            title=raw["title"],
            project_id=raw["project_id"],
            assigned_to=raw.get("assigned_to", []),
            status=raw.get("status", "Pending"),
            task_id=raw["id"]
        )

    def __str__(self):
        who = ", ".join(self.assigned_to) if self.assigned_to else "nobody"
        return f"#{self.id} {self.title} [{self.status}] -> {who}"

