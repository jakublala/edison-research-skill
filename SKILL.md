---
name: edison-research
description: Conduct scientific research using Edison tools with citation tracking
argument-hint: <research question> [--query-only]
user-invocable: true
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(uv run *)
---

# Edison Research

## Input

<query>
$ARGUMENTS
</query>

If the arguments contain `--query-only`, skip Steps 2-3 and just report the answer.
If no query is provided, ask the user what they want to research.

## Step 1: Run the Query

```bash
uv run ~/.claude/skills/edison-research/scripts/edison_query.py \
    --job LITERATURE --query "<the research question>"
```

Returns JSON with `task_id`, `formatted_answer`, `answer`, `has_successful_answer`.

Options: `--continue-from <task_id>` for follow-ups. Job types: `LITERATURE`, `PRECEDENT`, `MOLECULES`, `ANALYSIS`.

## Step 2: Save Output

Save `formatted_answer` verbatim to `edison-outputs/YYYY-MM-DD-<slug>.md` with this frontmatter:

```yaml
---
query: "<original query>"
job_type: LITERATURE
task_id: "<task_id>"
date: YYYY-MM-DD
has_successful_answer: true/false
---
```

Slug: lowercase, hyphens, ~60 chars on word boundary. If the file already exists, append `-2`, `-3`, etc.

## Step 3: Update References

Parse unique references from `formatted_answer` (dedup within the answer first — same paper may appear with different page ranges). Then update `edison-outputs/REFERENCES.md`:

- **Dedup** against existing entries by DOI first, then by citekey or other stable identifier (e.g. NCT ID for trials).
- **New entries**: append an H2 section at the end. **Never reorder or modify existing entries.**
- **Existing entries**: append a `Used for:` bullet only.

**Heading key**: `<FirstAuthorSurname><Year>`, with `a`/`b`/`c` suffix on collision (e.g. `Testa2025a`, `Testa2025b`).

**Entry format** (one example):

```markdown
## Brown2021

```yaml
title: "Sglt2 inhibitors and glp-1 receptor agonists"
authors:
  - Brown, Emily
  - Heerspink, Hiddo J L
journal: "The Lancet"
year: 2021
volume: "398"
pages: "262-276"
doi: "10.1016/s0140-6736(21)00536-5"
url: "https://doi.org/10.1016/s0140-6736(21)00536-5"
accessed: 2026-03-10
`` `

**Summary:** Reviews SGLT2 inhibitors and GLP-1 receptor agonists for established and emerging indications.

**Used for:**
- "What are recent diabetes drug advances?" (2026-03-10, task:a30e1e44)
```

Include: `title`, `authors`, `journal`, `year`, `doi` or identifier, `url`, `accessed`. Omit fields that aren't present.

## Step 4: Report

1. Success/failure status
2. Output file path (if saved)
3. References: total found, new vs existing
4. Concise answer to the research question

## Prerequisites

`EDISON_PLATFORM_API_KEY` must be set in `~/.claude/settings.json` under `"env"`.
