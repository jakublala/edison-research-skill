# Edison Research — Claude Code Skill

A Claude Code skill for scientific literature search via the [Edison platform](https://www.edison.ai). Ask research questions in plain English; Edison runs the query, Claude saves the answer with full citation tracking.

Supports four job types: **LITERATURE**, **PRECEDENT**, **MOLECULES**, and **ANALYSIS**. Each completed query is saved as a dated Markdown file, and references are deduplicated into a running `REFERENCES.md` index.

---

## Prerequisites

- **[uv](https://docs.astral.sh/uv/)** — used to run the query script with inline dependencies (no virtual env setup needed)

  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

- **`EDISON_PLATFORM_API_KEY`** — an API key from the Edison platform

---

## Installation

### Option A: clone and install

```bash
git clone https://github.com/jakublala/edison-research-skill.git
cd edison-research-skill
bash install.sh
```

Then add your API key to `~/.claude/settings.json` under `"env"`:

```json
{
  "env": {
    "EDISON_PLATFORM_API_KEY": "your-key-here"
  }
}
```

### Option B: one-liner (no git required)

```bash
mkdir -p ~/.claude/skills/edison-research/scripts
curl -fsSL https://raw.githubusercontent.com/jakublala/edison-research-skill/main/SKILL.md \
  -o ~/.claude/skills/edison-research/SKILL.md
curl -fsSL https://raw.githubusercontent.com/jakublala/edison-research-skill/main/scripts/edison_query.py \
  -o ~/.claude/skills/edison-research/scripts/edison_query.py
```

Then add your API key to `~/.claude/settings.json` as shown above.

---

## Usage

```
/edison-research <your research question>
/edison-research <your research question> --query-only
```

`--query-only` skips saving output files and just reports the answer inline.

---

## Job types

| Type | Description |
|------|-------------|
| `LITERATURE` | Search peer-reviewed scientific literature for a research question |
| `PRECEDENT` | Find prior art, patents, or legal/regulatory precedents |
| `MOLECULES` | Search for molecules, compounds, or chemical entities |
| `ANALYSIS` | Run a structured analysis or synthesis across multiple sources |

The skill defaults to `LITERATURE`. To use a different job type, edit the `--job` argument in `SKILL.md` or ask Claude to run a specific type.

---

## Output

- **Per-query files**: saved to `edison-outputs/YYYY-MM-DD-<slug>.md` with YAML frontmatter (`query`, `job_type`, `task_id`, `date`, `has_successful_answer`)
- **Reference index**: `edison-outputs/REFERENCES.md` — deduplicated by DOI/identifier, with `Used for:` bullets linking each reference back to the queries that cited it
