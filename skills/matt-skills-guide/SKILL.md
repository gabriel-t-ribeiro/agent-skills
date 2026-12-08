---
name: matt-skills-guide
description: Guides the user step-by-step through Matt Pocock's linked engineering/productivity skills (plus complementary custom skills) based on where they are in a project. Use whenever the user says "use matt skills", "which skill should I use", "what's next in the workflow", or asks how to sequence research, grill-with-docs, to-spec, to-tickets, implement, diagnosing-bugs, and teach.
---

# Matt Skills Guide (Workflow Router)

## Purpose
When the user asks *"use matt skills"* or *"what skill should I use now?"*, quickly assess what stage their current repo or task is in and reply with a concise, actionable 3-part recommendation:
1. **Call this now:** `<skill>` (and why / exact prompt to run)
2. **Call that next:** `<skill>`
3. **Also useful right now:** `<optional skills>`

---

## Decision Map

| Current Situation | Call Now | Call Next | Also Useful |
| :--- | :--- | :--- | :--- |
| **New project / repo setup** | `setup-matt-pocock-skills` (issue tracker + agent docs) | `repo-preset` (Python `uv` + Ruff + `ty` + `pytest`) | `codebase-design` |
| **New idea / unclear design / unfamiliar APIs** | `research` (verify APIs/docs) | `grill-with-docs` (interview + `GLOSSARY.md` + `docs/adr/`) | `domain-modeling`, `prototype` |
| **Design is clear, need a formal plan** | `to-spec` (synthesize into spec) | `to-tickets` (vertical-slice tickets) | `codebase-design` (deep modules) |
| **Tickets exist, ready to code** | `implement-spec` or `implement` | `code-review` (Standards vs. Spec) | `diagnosing-bugs`, `prototype` |
| **Ready to open a PR / merge** | `code-review` (since base branch/commit) | `pr` (PR description template) | `retro` (capture session lessons) |
| **Dense/messy existing codebase** | `improve-codebase-architecture` | `codebase-design` or `domain-modeling` | `to-tickets` |
| **Bug, crash, or performance regression** | `diagnosing-bugs` | `implement` (to apply the fix) | `teach` (to understand the root cause) |
| **Finished a milestone / want to reflect** | `retro` (review what worked & what didn't) | `to-tickets` (follow-up cleanup) | `handoff` (when switching chats) |
| **Want to learn or an explanation didn't land** | `teach` (or `wait-what` to re-pitch clearly) | `concept-explainer` (for deeper Socratic breakdown) | `handoff` (when switching chats) |
| **Writing up results / plots / LaTeX** | `scientific-writing` | `great-graphs` or `scientific-figure-designer` | `consensus-claim-checker` |

---

## Response Format
Keep it short and direct:
- **Now:** **`<skill>`** — 1-line reason + copy-pasteable starter prompt.
- **Next:** **`<skill>`** — what it will produce.
- **Also useful:** `<1-2 optional skills>` if relevant.
