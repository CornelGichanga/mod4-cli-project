import json
from pathlib import Path

from models.project import Project
from models.task import Task
from models.user import User


class DataStore:
    def __init__(self, db_file="data/db.json"):
        self.path = Path(db_file)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self):
        if not self.path.exists():
            return [], [], []

        try:
            content = self.path.read_text(encoding="utf-8")
            blob = json.loads(content)
        except (json.JSONDecodeError, OSError) as err:
            print(f"[!] Failed to read {self.path}: {err}. Starting fresh.")
            return [], [], []

        users = [User.from_json(u) for u in blob.get("users", [])]
        projects = [Project.from_json(p) for p in blob.get("projects", [])]
        tasks = [Task.from_json(t) for t in blob.get("tasks", [])]

        # wire up relationships in memory
        users_by_id = {u.id: u for u in users}
        projects_by_id = {p.id: p for p in projects}

        for p in projects:
            owner = users_by_id.get(p.owner_id)
            if owner:
                owner.link_project(p)

        for t in tasks:
            proj = projects_by_id.get(t.project_id)
            if proj:
                proj.link_task(t)

        return users, projects, tasks

    def save(self, users, projects, tasks):
        payload = {
            "users": [u.serialize() for u in users],
            "projects": [p.serialize() for p in projects],
            "tasks": [t.serialize() for t in tasks]
        }
        try:
            self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        except OSError as err:
            print(f"[!] Couldn't save changes: {err}")

