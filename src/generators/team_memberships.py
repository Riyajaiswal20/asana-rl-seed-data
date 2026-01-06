from utils.ids import generate_uuid
from utils.dates import random_past_date
import random

def generate_team_memberships(users, teams):
    memberships = []

    team_ids = [team["team_id"] for team in teams]

    for user in users:
        # every user has one primary team
        primary_team = random.choice(team_ids)
        memberships.append({
            "team_membership_id": generate_uuid(),
            "team_id": primary_team,
            "user_id": user["user_id"],
            "joined_at": random_past_date(1500)
        })

        # some users belong to a second team (cross-functional)
        if random.random() < 0.3:
            secondary_team = random.choice(team_ids)
            if secondary_team != primary_team:
                memberships.append({
                    "team_membership_id": generate_uuid(),
                    "team_id": secondary_team,
                    "user_id": user["user_id"],
                    "joined_at": random_past_date(1500)
                })

    return memberships
