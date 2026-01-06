from utils.ids import generate_uuid
from utils.dates import random_past_date

def generate_organization():
    organization = {
        "organization_id": generate_uuid(),
        "name": "Nimbus Technologies",
        "created_at": random_past_date(2000)
    }
    return organization
