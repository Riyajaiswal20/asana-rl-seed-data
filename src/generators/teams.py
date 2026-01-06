from utils.ids import generate_uuid
from utils.dates import random_past_date

TEAM_NAMES = [
    "Backend",
    "Frontend",
    "Platform",
    "Product",
    "Design",
    "QA",
    "DevOps",
    "Marketing",
    "Growth",
    "Operations",
    "Customer Success",
    "Sales"
]

def generate_teams(organization_id):
    teams = []
    for name in TEAM_NAMES:
        teams.append({
            "team_id": generate_uuid(),
            "organization_id": organization_id,
            "name": name,
            "created_at": random_past_date(1500)
        })
    return teams
