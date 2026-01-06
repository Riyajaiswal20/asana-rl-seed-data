from pathlib import Path
from utils.db import get_db_connection
from generators.organizations import generate_organization
from generators.teams import generate_teams
from generators.users import generate_users
from generators.team_memberships import generate_team_memberships
from generators.projects import generate_projects
from generators.sections import generate_sections
from generators.tasks import generate_tasks
from generators.comments import generate_comments
from generators.tags import generate_tags
from generators.task_tags import generate_task_tags
from generators.custom_fields import (
    generate_custom_field_definitions,
    generate_custom_field_values

)
from generators.attachments import generate_attachments










BASE_DIR = Path(__file__).resolve().parent.parent
SCHEMA_PATH = BASE_DIR / "schema" / "schema.sql"
DB_PATH = BASE_DIR / "output" / "asana_simulation.sqlite"


def create_database():
    # create connection
    conn = get_db_connection(str(DB_PATH))

    # drop existing tables (safe re-run)
    conn.executescript("""
    PRAGMA foreign_keys = OFF;
                       

    DROP TABLE IF EXISTS attachments;

    DROP TABLE IF EXISTS task_tags;
    DROP TABLE IF EXISTS tags;
    DROP TABLE IF EXISTS custom_field_values;
    DROP TABLE IF EXISTS custom_field_definitions;
    DROP TABLE IF EXISTS comments;
    DROP TABLE IF EXISTS tasks;
    DROP TABLE IF EXISTS sections;
    DROP TABLE IF EXISTS projects;
    DROP TABLE IF EXISTS team_memberships;
    DROP TABLE IF EXISTS users;
    DROP TABLE IF EXISTS teams;
    DROP TABLE IF EXISTS organizations;

    PRAGMA foreign_keys = ON;
    """)

    # create tables
    with open(SCHEMA_PATH, "r") as f:
        schema_sql = f.read()
    conn.executescript(schema_sql)

    # insert organization
    org = generate_organization()
    conn.execute(
        """
        INSERT INTO organizations (organization_id, name, created_at)
        VALUES (?, ?, ?)
        """,
        (org["organization_id"], org["name"], org["created_at"])
    )

    # insert teams
    teams = generate_teams(org["organization_id"])
    for team in teams:
        conn.execute(
            """
            INSERT INTO teams (team_id, organization_id, name, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                team["team_id"],
                team["organization_id"],
                team["name"],
                team["created_at"]
            )
        )
    # insert users
    users = generate_users(org["organization_id"], num_users=200)
    for user in users:
        conn.execute(
            """
            INSERT INTO users (user_id, organization_id, full_name, email, role, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                user["user_id"],
                user["organization_id"],
                user["full_name"],
                user["email"],
                user["role"],
                user["created_at"]
            )
        )
    # insert team memberships
    memberships = generate_team_memberships(users, teams)
    for m in memberships:
        conn.execute(
            """
            INSERT INTO team_memberships (team_membership_id, team_id, user_id, joined_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                m["team_membership_id"],
                m["team_id"],
                m["user_id"],
                m["joined_at"]
            )
        )
    # insert projects
    projects = generate_projects(
        org["organization_id"],
        teams,
        projects_per_team=3
    )

    for project in projects:
        conn.execute(
            """
            INSERT INTO projects (
                project_id, organization_id, team_id,
                name, project_type, start_date, end_date, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                project["project_id"],
                project["organization_id"],
                project["team_id"],
                project["name"],
                project["project_type"],
                project["start_date"],
                project["end_date"],
                project["created_at"]
            )
        )
        # insert sections
    sections = generate_sections(projects)
    for section in sections:
        conn.execute(
            """
            INSERT INTO sections (section_id, project_id, name, position)
            VALUES (?, ?, ?, ?)
            """,
            (
                section["section_id"],
                section["project_id"],
                section["name"],
                section["position"]
            )
        )
        # insert tasks
    tasks = generate_tasks(projects, sections, users, tasks_per_project=40)

    for task in tasks:
        conn.execute(
            """
            INSERT INTO tasks (
                task_id, project_id, section_id, parent_task_id,
                name, description, assignee_id,
                due_date, completed, created_at, completed_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                task["task_id"],
                task["project_id"],
                task["section_id"],
                task["parent_task_id"],
                task["name"],
                task["description"],
                task["assignee_id"],
                task["due_date"],
                task["completed"],
                task["created_at"],
                task["completed_at"]
            )
        )
        # insert comments
    comments = generate_comments(tasks, users)

    for comment in comments:
        conn.execute(
            """
            INSERT INTO comments (comment_id, task_id, user_id, content, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                comment["comment_id"],
                comment["task_id"],
                comment["user_id"],
                comment["content"],
                comment["created_at"]
            )
        )
        # insert tags
    tags = generate_tags()
    for tag in tags:
        conn.execute(
            """
            INSERT INTO tags (tag_id, name)
            VALUES (?, ?)
            """,
            (
                tag["tag_id"],
                tag["name"]
            )
        )
        # insert task_tags
    task_tags = generate_task_tags(tasks, tags)

    for tt in task_tags:
        conn.execute(
            """
            INSERT INTO task_tags (task_tag_id, task_id, tag_id)
            VALUES (?, ?, ?)
            """,
            (
                tt["task_tag_id"],
                tt["task_id"],
                tt["tag_id"]
            )
        )
    
        # insert custom field definitions
    custom_fields = generate_custom_field_definitions(projects)
    for cf in custom_fields:
        conn.execute(
            """
            INSERT INTO custom_field_definitions
            (custom_field_id, project_id, name, field_type)
            VALUES (?, ?, ?, ?)
            """,
            (cf["custom_field_id"], cf["project_id"], cf["name"], cf["field_type"])
        )

    # insert custom field values
    custom_values = generate_custom_field_values(tasks, custom_fields)
    for cv in custom_values:
        conn.execute(
            """
            INSERT INTO custom_field_values
            (custom_field_value_id, custom_field_id, task_id, value)
            VALUES (?, ?, ?, ?)
            """,
            (cv["custom_field_value_id"], cv["custom_field_id"], cv["task_id"], cv["value"])
        )

        # insert attachments
    attachments = generate_attachments(tasks)
    for a in attachments:
        conn.execute(
            """
            INSERT INTO attachments
            (attachment_id, task_id, file_name, file_type, uploaded_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (a["attachment_id"], a["task_id"], a["file_name"], a["file_type"], a["uploaded_at"])
        )

    
     








    





    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_database()
    print("Database created successfully with organization and teams.")
