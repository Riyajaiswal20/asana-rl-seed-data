from utils.ids import generate_uuid
from utils.dates import random_past_date
import random

FIRST_NAMES = [
    "Aarav", "Riya", "Ananya", "Kunal", "Rahul", "Priya",
    "Neha", "Vikram", "Sanya", "Aditya", "Pooja", "Rohit"
]

LAST_NAMES = [
    "Sharma", "Verma", "Gupta", "Mehta", "Singh",
    "Patel", "Iyer", "Chatterjee", "Malhotra"
]

ROLES = [
    "Engineer",
    "Senior Engineer",
    "Product Manager",
    "Designer",
    "QA Engineer",
    "DevOps Engineer",
    "Marketing Manager",
    "Sales Executive",
    "Operations Analyst"
]

def generate_users(organization_id, num_users=200):
    users = []

    for _ in range(num_users):
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        full_name = f"{first} {last}"

        email = f"{first.lower()}.{last.lower()}@nimbus.com"

        users.append({
            "user_id": generate_uuid(),
            "organization_id": organization_id,
            "full_name": full_name,
            "email": email,
            "role": random.choice(ROLES),
            "created_at": random_past_date(1800)
        })

    return users
