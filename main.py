import argparse
import logging
import sys
from rich.console import Console
from rich.table import Table
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
console = Console()


def handle_add_user(args):
    if User.find_by_name(args.name):
        console.print(f"[red]Error:[/red] User '{args.name}' already exists.")
        return
    user = User(name=args.name, email=args.email)
    save_data()
    console.print(f"[green]Success:[/green] Created {user}")


def handle_list_users(_args):
    if not User.all_users:
        console.print("[yellow]No users found.[/yellow]")
        return
    table = Table(title="Registered Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="bold")
    table.add_column("Email")
    table.add_column("Projects", justify="right")
    for u in User.all_users:
        table.add_row(str(u.id), u.name, u.email, str(len(u.projects)))
    console.print(table)


def handle_add_project(args):
    user = User.find_by_name(args.user)
    if not user:
        console.print(f"[red]Error:[/red] User '{args.user}' not found.")
        return
    if Project.find_by_title(args.title):
        console.print(f"[red]Error:[/red] Project '{args.title}' already exists.")
        return
    project = Project(
        title=args.title,
        description=args.description,
        due_date=args.due_date,
        owner_id=user.id,
    )
    user.add_project(project)
    save_data()
    console.print(f"[green]Success:[/green] Added project '{project.title}' to {user.name}.")


def handle_list_projects(args):
    if args.user:
        user = User.find_by_name(args.user)
        if not user:
            console.print(f"[red]Error:[/red] User '{args.user}' not found.")
            return
        projects = user.projects
        title = f"Projects for {user.name}"
    else:
        projects = Project.all_projects
        title = "All Projects"

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title=title)
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="bold")
    table.add_column("Description")
    table.add_column("Due Date")
    table.add_column("Tasks", justify="right")

    for p in projects:
        table.add_row(str(p.id), p.title, p.description, p.due_date, str(len(p.tasks)))
    console.print(table)


def handle_add_task(args):
    project = Project.find_by_title(args.project)
    if not project:
        console.print(f"[red]Error:[/red] Project '{args.project}' not found.")
        return

    assignees = []
    if args.assign:
        for username in args.assign:
            if not User.find_by_name(username):
                console.print(f"[red]Error:[/red] Assignee '{username}' does not exist.")
                return
            assignees.append(username)

    task = Task(title=args.title, project_id=project.id, assigned_to=assignees)
    project.add_task(task)
    save_data()
    console.print(f"[green]Success:[/green] Added task '{task.title}' to '{project.title}'.")


def handle_list_tasks(args):
    project = Project.find_by_title(args.project)
    if not project:
        console.print(f"[red]Error:[/red] Project '{args.project}' not found.")
        return
    if not project.tasks:
        console.print(f"[yellow]No tasks found for '{project.title}'.[/yellow]")
        return

    table = Table(title=f"Tasks for {project.title}")
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="bold")
    table.add_column("Status")
    table.add_column("Contributors")

    for t in project.tasks:
        status_style = "green" if t.status == "Completed" else "yellow"
        contributors = ", ".join(t.assigned_to) if t.assigned_to else "None"
        table.add_row(str(t.id), t.title, f"[{status_style}]{t.status}[/{status_style}]", contributors)
    console.print(table)


def handle_complete_task(args):
    task = Task.find_by_id(args.id)
    if not task:
        console.print(f"[red]Error:[/red] Task ID {args.id} not found.")
        return
    task.mark_complete()
    save_data()
    console.print(f"[green]Success:[/green] Marked task [{task.id}] '{task.title}' as Completed.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Multi-User Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add-user
    p_add_user = subparsers.add_parser("add-user", help="Create a new user")
    p_add_user.add_argument("--name", required=True, help="Full name of the user")
    p_add_user.add_argument("--email", required=True, help="Email address of the user")
    p_add_user.set_defaults(func=handle_add_user)

    # list-users
    p_list_users = subparsers.add_parser("list-users", help="List all users")
    p_list_users.set_defaults(func=handle_list_users)

    # add-project
    p_add_proj = subparsers.add_parser("add-project", help="Create a project for a user")
    p_add_proj.add_argument("--user", required=True, help="Owner's name")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.add_argument("--description", default="", help="Project description")
    p_add_proj.add_argument("--due-date", required=True, help="Due date (YYYY-MM-DD)")
    p_add_proj.set_defaults(func=handle_add_project)

    # list-projects
    p_list_proj = subparsers.add_parser("list-projects", help="List all projects or filter by user")
    p_list_proj.add_argument("--user", help="Filter projects by user name")
    p_list_proj.set_defaults(func=handle_list_projects)

    # add-task
    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--project", required=True, help="Project title")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.add_argument("--assign", nargs="*", help="Contributor username(s)")
    p_add_task.set_defaults(func=handle_add_task)

    # list-tasks
    p_list_tasks = subparsers.add_parser("list-tasks", help="List tasks for a project")
    p_list_tasks.add_argument("--project", required=True, help="Project title")
    p_list_tasks.set_defaults(func=handle_list_tasks)

    # complete-task
    p_complete = subparsers.add_parser("complete-task", help="Mark a task as completed")
    p_complete.add_argument("--id", type=int, required=True, help="Task ID")
    p_complete.set_defaults(func=handle_complete_task)

    return parser


def main():
    load_data()
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
    except ValueError as err:
        console.print(f"[red]Validation Error:[/red] {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
