from utils.ids import generate_uuid
from utils.dates import random_past_date
import random
from datetime import timedelta

PROJECT_TEMPLATES = {
    "Engineering": [
        "Q{q} Backend Refactor",
        "Platform Scalability Sprint",
        "API Performance Improvements",
        "Database Migration Phase {n}"
    ],
    "Product": [
        "Product Roadmap Planning",
        "Feature Discovery Sprint",
        "User Feedback Analysis"
    ],
    "Marketing": [
        "Q{q} Marketing Campaign",
        "Website Redesign",
        "Product Launch Campaign"
    ],
    "Operations": [
        "Internal Process Optimization",
        "Customer Support Workflow Improvement"
    ]
}

PROJECT_TYPES = list(PROJECT_TEMPLATES.keys())

def generate_projects(organization_id, teams, projects_per_team=3):
    projects = []

    for team in teams:
        team_type = random.choice(PROJECT_TYPES)

        for i in range(projects_per_team):
            template = random.choice(PROJECT_TEMPLATES[team_type])

            name = template.format(
                q=random.randint(1, 4),
                n=random.randint(1, 3)
            )

            start_date = random_past_date(365)
            end_date = start_date + timedelta(days=random.randint(30, 120))

            projects.append({
                "project_id": generate_uuid(),
                "organization_id": organization_id,
                "team_id": team["team_id"],
                "name": name,
                "project_type": team_type,
                "start_date": start_date.date(),
                "end_date": end_date.date(),
                "created_at": start_date
            })

    return projects
