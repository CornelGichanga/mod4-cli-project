from utils.validators import check_text, parse_due_date


class Project:
    _next_id = 1

    def __init__(self, title, description, due_date, owner_id, project_id=None):
        self.title = check_text(title, "Project title")
        self.description = description.strip() if description else ""
        self.due_date = due_date
        self.owner_id = owner_id
        self.tasks = []

        if project_id is not None:
            self.id = project_id
            if project_id >= Project._next_id:
                Project._next_id = project_id + 1
        else:
            self.id = Project._next_id
            Project._next_id += 1

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, val):
        self._due_date = parse_due_date(val)

    def link_task(self, task):
        if task not in self.tasks:
            self.tasks.append(task)

    def serialize(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_id": self.owner_id
        }

    @classmethod
    def from_json(cls, raw):
        return cls(
            title=raw["title"],
            description=raw.get("description", ""),
            due_date=raw["due_date"],
            owner_id=raw["owner_id"],
            project_id=raw["id"]
        )

    def __str__(self):
        return f"#{self.id} {self.title} (due {self.due_date})"

