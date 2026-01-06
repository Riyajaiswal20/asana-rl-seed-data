from utils.ids import generate_uuid
from utils.dates import random_past_date
import random
from datetime import timedelta

TASK_TEMPLATES = [
    "Implement authentication flow",
    "Fix API response bug",
    "Write unit tests",
    "Optimize database queries",
    "Design landing page",
    "Prepare campaign assets",
    "Refactor legacy code",
    "Investigate production issue",
    "Update documentation",
    "Deploy new release"
]

def generate_tasks(projects, sections, users, tasks_per_project=40):
    tasks = []

    # map project -> its sections
    project_sections = {}
    for sec in sections:
        project_sections.setdefault(sec["project_id"], []).append(sec)

    user_ids = [u["user_id"] for u in users]

    for project in projects:
        sec_list = project_sections[project["project_id"]]

        for _ in range(tasks_per_project):
            created_at = random_past_date(180)
            completed = random.random() < 0.65

            completed_at = None
            if completed:
                completed_at = created_at + timedelta(days=random.randint(1, 20))

            task_id = generate_uuid()

            tasks.append({
                "task_id": task_id,
                "project_id": project["project_id"],
                "section_id": random.choice(sec_list)["section_id"],
                "parent_task_id": None,
                "name": random.choice(TASK_TEMPLATES),
                "description": None if random.random() < 0.3 else "Detailed task description.",
                "assignee_id": None if random.random() < 0.15 else random.choice(user_ids),
                "due_date": (created_at + timedelta(days=random.randint(5, 30))).date(),
                "completed": completed,
                "created_at": created_at,
                "completed_at": completed_at
            })

            # add subtasks (~25%)
            if random.random() < 0.25:
                for _ in range(random.randint(1, 3)):
                    tasks.append({
                        "task_id": generate_uuid(),
                        "project_id": project["project_id"],
                        "section_id": random.choice(sec_list)["section_id"],
                        "parent_task_id": task_id,
                        "name": "Subtask: " + random.choice(TASK_TEMPLATES),
                        "description": None,
                        "assignee_id": random.choice(user_ids),
                        "due_date": None,
                        "completed": completed,
                        "created_at": created_at,
                        "completed_at": completed_at
                    })

    return tasks
