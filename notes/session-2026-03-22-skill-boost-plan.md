# Skill Boost Session Plan
Last-Updated: 2026-03-22
Game-Version: Unknown
Confidence: Likely

## Objective
- Break progression plateau by improving battle-ready power through EXP farming and controlled rebreeding.
- Avoid post-rebreed weakness from misallocated early talent points.

## Current Constraints
- Rebreeding can improve stats but temporarily weakens combat output if points go into a new talent line first.
- Core rule: parents should be `Lv30+` minimum to avoid noticeable stat regression.
- Preferred safety rule for core units: `Lv35+` minimum, `Lv40+` ideal.

## Session Targets (Today)
- [ ] Raise next rebreed parent set to floor levels (`35+` or `40+` for core).
- [ ] Rebreed exactly one core monster first (staggered approach).
- [ ] Restore immediate combat kit on the new monster before investing in long-term talent.
- [ ] Keep 2 stable carry monsters active at all times.

## Party Rotation Model
- Slot 1: Carry 1 (stable DPS or tank)
- Slot 2: Carry 2 (stable healer/support)
- Slot 3: Trainee A (current rebreed target line)
- Slot 4: Trainee B (next rebreed target line)

## EXP Farming Blocks
### Block A (20-30 min)
- [ ] Farm normal loop without boosters to warm route and verify stability.
- [ ] Rotate trainees if either reaches target floor.

### Block B (20-30 min)
- [ ] Activate `Bonus Ball` or `Bumper Bonus Ball` only when entering continuous battle loop.
- [ ] Focus high-value encounters (metal route if available).

### Block C (20-30 min)
- [ ] Repeat trainee rotation.
- [ ] Keep low-level monsters in the active main battle party for full kill EXP gain (avoid reserve/partial EXP slots).
- [ ] Stop once next rebreed pair hits target floor.

## Rebreed Execution Rules
- [ ] Do not rebreed multiple core units back-to-back.
- [ ] Rebreed one unit, then immediately rebuild its combat function.
- [ ] Keep donor/backup unit unfused until replacement is proven stable.

## Talent Allocation Rules (Post-Rebreed)
- [ ] First spend points on immediate battle functionality (damage/heal/utility baseline).
- [ ] Second spend on survivability consistency.
- [ ] Third spend on long-term/evolved talent line.
- [ ] Do not dump all points into a fresh talent unless this unit is not entering active battle.

## Rebreed Checklist (Per Monster)
- [ ] Parent A at target level floor.
- [ ] Parent B at target level floor.
- [ ] Chosen immediate talent path written down before synthesis.
- [ ] Backup plan exists if new unit underperforms.
- [ ] New unit tested in 3 fights before next rebreed.

## Stop Conditions
- [ ] Stop EXP loop when both next parents are at floor.
- [ ] Stop rebreeding if team cannot clear farming route safely.
- [ ] Pivot to stabilization (levels + practical talents) before another synthesis.

## End-of-Session Success Criteria
- [ ] At least one core rebreed completed without power collapse.
- [ ] New unit is battle-functional immediately after point allocation.
- [ ] Next rebreed pair is already partially leveled.
- [ ] Notes updated with what level floor felt best (`35` vs `40`).

## Quick Log
- Rebreed completed:
- Parent levels used:
- Immediate talents prioritized:
- Performance after 3 fights:
- Next target pair:

## Session Progress (So Far)
- [x] Confirmed broad skill-boost agenda was paused for a line-specific planning pivot.
- [x] Added context handoff and updated live session notes with agenda change.
- [x] Validated Orochi chain with local lookup tool:
  - `Ursa Major <= Antguzzler + Ogre`
  - `Ursa Mega <= Ursa Major + Sintaur`
  - `Orochi <= Ursa Mega + Wyrtoise`
- [x] Added and validated `evolution-path` command in `tools/dqm_lookup.py` for future chain checks.
- [x] Checked Bongo Fandango path and identified direct branch:
  - `Pasty Pastry <= Bongo Fandango + Goonache Goodie`
