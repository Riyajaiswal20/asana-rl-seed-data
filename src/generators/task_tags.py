from utils.ids import generate_uuid
import random

def generate_task_tags(tasks, tags, max_tags_per_task=2):
    task_tags = []

    tag_ids = [t["tag_id"] for t in tags]

    for task in tasks:
        # ~40% tasks get tags
        if random.random() < 0.4:
            num_tags = random.randint(1, max_tags_per_task)
            selected_tags = random.sample(tag_ids, k=num_tags)

            for tag_id in selected_tags:
                task_tags.append({
                    "task_tag_id": generate_uuid(),
                    "task_id": task["task_id"],
                    "tag_id": tag_id
                })

    return task_tags
