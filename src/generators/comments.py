from utils.ids import generate_uuid
from utils.dates import random_past_date
import random

COMMENT_TEMPLATES = [
    "Started working on this.",
    "Blocked due to dependency.",
    "PR raised, please review.",
    "Fixed and deployed.",
    "Need clarification on requirements.",
    "This is completed.",
    "Following up on this task.",
    "Waiting for approval.",
    "Updated as discussed."
]

def generate_comments(tasks, users, max_comments_per_task=3):
    comments = []

    user_ids = [u["user_id"] for u in users]

    for task in tasks:
        # ~50% tasks have comments
        if random.random() < 0.5:
            num_comments = random.randint(1, max_comments_per_task)
            for _ in range(num_comments):
                comments.append({
                    "comment_id": generate_uuid(),
                    "task_id": task["task_id"],
                    "user_id": random.choice(user_ids),
                    "content": random.choice(COMMENT_TEMPLATES),
                    "created_at": random_past_date(120)
                })

    return comments
