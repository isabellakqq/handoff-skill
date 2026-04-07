# handoff-skill

Turn team handoffs into executable AI Skills.

`handoff-skill` converts messy handoff inputs (Slack notes, Notion pages, Jira issues, GitHub context) into a structured, runnable onboarding skill document.

## Why this project

Teams lose context during onboarding and role transitions. Existing docs are often stale, fragmented, or not directly actionable.

This project focuses on one practical output:
- a **skill markdown** that tells a human or AI agent exactly what to do next.

## V1 Scope

- Ingest plain-text handoff content
- Extract tasks, owners, systems, risks, and first-week checklist
- Generate `SKILL.md` style output
- Keep it transparent and auditable (no hidden magic)

## Repository structure

```text
handoff-skill/
  demo_ingest.py
  sample_handoff.txt
  output/
  README.md
  LICENSE
  CONTRIBUTING.md
  ROADMAP.md
  SECURITY.md
  CODE_OF_CONDUCT.md
```

## Quickstart

```bash
cd handoff-skill
python3 demo_ingest.py --input sample_handoff.txt --output output/ONBOARDING_SKILL.md
```

Open the generated file:

```bash
cat output/ONBOARDING_SKILL.md
```

## Design principles

- **Practical over perfect**: useful output from day 1
- **Deterministic first**: clear rules before model-heavy logic
- **Composable**: easy to plug into Slack/Notion/Jira/GitHub connectors
- **Reviewable**: generated plans should be easy for humans to edit

## Near-term integration plan

- Slack export parser
- Notion page fetcher
- Jira issue summarizer
- GitHub repo context module

## Appendix (中文简版)

`handoff-skill` 用于把团队交接信息转成可执行的 onboarding skill 文档。

V1 目标：
- 输入：handoff 文本
- 输出：结构化 `SKILL.md`（任务、负责人、风险、首周计划）

适合场景：
- 新人入职
- 岗位交接
- 项目 ownership 转移

运行：
```bash
python3 demo_ingest.py --input sample_handoff.txt --output output/ONBOARDING_SKILL.md
```
