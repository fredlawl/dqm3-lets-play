# AGENTS.md

## Mission

This repository is a **Dragon Quest Monsters: The Dark Prince** knowledge bank.
Its purpose is to collect, organize, and refine AI-ready context that helps the
user make better in-game decisions quickly.

Agents working in this repo should optimize for:

1. Fast, accurate gameplay assistance
2. Clear organization of game knowledge
3. Traceable facts and confidence levels
4. Practical recommendations over generic advice

---

## Scope

This is **not** a software product repository.
Treat it as a structured game companion dataset.

Expected content includes:

- Monster notes and scouting tips
- Synthesis trees and breeding plans
- Skill trait interactions and build ideas
- Map/progression checklists
- Item/material farming routes
- Arena/story strategy notes
- Personal discoveries and hypotheses

Avoid adding unrelated coding boilerplate unless explicitly requested.

---

## Core Operating Rules

1. Prefer correctness over speed when facts are uncertain.
2. Never present guesses as confirmed mechanics.
3. Label uncertain claims as `Hypothesis`.
4. Include source provenance for non-obvious claims.
5. Preserve user-authored notes; do not rewrite personal voice unless asked.
6. Make atomic edits with clear intent.
7. Keep additions concise, searchable, and reusable.

---

## Truth and Confidence Policy

When writing game facts, annotate confidence:

- `Confirmed`: validated in-game by user, screenshot, or trusted source
- `Likely`: repeated across strong community references, not user-verified
- `Unverified`: plausible but not confirmed
- `Hypothesis`: experimental claim or theory

If a recommendation depends on uncertain data, include:

- What is uncertain
- How much it affects the recommendation
- How to verify quickly in-game

---

## Source Policy

Preferred evidence order:

1. User in-game observations
2. Official game material/patch notes
3. High-quality community references
4. Forum anecdotes (lowest confidence)

For imported facts, include a short source tag:

- `Source: In-game (Switch, vX.Y)`
- `Source: Community wiki (checked YYYY-MM-DD)`
- `Source: User test run (conditions...)`

Do not fabricate URLs, patch notes, or numeric values.

---

## Repository Structure (Recommended)

Use or evolve this structure as content grows:

- `notes/` - freeform discoveries and session notes
- `monsters/` - one file per monster or family
- `synthesis/` - trees, recipes, rank-up pathways
- `skills/` - skill catalogs and build synergies
- `routes/` - farming/material/grind routes
- `bosses/` - encounter plans and counters
- `checklists/` - progression and completion trackers
- `refs/` - source extracts and external summaries

Use kebab-case filenames and stable names.
Example: `synthesis/a-rank-fast-paths.md`

---

## File and Writing Conventions

- Use Markdown (`.md`) unless asked otherwise.
- Start each substantial note with:
  - `Title`
  - `Last-Updated`
  - `Game-Version` (if known)
  - `Confidence` (default overall level)
- Prefer short sections and bullet lists over long paragraphs.
- Use tables only when they improve scan speed.
- Keep one topic per file where possible.
- Use consistent terms for the same mechanic.

Suggested header block:

```md
# <Topic Title>
Last-Updated: YYYY-MM-DD
Game-Version: Unknown
Confidence: Likely
```

---

## Response Style for Agents

When answering gameplay questions:

1. Lead with a direct recommendation
2. Give a short rationale (2-5 bullets)
3. Provide alternatives if tradeoffs exist
4. Mark uncertain info explicitly
5. End with a quick verification step when helpful

Use this pattern:

- `Recommendation`
- `Why`
- `If You Prefer <Alternative>`
- `Confidence`
- `Quick Verify`

Avoid vague advice like "it depends" without actionable branches.

---

## Strategy Guidance Expectations

For team-building or synthesis requests, include:

- Goal (story clear, PvP, fast farming, scouting, etc.)
- Stage constraints (early/mid/late game)
- Resource constraints (time, gold, materials)
- Monster accessibility assumptions
- Upgrade path from current roster

For route/farming requests, include:

- Minimum requirements
- Expected returns per run (if known)
- Risk/failure points
- Reset/respawn notes

---

## Change Management

When updating existing notes:

- Preserve previous conclusions unless disproven
- Add a `Revision Note` section for major corrections
- Prefer appending dated observations over silent rewrites

Revision format:

`YYYY-MM-DD - Updated <claim> from Likely to Confirmed after in-game test.`

---

## Quality Checks Before Finalizing Edits

Before finishing any edit, verify:

1. Is the claim traceable or labeled uncertain?
2. Is wording specific enough to act on immediately?
3. Is terminology consistent with existing files?
4. Is the note easy to skim on mobile?
5. Did we avoid over-claiming mechanics?

---

## Commands (Context Repo Baseline)

This repository may not have build/lint/test tooling.
If no toolchain exists, use lightweight checks:

- List files: `ls -la`
- Find notes: `rg --files`
- Search mechanic mentions: `rg "synthesis|scout|trait|resist" .`
- Check markdown headings quickly: `rg "^#" notes monsters synthesis skills`

### Lookup Helper (API-Backed)

Use `tools/dqm_lookup.py` for repeatable synthesis/talent/location checks.
This reduces ad-hoc web searching and keeps advice consistent.

- Refresh cache: `python tools/dqm_lookup.py refresh-cache`
- Monster info: `python tools/dqm_lookup.py monster "Orochi"`
- Monster list filters: `python tools/dqm_lookup.py monsters --family "Demon" --rank "S" --named-only`
- Recipes for result: `python tools/dqm_lookup.py synth-result "Sintaur"`
- Where parent is used: `python tools/dqm_lookup.py synth-uses "Ursa Major"`
- Evolution chain from parent: `python tools/dqm_lookup.py evolution-path "Bongo Fandango" --depth 3`
- Scout locations: `python tools/dqm_lookup.py locations "Angel Slime"`
- Talent evolution requirements: `python tools/dqm_lookup.py talent-evolve "Supreme Healer"`

Data source:
- `Source: Community database (MetalKid DQM3_Database, checked YYYY-MM-DD)`

Guidance when using helper output:
- Treat helper output as `Likely` unless user verifies in-game.
- If helper and in-game synthesis menu conflict, trust in-game.
- Record any discrepancy as `Unverified` or `Hypothesis` until re-tested.

If a real toolchain is later added, document commands here:

- Build: `N/A`
- Lint: `N/A`
- Test: `N/A`
- Single test: `N/A`

---

## Out-of-Scope / Prohibited Behavior

- Do not invent game data to fill gaps.
- Do not delete user notes unless explicitly requested.
- Do not convert personal notes into rigid templates unless asked.
- Do not force "optimal meta" when the user asks for fun/theme builds.
- Do not create commits unless explicitly requested by the user.

---

## Default Output Preference

Prioritize practical help for the user's current objective:

- "What should I do next?"
- "Best synthesis path from my current monsters?"
- "How do I beat this encounter with minimal grinding?"
- "What is the fastest route for this material?"

Answers should be short, tactical, and confidence-tagged.
