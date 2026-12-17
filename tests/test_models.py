import pytest
from models.user import User
from models.project import Project
from models.task import Task

@pytest.fixture(autouse=True)
def reset_ids():
    # reset counters so test order doesn't mess up IDs
    User._next_id = 1
    Project._next_id = 1
    Task._next_id = 1

def test_user_validation():
    u = User("Brian", "Brian.K@Example.com")
    assert u.id == 1
    assert u.email == "brian.k@example.com"

    with pytest.raises(ValueError):
        User("", "test@test.com")

    with pytest.raises(ValueError):
        User("Brian", "bademail.com")

def test_project_and_dates():
    p = Project("Backend API", "REST endpoints", "Oct 15 2026", owner_id=1)
    assert p.due_date == "2026-10-15"

    with pytest.raises(ValueError):
        Project("Broken", "", "yesterday-ish", owner_id=1)

def test_linking_and_task_status():
    u = User("Faith", "faith@dev.co")
    p = Project("CLI App", "Finish lab", "2026-12-20", owner_id=u.id)
    t = Task("Write unit tests", p.id, assigned_to=["Faith", "Kevin"])

    u.link_project(p)
    u.link_project(p)  # shouldn't add duplicates
    assert len(u.projects) == 1

    p.link_task(t)
    assert len(p.tasks) == 1
    assert t.status == "Pending"

    t.finish()
    assert t.status == "Completed"

    with pytest.raises(ValueError):
        t.status = "Done"
