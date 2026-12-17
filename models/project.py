from utils.validators import check_date


class Project:
    next_id = 1
    projects = []

    def __init__(self, title, description, due_date, owner_id, project_id=None):
        if project_id is not None:
            self.id = project_id
            if project_id >= Project.next_id:
                Project.next_id = project_id + 1
        else:
            self.id = Project.next_id
            Project.next_id += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner_id = owner_id
        self.tasks = []
        Project.projects.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, val):
        if not val or not val.strip():
            raise ValueError("Project needs a title.")
        self._title = val.strip()

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, val):
        self._due_date = check_date(val)

    def add_task(self, task):
        if task not in self.tasks:
            self.tasks.append(task)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_id": self.owner_id,
        }

    @classmethod
    def find_by_title(cls, title):
        for p in cls.projects:
            if p.title.lower() == title.lower():
                return p
        return None

    @classmethod
    def reset(cls):
        cls.projects = []
        cls.next_id = 1

    def __str__(self):
        return f"#{self.id} {self.title} (Due {self.due_date}) - {len(self.tasks)} task(s)"
