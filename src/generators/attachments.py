from utils.ids import generate_uuid
from utils.dates import random_past_date
import random

FILES = [
    ("spec.pdf", "pdf"),
    ("design.png", "image"),
    ("report.docx", "doc"),
    ("logs.txt", "text")
]

def generate_attachments(tasks):
    attachments = []

    for task in tasks:
        if random.random() < 0.3:  # 30% tasks have attachments
            file = random.choice(FILES)
            attachments.append({
                "attachment_id": generate_uuid(),
                "task_id": task["task_id"],
                "file_name": file[0],
                "file_type": file[1],
                "uploaded_at": random_past_date(90)
            })

    return attachments
