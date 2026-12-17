import argparse

from rich.console import Console
from rich.table import Table

from models.project import Project
from models.task import Task
from models.user import User
from utils.storage import DataStore

console = Console()

def find_by_name(items, attr, target):
    target_lower = target.strip().lower()
    for item in items:
        if getattr(item, attr).lower() == target_lower:
            return item
    return None

def handle_add_user(args, store, users, projects, tasks):
    if find_by_name(users, "name", args.name):
        console.print(f"[yellow]User '{args.name}' already exists.[/yellow]")
        return
    new_user = User(args.name, args.email)
    users.append(new_user)
    store.save(users, projects, tasks)
    console.print(f"[green]Added user:[/green] {new_user}")

def handle_list_users(users):
    if not users:
        console.print("[dim]No users found yet.[/dim]")
        return
    table = Table(title="Team Members")
    table.add_column("ID", style="cyan")
    table.add_column("Name")
    table.add_column("Email")
    table.add_column("Projects", justify="right")
    for u in users:
        table.add_row(str(u.id), u.name, u.email, str(len(u.projects)))
    console.print(table)

def handle_add_project(args, store, users, projects, tasks):
    owner = find_by_name(users, "name", args.user)
    if not owner:
        console.print(f"[red]No user named '{args.user}'. Create the user first.[/red]")
        return
    proj = Project(args.title, args.desc, args.due, owner.id)
    owner.link_project(proj)
    projects.append(proj)
    store.save(users, projects, tasks)
    console.print(f"[green]Created project for {owner.name}:[/green] {proj}")

def handle_list_projects(args, users, projects):
    target_list = projects
    heading = "All Projects"

    if args.user:
        owner = find_by_name(users, "name", args.user)
        if not owner:
            console.print(f"[red]User '{args.user}' doesn't exist.[/red]")
            return
        target_list = owner.projects
        heading = f"Projects for {owner.name}"

    if not target_list:
        console.print("[dim]Nothing to show here.[/dim]")
        return

    table = Table(title=heading)
    table.add_column("ID", style="cyan")
    table.add_column("Title")
    table.add_column("Due Date")
    table.add_column("Tasks", justify="right")
    for p in target_list:
        table.add_row(str(p.id), p.title, p.due_date, str(len(p.tasks)))
    console.print(table)

def handle_add_task(args, store, users, projects, tasks):
    proj = find_by_name(projects, "title", args.project)
    if not proj:
        console.print(f"[red]Couldn't find project '{args.project}'.[/red]")
        return
    task = Task(args.title, proj.id, assigned_to=args.contributors)
    proj.link_task(task)
    tasks.append(task)
    store.save(users, projects, tasks)
    console.print(f"[green]Task added:[/green] {task}")

def handle_complete_task(args, store, users, projects, tasks):
    task = next((t for t in tasks if t.id == args.id), None)
    if not task:
        console.print(f"[red]No task with ID #{args.id}.[/red]")
        return
    task.finish()
    store.save(users, projects, tasks)
    console.print(f"[green]Marked done:[/green] {task}")

def handle_list_tasks(args, projects):
    proj = find_by_name(projects, "title", args.project)
    if not proj:
        console.print(f"[red]Couldn't find project '{args.project}'.[/red]")
        return
    if not proj.tasks:
        console.print(f"[dim]No tasks under '{proj.title}' yet.[/dim]")
        return

    table = Table(title=f"Tasks — {proj.title}")
    table.add_column("ID", style="cyan")
    table.add_column("Task")
    table.add_column("Status")
    table.add_column("Assigned To")
    for t in proj.tasks:
        assignees = ", ".join(t.assigned_to) if t.assigned_to else "-"
        table.add_row(str(t.id), t.title, t.status, assignees)
    console.print(table)

def get_parser():
    parser = argparse.ArgumentParser(prog="tracker", description="CLI Project & Task Tracker")
    sub = parser.add_subparsers(dest="cmd", required=True)

    u_add = sub.add_parser("add-user", help="Register a new user")
    u_add.add_argument("--name", required=True)
    u_add.add_argument("--email", required=True)

    sub.add_parser("list-users", help="Show all users")

    p_add = sub.add_parser("add-project", help="Create a project under a user")
    p_add.add_argument("--user", required=True)
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--desc", default="")
    p_add.add_argument("--due", required=True)

    p_list = sub.add_parser("list-projects", help="Show projects")
    p_list.add_argument("--user", help="Filter by owner name")

    t_add = sub.add_parser("add-task", help="Add a task to a project")
    t_add.add_argument("--project", required=True)
    t_add.add_argument("--title", required=True)
    t_add.add_argument("--contributors", nargs="*", default=[])

    t_done = sub.add_parser("complete-task", help="Mark a task completed")
    t_done.add_argument("--id", type=int, required=True)

    t_list = sub.add_parser("list-tasks", help="View tasks in a project")
    t_list.add_argument("--project", required=True)

    return parser

def main(argv=None, db_file="data/db.json"):
    parser = get_parser()
    args = parser.parse_args(argv)
    store = DataStore(db_file)
    users, projects, tasks = store.load()

    try:
        if args.cmd == "add-user":
            handle_add_user(args, store, users, projects, tasks)
        elif args.cmd == "list-users":
            handle_list_users(users)
        elif args.cmd == "add-project":
            handle_add_project(args, store, users, projects, tasks)
        elif args.cmd == "list-projects":
            handle_list_projects(args, users, projects)
        elif args.cmd == "add-task":
            handle_add_task(args, store, users, projects, tasks)
        elif args.cmd == "complete-task":
            handle_complete_task(args, store, users, projects, tasks)
        elif args.cmd == "list-tasks":
            handle_list_tasks(args, projects)
    except ValueError as err:
        console.print(f"[red]Error:[/red] {err}")

if __name__ == "__main__":
    main()

