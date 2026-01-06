from utils.ids import generate_uuid

TAG_NAMES = [
    "Urgent",
    "Bug",
    "Blocked",
    "High Priority",
    "Low Priority",
    "Backend",
    "Frontend",
    "Customer Issue",
    "Tech Debt"
]

def generate_tags():
    tags = []
    for name in TAG_NAMES:
        tags.append({
            "tag_id": generate_uuid(),
            "name": name
        })
    return tags
