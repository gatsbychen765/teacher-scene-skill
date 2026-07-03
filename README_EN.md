# teacher-scene-skill

**Distill teaching experience into reusable skill packages**

> A teacher practical knowledge extraction system — transform successful teaching practices into structured, learnable, and transferable skill packages.

---

## What is this?

Great teaching experience often stays in personal notes — "I do it well, but I can't explain it clearly; and even if I can explain it, it doesn't spread."

This system solves that problem. Through a **structured extraction workflow**, it distills teachers' practical knowledge from specific classroom scenarios into standardized **Skill Packages** (one scenario × one strategy × one case × clear boundaries), supporting three learning modes:

- 📖 **Learn from experience** — Browse the skill library
- 🔍 **Get decision support** — Consult strategy frameworks when facing new problems
- 🎯 **Practice through simulation** — Role-play key conversations in a safe environment

## Core Concepts

### 🧊 The Teaching Iceberg Model

| Layer | Content | Replicability |
|:------|--------|:-------------:|
| Above water | Discrete actions, single case | Low |
| Below water | Structured strategies, decision logic, scripts | ✅ High |
| Deep wisdom | Judgment, intuition, boundary sense | Requires practice |

### 🧬 TP-DNA (Teaching Practice DNA)

**Context Awareness · Decision Logic · Behavior Pattern · Script Gene · Boundary Intuition · Reflection Habit**

## Quick Start

### Installation

1. Clone this repository
2. Load in Claude Code: `/skill teacher-scene-skill`
3. Get started:

| Command | Action |
|---------|--------|
| `/extract` | Start extracting new teaching experience |
| `/browse` | Browse skill library |
| `/simulate` | Start scenario simulation training |
| `/export` | Export a skill package |

## System Architecture

```
teacher-scene-skill/
├── SKILL.md                    # Entry point (Anthropic spec)
├── prompts/                    # Prompt templates
│   ├── intake.md
│   ├── browse.md
│   ├── export.md
│   ├── simulation.md
│   ├── extraction/
│   └── builder/
├── skill-library/              # Skill repository
│   ├── index.json
│   └── {skill-name}/
│       └── skill.md
├── tools/
│   └── skill-manager.py
└── INSTALL.md
```

## Current Skill Library

| Name | Title | Source | Scene |
|:-----|:------|:-------|:------|
| `classroom-questioning-z` | Classroom Questioning — Behind "Easy" Answers | Teacher Z | Classroom Interaction |
| `poverty-aid-ethics-x` | Poverty Aid Privacy vs Property Damage | Teacher X | Ethical Decision-making |
| `post-competition-team-restore-vp` | Team Relationship Restoration After Competition | VP | School Management |
| `adolescent-self-harm-crisis-intervention-chen` | Adolescent Self-harm Crisis Intervention | Teacher Chen | Crisis Intervention |

## Reference & Acknowledgements

This project was inspired by [AdeleZhu/teacher-skill](https://github.com/AdeleZhu/teacher-skill). While teacher-skill distills a teacher's style into an AI teaching assistant, our system extracts teachable practices for other educators to learn from.

## License

MIT