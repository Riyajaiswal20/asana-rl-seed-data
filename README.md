# Asana RL Environment – Seed Data Simulation

## Overview
This project generates high-quality, realistic seed data for a simulated Asana workspace.
The dataset is designed to support reinforcement learning (RL) and computer-use AI agents
that interact with enterprise project management systems.

The simulation represents a large B2B SaaS organization using Asana for engineering,
product, marketing, and operations workflows.

---

## What This Project Does
- Creates a complete relational schema for an Asana-like system
- Generates realistic enterprise data including:
  - Organizations, teams, and users
  - Projects and workflow sections
  - Tasks and subtasks with assignees and due dates
  - Comments, tags, custom fields, and attachments
- Populates a SQLite database with non-trivial, realistic data distributions

---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
