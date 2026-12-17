import json
import logging
import os
from models.user import User
from models.project import Project
from models.task import Task

logger = logging.getLogger(__name__)
DEFAULT_DB_PATH = os.path.join("data", "db.json")


def save_data(filepath: str = DEFAULT_DB_PATH):
    """Serialize all users, projects, and tasks to a JSON file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    payload = {
        "users": [u.to_dict() for u in User.all_users],
        "projects": [p.to_dict() for p in Project.all_projects],
        "tasks": [t.to_dict() for t in Task.all_tasks],
    }
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=4)
        logger.debug("Data successfully saved to %s", filepath)
    except OSError as e:
        logger.error("Failed to write data to %s: %s", filepath, e)
        raise


def load_data(filepath: str = DEFAULT_DB_PATH):
    """Load data from JSON and rebuild object relationships."""
    User.clear_all()
    Project.clear_all()
    Task.clear_all()

    if not os.path.exists(filepath):
        logger.info("No existing database found at %s. Starting fresh.", filepath)
        return

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        logger.warning("Corrupted or unreadable JSON at %s (%s). Starting fresh.", filepath, e)
        return

    user_map = {}
    for u_data in data.get("users", []):
        user = User(name=u_data["name"], email=u_data["email"], user_id=u_data["id"])
        user_map[user.id] = user

    project_map = {}
    for p_data in data.get("projects", []):
        project = Project(
            title=p_data["title"],
            description=p_data.get("description", ""),
            due_date=p_data["due_date"],
            owner_id=p_data["owner_id"],
            project_id=p_data["id"],
        )
        project_map[project.id] = project
        if project.owner_id in user_map:
            user_map[project.owner_id].add_project(project)

    for t_data in data.get("tasks", []):
        task = Task(
            title=t_data["title"],
            project_id=t_data["project_id"],
            assigned_to=t_data.get("assigned_to", []),
            status=t_data.get("status", "Pending"),
            task_id=t_data["id"],
        )
        if task.project_id in project_map:
            project_map[task.project_id].add_task(task)
