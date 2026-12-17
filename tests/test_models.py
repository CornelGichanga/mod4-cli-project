import pytest
from models.user import User
from models.project import Project
from models.task import Task


@pytest.fixture(autouse=True)
def reset_state():
    User.clear_all()
    Project.clear_all()
    Task.clear_all()


def test_user_creation_and_validation():
    user = User("Alex", "alex@example.com")
    assert user.id == 1
    assert user.email == "alex@example.com"

    with pytest.raises(ValueError):
        User("BadEmail", "invalid-email")


def test_user_project_task_relationships():
    user = User("Alex", "alex@example.com")
    project = Project("CLI Tool", "Build CLI", "2026-12-31", owner_id=user.id)
    user.add_project(project)

    task = Task("Write tests", project_id=project.id, assigned_to=["Alex"])
    project.add_task(task)

    assert len(user.projects) == 1
    assert user.projects[0].title == "CLI Tool"
    assert len(project.tasks) == 1
    assert project.tasks[0].status == "Pending"

    task.mark_complete()
    assert task.status == "Completed"
