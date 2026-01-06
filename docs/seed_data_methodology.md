# Seed Data Methodology for Asana RL Environment

## Overview
This document describes the methodology used to generate realistic, enterprise-grade seed data for simulating an Asana workspace used by a large B2B SaaS organization.

## Section A: Database Schema
The database schema is designed to closely mirror core Asana entities such as organizations, teams, users, projects, tasks, and related metadata. The schema enforces relational and temporal consistency to ensure realism and prevent shortcut learning by AI agents.

An Entity-Relationship (ER) diagram is included to visualize table relationships and foreign key constraints.

## Section B: Seed Data Methodology
This section explains, table by table and column by column, how seed data is generated, including data sources, heuristics, distributions, and justification for realism.

### Table: organizations

This table represents the top-level company entity using Asana. Since this simulation models a single large B2B SaaS organization, only one organization record is generated.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| organization_id | TEXT (UUID) | Generated | A UUIDv4 is generated to uniquely identify the organization, matching Asana’s global ID style and ensuring uniqueness across all related tables. |
| name | TEXT | Curated | A realistic B2B SaaS company name is manually selected based on common naming patterns observed in real-world SaaS companies (e.g., two-word, product-oriented names). |
| created_at | TIMESTAMP | Synthetic | The organization creation timestamp is set to several years in the past to reflect a mature company with established teams, projects, and historical activity. 
This mirrors real enterprise Asana workspaces, which typically operate within a single verified organization.


### Table: teams

This table represents functional teams within the organization that collaborate on projects and tasks in Asana. Team structures are designed to reflect common organizational patterns in large B2B SaaS companies.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| team_id | TEXT (UUID) | Generated | A UUIDv4 is generated for each team to ensure global uniqueness and stable referencing across projects, memberships, and tasks. |
| organization_id | TEXT (FK) | Derived | All teams are associated with the single organization entity, enforcing organizational boundaries consistent with enterprise Asana usage. |
| name | TEXT | Curated | Team names are selected from common functional groups such as Backend, Frontend, Product, Marketing, and Operations, based on observed industry structures. |
| created_at | TIMESTAMP | Synthetic | Team creation timestamps are distributed over time to simulate organic organizational growth rather than all teams being created simultaneously. |

### Table: users

This table represents individual employees who use Asana within the organization. Users are central to task assignment, collaboration, and activity generation.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| user_id | TEXT (UUID) | Generated | UUIDv4 values are generated to uniquely identify users, ensuring consistent referencing across tasks, comments, and team memberships. |
| organization_id | TEXT (FK) | Derived | All users belong to the single organization, reflecting verified-domain enterprise Asana workspaces. |
| full_name | TEXT | Synthetic (Census-based) | User names are generated using realistic first–last name combinations derived from public census-style name distributions to avoid artificial or repetitive patterns. |
| email | TEXT | Derived | Emails are deterministically generated from user names using a company email domain to ensure realism and uniqueness. |
| role | TEXT | Curated | Roles such as Engineer, Product Manager, Designer, Marketer, and Operations are assigned based on team type distributions observed in SaaS organizations. |
| created_at | TIMESTAMP | Synthetic | User join dates are distributed across multiple years, simulating hiring waves and organizational growth rather than a single onboarding event. |

---

### Table: team_memberships

This table captures the many-to-many relationship between users and teams, reflecting how employees often collaborate across multiple functional groups.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| team_membership_id | TEXT (UUID) | Generated | A unique UUIDv4 is assigned for each membership record to support stable referencing and auditing. |
| team_id | TEXT (FK) | Derived | Team IDs are selected from existing teams, ensuring memberships only exist for valid teams. |
| user_id | TEXT (FK) | Derived | Users are assigned to one primary team and optionally to secondary teams to simulate cross-functional collaboration. |
| joined_at | TIMESTAMP | Synthetic | Join timestamps are generated after both the user and team creation dates, ensuring temporal consistency. |

---

### Table: projects

This table represents structured initiatives or workstreams managed within Asana, such as product launches, sprint cycles, or marketing campaigns.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| project_id | TEXT (UUID) | Generated | UUIDv4 identifiers are used to uniquely identify projects across tasks, sections, and custom fields. |
| organization_id | TEXT (FK) | Derived | All projects belong to the single organization, maintaining enterprise isolation boundaries. |
| team_id | TEXT (FK) | Derived | Each project is owned by a specific team, reflecting Asana’s team-centric project ownership model. |
| name | TEXT | Curated + LLM-assisted | Project names are generated using patterns observed in real Asana templates and GitHub boards (e.g., “Q2 Backend Refactor”, “Website Redesign”). |
| project_type | TEXT | Curated | Project types such as Engineering, Marketing, and Operations are assigned to drive downstream task behavior and completion patterns. |
| start_date | DATE | Synthetic | Start dates are distributed over the past 6–12 months to simulate an active and evolving workspace. |
| end_date | DATE | Synthetic | Some projects have end dates while others are left open-ended, reflecting ongoing initiatives. |
| created_at | TIMESTAMP | Derived | Project creation timestamps align with or precede start dates to maintain logical consistency. |

