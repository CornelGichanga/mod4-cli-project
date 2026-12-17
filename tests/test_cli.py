import pytest

from main import main
from models.project import Project
from models.task import Task
from models.user import User
from utils.storage import DataStore


@pytest.fixture(autouse=True)
def clear_counters():
    User._next_id = 1
    Project._next_id = 1
    Task._next_id = 1

def test_cli_commands(tmp_path, capsys):
    db_file = str(tmp_path / "test.json")

    main(["add-user", "--name", "Mercy", "--email", "mercy@work.org"], db_file=db_file)
    main(["add-project", "--user", "Mercy", "--title", "Website Redesign", "--due", "2026-12-25"], db_file=db_file)
    main(["add-task", "--project", "Website Redesign", "--title", "Fix navbar", "--contributors", "Mercy"], db_file=db_file)
    main(["complete-task", "--id", "1"], db_file=db_file)

    output = capsys.readouterr().out
    assert "Added user" in output
    assert "Created project for Mercy" in output
    assert "Marked done" in output

    # verify it actually wrote to disk
    _, projects, tasks = DataStore(db_file).load()
    assert len(projects) == 1
    assert tasks[0].status == "Completed"

def test_unknown_user_warning(tmp_path, capsys):
    db_file = str(tmp_path / "empty.json")
    main(["add-project", "--user", "Nobody", "--title", "Test", "--due", "2026-12-25"], db_file=db_file)

    output = capsys.readouterr().out
    assert "No user named 'Nobody'" in output
