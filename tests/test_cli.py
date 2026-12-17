from unittest.mock import patch
from models.user import User
from models.project import Project
from main import build_parser


def test_cli_add_user_and_project():
    User.clear_all()
    Project.clear_all()
    parser = build_parser()

    with patch("main.save_data"):
        args_user = parser.parse_args(["add-user", "--name", "Sam", "--email", "sam@dev.io"])
        args_user.func(args_user)
        assert User.find_by_name("Sam") is not None

        args_proj = parser.parse_args([
            "add-project",
            "--user", "Sam",
            "--title", "API Service",
            "--due-date", "2026-11-15"
        ])
        args_proj.func(args_proj)
        assert Project.find_by_title("API Service") is not None
