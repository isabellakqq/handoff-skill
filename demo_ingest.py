#!/usr/bin/env python3
import argparse
import pathlib
import re
from datetime import datetime


def parse_sections(text: str):
    lines = [l.rstrip() for l in text.splitlines()]
    data = {
        "project": "Unknown",
        "role": "Unknown",
        "manager": "Unknown",
        "repo": "Unknown",
        "priorities": [],
        "systems": [],
        "risks": [],
        "first_week": [],
        "people": [],
    }

    section = None
    for line in lines:
        if not line.strip():
            continue

        if line.startswith("Project:"):
            data["project"] = line.split(":", 1)[1].strip()
            continue
        if line.startswith("Role:"):
            data["role"] = line.split(":", 1)[1].strip()
            continue
        if line.startswith("Manager:"):
            data["manager"] = line.split(":", 1)[1].strip()
            continue
        if line.startswith("Primary Repo:"):
            data["repo"] = line.split(":", 1)[1].strip()
            continue

        lower = line.lower()
        if lower.startswith("current priorities:"):
            section = "priorities"
            continue
        if lower.startswith("key systems:"):
            section = "systems"
            continue
        if lower.startswith("open risks:"):
            section = "risks"
            continue
        if lower.startswith("first-week suggested tasks:"):
            section = "first_week"
            continue
        if lower.startswith("people map:"):
            section = "people"
            continue

        if line.strip().startswith("-") and section:
            item = re.sub(r"^\s*-\s*", "", line).strip()
            data[section].append(item)

    return data


def to_skill_markdown(data: dict) -> str:
    today = datetime.utcnow().strftime("%Y-%m-%d")
    def bullets(items):
        return "\n".join(f"- {x}" for x in items) if items else "- (none)"

    return f"""# Onboarding Skill: {data['project']}

Generated: {today} UTC  
Role: {data['role']}  
Manager: {data['manager']}  
Primary Repo: {data['repo']}

## Mission (First 30 Days)
Understand the system, reduce known risk, and ship safe incremental improvements.

## Current Priorities
{bullets(data['priorities'])}

## System Map
{bullets(data['systems'])}

## Known Risks
{bullets(data['risks'])}

## First-Week Execution Plan
{bullets(data['first_week'])}

## Stakeholders
{bullets(data['people'])}

## Definition of Good Onboarding
- Can run the service locally and debug common failures
- Can explain critical data flow and dependencies
- Has merged at least one low-risk PR
- Knows escalation path for incidents
"""


def main():
    parser = argparse.ArgumentParser(description="Generate onboarding skill markdown from handoff text")
    parser.add_argument("--input", required=True, help="Path to handoff text file")
    parser.add_argument("--output", required=True, help="Path to output markdown file")
    args = parser.parse_args()

    in_path = pathlib.Path(args.input)
    out_path = pathlib.Path(args.output)

    text = in_path.read_text(encoding="utf-8")
    parsed = parse_sections(text)
    markdown = to_skill_markdown(parsed)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(markdown, encoding="utf-8")

    print(f"Generated skill markdown: {out_path}")


if __name__ == "__main__":
    main()
