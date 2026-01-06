from utils.ids import generate_uuid

DEFAULT_SECTIONS = [
    ("To Do", 1),
    ("In Progress", 2),
    ("Review", 3),
    ("Done", 4)
]

def generate_sections(projects):
    sections = []

    for project in projects:
        for name, position in DEFAULT_SECTIONS:
            sections.append({
                "section_id": generate_uuid(),
                "project_id": project["project_id"],
                "name": name,
                "position": position
            })

    return sections
