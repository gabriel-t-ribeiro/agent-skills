---
name: delegate-gemini
description: Delegate small, simple, bulk or mechanical tasks (cleaning transcriptions, reformatting notes, PT-BR to PT-PT fixes, summaries, first-draft ai_notes, renaming/tagging batches) to Gemini through the Antigravity CLI (`agy -p`) to save Claude tokens. ASK THE USER FIRST before delegating (one line: task, model, then wait for yes). Skip asking only when the user says "use gemini", "delegate to gemini", or "ask gemini". Do NOT use for design decisions, multi-file refactors, anything needing vault rules judgment, Keynote edits, or LaTeX builds.
---

# Delegate to Gemini (via `agy`)

## When
- Suggest for small, self-contained, low-risk text tasks, but ASK FIRST: one line ("Send X to Gemini 4 Hydrogen medium? y/n") and wait for a yes. Never call `agy` unasked.
- If the user already said "use gemini" / "delegate to gemini", that is the yes: run it, no re-ask.
- Never for: engineering/design judgment, destructive file ops, Keynote/LaTeX pipelines, credentials.

## Models (Gemini 4 Hydrogen ONLY; never 3.8, flash-lite, Argon; never xhigh: price ~2x high)
| Task | Model |
|---|---|
| Simple and normal (cleanup, reformat, PT-PT fix, summaries, drafts) | `gemini-4-hydrogen-medium` |
| Hard (reasoning, long/complex synthesis) | `gemini-4-hydrogen-high` |

## Caveman preamble (ALWAYS prepend to every prompt)
Hydrogen is verbose; verbosity is no benefit. Start every prompt with:
```
STYLE: Caveman mode. Terse, telegraphic, zero fluff: no preamble, no apology, no recap, no pleasantries, drop articles/filler. Applies to your replies AND your reasoning/thinking. Keep it short while thinking. EXCEPTION: the requested deliverable text (file content, rewritten note, code) is written normally and fully, in the requested language/style. Output only the deliverable, nothing else.
```

## Call
```bash
~/.local/bin/agy -p "<prompt>" --model <id> --output-format json --print-timeout 180s
```
- `agy` is NOT on PATH: use the full path.
- JSON returns `response`, `status`, `duration_seconds`, `usage.{input,output,thinking,total}_tokens`, `conversation_id`.
- Do NOT pass `--dangerously-skip-permissions`. Use plain text tasks; Claude writes files itself.
- Gemini does not read AGENTS.md. Paste the relevant rules in the prompt (PT-PT vocabulary list, US English, YAML `origem` rules, etc.).
- Run independent calls in parallel (background Bash). Never let two calls write the same file.

## After the call (mandatory)
1. Review the output. Check PT-PT terms (maquinagem, apara, arrefecimento, varrimento, planeamento), no PT-BR, no m-dashes in articles.
2. Claude writes to the vault, sets `origem: ai_edited` or `ai_made`, updates `locator.md`.
3. Always report to the user in one line:
   `Gemini: <model id> | <total_tokens> tokens (in/out) | <duration>s`
   Remaining quota is NOT exposed by `agy -p`. Tell the user to check the credit balance in the interactive `agy` UI or Antigravity app when asked, and keep a running token tally for the session.
4. If `status` is not SUCCESS (quota, model error): say so, do the task in Claude instead, do not retry in a loop.
