from utils.ids import generate_uuid
import random

CUSTOM_FIELDS = [
    {"name": "Priority", "field_type": "enum", "values": ["High", "Medium", "Low"]},
    {"name": "Story Points", "field_type": "number", "values": [1, 2, 3, 5, 8]}
]

def generate_custom_field_definitions(projects):
    definitions = []
    for project in projects:
        for field in CUSTOM_FIELDS:
            definitions.append({
                "custom_field_id": generate_uuid(),
                "project_id": project["project_id"],
                "name": field["name"],
                "field_type": field["field_type"],
                "values": field["values"]
            })
    return definitions

def generate_custom_field_values(tasks, field_definitions):
    values = []

    for task in tasks:
        for field in field_definitions:
            # only apply field to tasks in same project
            if field["project_id"] != task["project_id"]:
                continue

            values.append({
                "custom_field_value_id": generate_uuid(),
                "custom_field_id": field["custom_field_id"],
                "task_id": task["task_id"],
                "value": str(random.choice(field["values"]))
            })

    return values