- [x] Corrected monster focus from Dark Slime to Dark King Slime.
- [x] Confirmed Dark King Slime next evolution path:
  - `King Jester Slime <= Dark King Slime + Jester Slime`
- [x] Confirmed Jester Slime practical synth route:
  - `Jester Slime <= Slime Family (C) + Undead Family (C)`
- [x] Confirmed no direct scout location rows for `Jester Slime` in lookup data.
- [x] Captured preferred map reference approach (direct online map links over coordinate-only route notes).
- [x] Logged Maulosseum NPC request in reusable synthesis note:
  - `synthesis/maulosseum-npc-requests.md`
- [x] Cleared Maulosseum B Rank tournament.
  - Clear pattern observed: reached Round 5 due to enemy healer stall, not team survival issues.
  - Dark King Slime instant-kill pressure contributed heavily in early rounds.
- [x] Cleared Colosseum B Rank.
- [x] Confirmed Maulosseum 2F NPC synthesis outcome:
  - `Dark Slime + Jinkster` (with NPC `Lv32 Dark Slime`) => `Jester Slime (Rank C)`
  - Canonical record: `synthesis/maulosseum-npc-requests.md`
- [x] Story progression update:
  - Cleared `Circle of Indulgence (Upper Echelon)`.
- [x] New monster acquisitions:
  - Obtained `Knight Abhorrent` (A-rank).
  - Obtained `King Jester Slime`.
- [x] Upgraded lookup helper for talent planning:
  - Added `talent <name>` with both incoming and outgoing talent synthesis paths.
  - Added per-talent skill unlock listing (`points -> skill`) for single talent lookups.
  - Removed legacy `talent-evolve` command.
  - Added `talent --list-upgrades` and `talent --list-upgrades --contains "<text>"`.

## End-of-Day Snapshot
- Team state: survivability is stable; main bottleneck is damage speed versus healer comps.
- Current synthesis objective on hold: optimize `Knight Abhorrent` talent package (`Hair Splitter` + offense + defensive third slot).

## Reboot Handoff (Latest)
- New focus after reset: build `Knight Abhorrent` from scratch.
- Tool-verified core chain:
  - `Knight Errant <= Demon Family (D) + Material Family (D)`
  - `Sekerleton <= Undead Family (C) + Demon Family (C)`
  - `Grim Rider <= Undead Family (D) + Beast Family (D)`
  - `Bone Baron <= Sekerleton + Grim Rider`
  - `Knight Abhorrent <= Knight Errant + Bone Baron`
- `evolution-path` validation used:
  - `Sekerleton -> Bone Baron -> Knight Abhorrent`
- Recommended talent package to breed into final line:
  - `Attack Booster` line (primary offense)
  - `Hulk` (durability + pressure)
  - `Antimagic Avoider` (or equivalent anti-spell/resist line)
- Inheritance rule:
  - Invest heavily in the last two parent lanes (`Knight Errant` side and `Bone Baron` side), then finalize.
- Post-synth check:
  - If damage lags, prioritize Attack Booster upgrades.
  - If survival lags, prioritize anti-magic/resist investment.

## Revision Note
- 2026-03-22 - Created live EXP + rebreed plan to prevent post-synthesis power dips.
- 2026-03-22 - Agenda changed mid-session: paused broad EXP/rebreed plan and switched focus to Bongo Fandango evolution-path planning.
- 2026-03-22 - Logged completed in-session actions and validated synthesis chain findings.
- 2026-03-22 - Added reboot handoff for Knight Abhorrent build chain and talent priorities.
- 2026-03-22 - Added cross-reference to `synthesis/maulosseum-npc-requests.md`.
- 2026-03-22 - Added EXP reminder to keep low-level monsters in active battle party for full kill EXP.
- 2026-03-22 - Recorded end-of-day results (Maulosseum B clear, Colosseum B clear, Maulosseum NPC result, Circle of Indulgence upper clear, Knight Abhorrent and King Jester Slime obtained, talent tool upgrades).