---

### Table: sections

This table represents workflow stages within projects, structuring how tasks progress over time.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| section_id | TEXT (UUID) | Generated | Unique identifiers are generated for each section to support stable task referencing. |
| project_id | TEXT (FK) | Derived | Sections are always created within the context of a specific project. |
| name | TEXT | Curated | Common section names such as “To Do”, “In Progress”, “Review”, and “Done” are used based on standard Asana workflows. |
| position | INTEGER | Synthetic | Section order is explicitly defined to reflect realistic workflow progression rather than arbitrary ordering. |

---

### Table: tasks

This table models both tasks and subtasks, which form the core units of work in Asana.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| task_id | TEXT (UUID) | Generated | UUIDv4 identifiers ensure uniqueness across all tasks and subtasks. |
| project_id | TEXT (FK) | Derived | Tasks are always associated with a valid project. |
| section_id | TEXT (FK) | Derived | Section placement reflects task workflow state. |
| parent_task_id | TEXT (FK) | Derived | Approximately 20–30% of tasks are generated as subtasks, referencing a parent task to simulate task decomposition. |
| name | TEXT | LLM + Heuristics | Task titles are generated using project-specific prompt templates, avoiding generic naming and reflecting real operational language. |
| description | TEXT | LLM + Templates | Descriptions vary in length, with some tasks having no description and others containing structured bullet points, mirroring real usage patterns. |
| assignee_id | TEXT (FK) | Derived | Task assignment is weighted toward users within the owning team, with ~15% of tasks left unassigned to reflect real Asana behavior. |
| due_date | DATE | Synthetic + Heuristics | Due dates follow non-uniform distributions: short-term deadlines for sprint work, longer horizons for planning tasks, and some overdue cases. |
| completed | BOOLEAN | Synthetic | Completion probability varies by project type, with engineering sprint tasks having higher completion rates than long-running initiatives. |
| created_at | TIMESTAMP | Synthetic | Task creation follows realistic temporal patterns, with higher activity during weekdays. |
| completed_at | TIMESTAMP | Derived | When completed, completion timestamps always occur after creation and before the current date. |

---

### Table: comments

This table captures discussion and collaboration activity on tasks.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| comment_id | TEXT (UUID) | Generated | Each comment receives a unique identifier for traceability. |
| task_id | TEXT (FK) | Derived | Comments are only generated for valid tasks. |
| user_id | TEXT (FK) | Derived | Comment authors are selected from users associated with the project team. |
| content | TEXT | LLM-assisted | Comment text reflects common workplace communication patterns such as status updates, clarifications, and acknowledgments. |
| created_at | TIMESTAMP | Synthetic | Comment timestamps always occur after task creation and before task completion when applicable. |

---

### Table: custom_field_definitions

This table defines project-specific metadata fields used to track additional task attributes.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| custom_field_id | TEXT (UUID) | Generated | Unique identifiers allow consistent mapping between definitions and values. |
| project_id | TEXT (FK) | Derived | Custom fields are scoped at the project level, reflecting Asana’s configuration model. |
| name | TEXT | Curated | Field names such as Priority, Story Points, or Effort are selected based on project type. |
| field_type | TEXT | Curated | Field types are limited to enum, number, or text to mirror common Asana custom field configurations. |

---

### Table: custom_field_values

This table stores actual custom field values assigned to tasks.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| custom_field_value_id | TEXT (UUID) | Generated | Unique identifiers ensure traceability of field values. |
| custom_field_id | TEXT (FK) | Derived | Values reference valid custom field definitions. |
| task_id | TEXT (FK) | Derived | Custom field values are only assigned to valid tasks within the same project. |
| value | TEXT | Synthetic | Values are generated in accordance with the field type (e.g., High/Medium/Low for Priority). |

---
### Table: tags

This table represents reusable labels applied across tasks.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| tag_id | TEXT (UUID) | Generated | UUIDs ensure unique identification of tags across the workspace. |
| name | TEXT | Curated | Common operational tags such as Bug, Urgent, and Blocked are used based on industry practices. |

---

### Table: task_tags

This table captures the many-to-many relationship between tasks and tags.

| Column | Data Type | Source Strategy | Methodology & Justification |
|------|----------|----------------|-----------------------------|
| task_tag_id | TEXT (UUID) | Generated | Unique identifiers ensure stable task–tag mappings. |
| task_id | TEXT (FK) | Derived | Tags are only applied to valid tasks. |
| tag_id | TEXT (FK) | Derived | Tags are selected from the predefined tag set to avoid uncontrolled label explosion. |

Task names and descriptions were designed to be LLM-compatible. Prompt templates were defined to enforce realistic enterprise language, varied verbosity, and project-specific context. While LLM calls were not executed live, prompt design and output patterns were informed by public Asana templates and GitHub issue data.