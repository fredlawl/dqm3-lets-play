#!/usr/bin/env python3
"""
DQM3 lookup helper for synthesis/talent/location checks.

Data source:
  https://github.com/MetalKid/DQM3_Database

This is a lightweight CLI helper intended for fast, repeatable lookups while
giving gameplay advice in this repository.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List


BASE_RAW = "https://raw.githubusercontent.com/MetalKid/DQM3_Database/main/data/json/raw/"
BASE_COMPUTED = "https://raw.githubusercontent.com/MetalKid/DQM3_Database/main/data/json/computed/"
CACHE_DIR = Path(".cache/dqm_lookup")
DEFAULT_TTL_SECONDS = 60 * 60 * 24  # 24h


RAW_FILES = {
    "Monster": "Monster.json",
    "Location": "Location.json",
    "MonsterLocation": "MonsterLocation.json",
    "Family": "Family.json",
    "Rank": "Rank.json",
    "Talent": "Talent.json",
    "Skill": "Skill.json",
    "TalentSkill": "TalentSkill.json",
    "TalentSynthesis": "TalentSynthesis.json",
    "TalentSynthesisTalent": "TalentSynthesisTalent.json",
}

COMPUTED_FILES = {
    "Syntheses": "Syntheses.json",
}


def _cache_path(group: str, filename: str) -> Path:
    return CACHE_DIR / group / filename


def _fetch_json(url: str) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": "dqm-lookup/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def load_json(group: str, filename: str, refresh: bool, ttl_seconds: int) -> Any:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    path = _cache_path(group, filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not refresh and path.exists():
        age = time.time() - path.stat().st_mtime
        if age <= ttl_seconds:
            with path.open("r", encoding="utf-8") as f:
                return json.load(f)

    base = BASE_RAW if group == "raw" else BASE_COMPUTED
    url = base + filename
    data = _fetch_json(url)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f)
    return data


class Data:
    def __init__(self, refresh: bool = False, ttl_seconds: int = DEFAULT_TTL_SECONDS):
        self.refresh = refresh
        self.ttl_seconds = ttl_seconds
        self.raw: Dict[str, Any] = {}
        self.computed: Dict[str, Any] = {}

    def get_raw(self, name: str) -> Any:
        if name not in self.raw:
            self.raw[name] = load_json("raw", RAW_FILES[name], self.refresh, self.ttl_seconds)
        return self.raw[name]

    def get_comp(self, name: str) -> Any:
        if name not in self.computed:
            self.computed[name] = load_json(
                "computed", COMPUTED_FILES[name], self.refresh, self.ttl_seconds
            )
        return self.computed[name]


def norm(s: str) -> str:
    return s.strip().lower()


def build_monster_indices(data: Data):
    monsters = data.get_raw("Monster")
    by_name = {norm(m["Name"]): m for m in monsters}
    return monsters, by_name


def print_list(items: List[str]) -> None:
    for item in items:
        print(f"- {item}")


def build_talent_indices(data: Data):
    talents = data.get_raw("Talent")
    by_name = {norm(t["Name"]): t for t in talents}
    return talents, by_name


def build_synth_parent_index(synth_rows: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    index: Dict[str, List[Dict[str, Any]]] = {}
    for row in synth_rows:
        p1 = row.get("Parent1")
        p2 = row.get("Parent2")
        if not p1 or not p2:
            continue
        index.setdefault(norm(p1), []).append(row)
        index.setdefault(norm(p2), []).append(row)
    return index


def cmd_monster(args: argparse.Namespace, data: Data) -> int:
    monsters, by_name = build_monster_indices(data)
    q = norm(args.name)
    exact = by_name.get(q)
    if exact:
        families = {f["FamilyId"]: f["Name"] for f in data.get_raw("Family")}
        ranks = {r["RankId"]: r["Name"] for r in data.get_raw("Rank")}
        print(f"Name: {exact['Name']}")
        print(f"MonsterId: {exact['MonsterId']}")
        print(f"Number: {exact['Number']}")
        print(f"Family: {families.get(exact['FamilyId'], '?')}")
        print(f"Rank: {ranks.get(exact['RankId'], '?')}")
        return 0

    matches = [m["Name"] for m in monsters if q in norm(m["Name"])]
    if not matches:
        print(f"No monster found for: {args.name}")
        return 1
    print(f"No exact match for '{args.name}'. Similar:")
    print_list(sorted(matches)[:20])
    return 0


def cmd_monsters(args: argparse.Namespace, data: Data) -> int:
    monsters = data.get_raw("Monster")
    families = {f["FamilyId"]: f["Name"] for f in data.get_raw("Family")}
    ranks = {r["RankId"]: r["Name"] for r in data.get_raw("Rank")}

    family_filter = norm(args.family) if args.family else None
    rank_filter = norm(args.rank) if args.rank else None
    name_filter = norm(args.name) if args.name else None

    rows = []
    for m in monsters:
        fam = families.get(m["FamilyId"], "")
        rank = ranks.get(m["RankId"], "")
        name = m["Name"]

        if family_filter and norm(fam) != family_filter:
            continue
        if rank_filter and norm(rank) != rank_filter:
            continue
        if name_filter and name_filter not in norm(name):
            continue
        if args.named_only and "Family (" in name:
            continue

        rows.append((name, fam, rank))

    if not rows:
        print("No monsters matched the given filters.")
        return 1

    rows.sort(key=lambda x: (x[2], x[1], x[0]))
    for name, fam, rank in rows:
        print(f"- {name} | Family: {fam} | Rank: {rank}")
    print(f"Total: {len(rows)}")
    return 0


def cmd_synth_result(args: argparse.Namespace, data: Data) -> int:
    synth = data.get_comp("Syntheses")
    target = norm(args.result)
    rows = [r for r in synth if norm(r.get("Result", "")) == target]
    if not rows:
        print(f"No synthesis rows found for result: {args.result}")
        return 1
    print(f"Recipes for {args.result}:")
    for r in rows:
        if "Parent1" in r and "Parent2" in r:
            print(f"- {r['Parent1']} + {r['Parent2']}")
        else:
            gp = [
                r.get("GrandParent1A"),
                r.get("GrandParent1B"),
                r.get("GrandParent2A"),
                r.get("GrandParent2B"),
            ]
            print(f"- Grandparent recipe: {', '.join(x for x in gp if x)}")
    return 0


def cmd_synth_uses(args: argparse.Namespace, data: Data) -> int:
    synth = data.get_comp("Syntheses")
    target = norm(args.monster)
    rows = []
    for r in synth:
        p1 = norm(r.get("Parent1", ""))
        p2 = norm(r.get("Parent2", ""))
        if target and (target == p1 or target == p2):
            rows.append(r)
    if not rows:
        print(f"No synthesis uses found for parent: {args.monster}")
        return 1
    print(f"{args.monster} appears in these recipes:")
    for r in rows[:args.limit]:
        print(f"- {r.get('Result')} <= {r.get('Parent1')} + {r.get('Parent2')}")
    if len(rows) > args.limit:
        print(f"... ({len(rows) - args.limit} more)")
    return 0


def cmd_evolution_path(args: argparse.Namespace, data: Data) -> int:
    monsters, by_name = build_monster_indices(data)
    _ = monsters

    exact = by_name.get(norm(args.monster))
    if not exact:
        similar = [m["Name"] for m in data.get_raw("Monster") if norm(args.monster) in norm(m["Name"])]
        print(f"Monster not found: {args.monster}")
        if similar:
            print("Similar:")
            print_list(sorted(similar)[:20])
        return 1

    start_name = exact["Name"]
    synth = data.get_comp("Syntheses")
    parent_index = build_synth_parent_index(synth)

    printed = 0
    max_lines = max(1, args.max_lines)

    def walk(current_name: str, depth: int, path: List[str]) -> None:
        nonlocal printed
        if depth > args.depth or printed >= max_lines:
            return

        rows = parent_index.get(norm(current_name), [])
        rows = sorted(rows, key=lambda r: r.get("Result", ""))
        for row in rows:
            if printed >= max_lines:
                return

            result = row.get("Result")
            p1 = row.get("Parent1", "")
            p2 = row.get("Parent2", "")
            other_parent = p2 if norm(p1) == norm(current_name) else p1

            # Optional filter: skip generic family-based recipes unless requested.
            if not args.include_family and "Family (" in str(other_parent):
                continue

            indent = "  " * depth
            print(f"{indent}- {result} <= {current_name} + {other_parent}")
            printed += 1

            # Avoid loops in recursive exploration.
            if result and norm(result) not in path:
                walk(result, depth + 1, path + [norm(result)])

    print(f"Evolution path candidates from {start_name} (depth {args.depth}):")
    walk(start_name, 0, [norm(start_name)])

    if printed == 0:
        print("- No explicit child recipes found from this monster.")
        return 1
    if printed >= max_lines:
        print(f"... output capped at {max_lines} lines")
    return 0


def cmd_locations(args: argparse.Namespace, data: Data) -> int:
    monsters, by_name = build_monster_indices(data)
    _ = monsters
    monster = by_name.get(norm(args.monster))
    if not monster:
        similar = [m["Name"] for m in data.get_raw("Monster") if norm(args.monster) in norm(m["Name"])]
        print(f"Monster not found: {args.monster}")
        if similar:
            print("Similar:")
            print_list(sorted(similar)[:20])
        return 1

    monster_id = monster["MonsterId"]
    mloc = data.get_raw("MonsterLocation")
    loc = {x["LocationId"]: x for x in data.get_raw("Location")}
    rows = [r for r in mloc if r.get("MonsterId") == monster_id]
    if not rows:
        print(f"No scout location rows found for {monster['Name']}.")
        return 0

    seen = set()
    print(f"Scout locations for {monster['Name']}:")
    for r in rows:
        l = loc.get(r.get("LocationId"), {})
        name = l.get("Name", f"LocationId {r.get('LocationId')}")
        if name in seen:
            continue
        seen.add(name)
        print(f"- {name}")
    return 0


def cmd_talent(args: argparse.Namespace, data: Data) -> int:
    if args.list_upgrades:
        talents, _ = build_talent_indices(data)
        talent_syn = data.get_raw("TalentSynthesis")
        talent_syn_tal = data.get_raw("TalentSynthesisTalent")
        tid_to_name = {t["TalentId"]: t["Name"] for t in talents}

        result_by_syn_id = {
            row["TalentSynthesisId"]: row["TalentResultId"] for row in talent_syn
        }
        upgrade_map: Dict[int, set] = {}
        for row in talent_syn_tal:
            syn_id = row.get("TalentSynthesisId")
            ingredient_id = row.get("TalentId")
            result_id = result_by_syn_id.get(syn_id)
            if ingredient_id is None or result_id is None:
                continue
            upgrade_map.setdefault(ingredient_id, set()).add(result_id)

        if not upgrade_map:
            print("No upgrade-capable talents found.")
            return 0

        contains_filter = norm(args.contains) if args.contains else None
        shown = 0

        print("Talents with upgrade paths:")
        for ingredient_id in sorted(
            upgrade_map.keys(), key=lambda tid: tid_to_name.get(tid, str(tid))
        ):
            ingredient_name = tid_to_name.get(ingredient_id, str(ingredient_id))
            result_names = sorted(
                tid_to_name.get(rid, str(rid)) for rid in upgrade_map[ingredient_id]
            )
            if contains_filter:
                haystack = " ".join([ingredient_name] + result_names)
                if contains_filter not in norm(haystack):
                    continue
            print(f"- {ingredient_name} => {', '.join(result_names)}")
            shown += 1
        if shown == 0:
            print("- No talents matched the contains filter.")
        print(f"Total: {shown}")
        return 0

    talents, by_name = build_talent_indices(data)
    if not args.talent:
        print("Missing talent name. Use: talent <name> or talent --list-upgrades")
        return 1

    target = by_name.get(norm(args.talent))
    if not target:
        similar = [t["Name"] for t in talents if norm(args.talent) in norm(t["Name"])]
        print(f"Talent not found: {args.talent}")
        if similar:
            print("Similar:")
            print_list(sorted(similar)[:20])
        return 1

    talent_syn = data.get_raw("TalentSynthesis")
    talent_syn_tal = data.get_raw("TalentSynthesisTalent")
    tid_to_name = {t["TalentId"]: t["Name"] for t in talents}

    by_syn_id: Dict[int, List[int]] = {}
    for row in talent_syn_tal:
        by_syn_id.setdefault(row["TalentSynthesisId"], []).append(row["TalentId"])

    target_id = target["TalentId"]
    target_name = target["Name"]

    produces = [r for r in talent_syn if r.get("TalentResultId") == target_id]

    ingredient_syn_ids = {
        row["TalentSynthesisId"]
        for row in talent_syn_tal
        if row.get("TalentId") == target_id
    }
    upgrades = [r for r in talent_syn if r.get("TalentSynthesisId") in ingredient_syn_ids]

    print(f"Talent: {target_name}")
    print(f"TalentId: {target_id}")

    skill_rows = [r for r in data.get_raw("TalentSkill") if r.get("TalentId") == target_id]
    skill_by_id = {s["SkillId"]: s["Name"] for s in data.get_raw("Skill")}

    print("Can be made from:")
    if not produces:
        print("- No synthesis recipes found.")
    else:
        for row in sorted(produces, key=lambda r: r.get("TalentSynthesisId", 0)):
            syn_id = row["TalentSynthesisId"]
            req = [tid_to_name.get(tid, str(tid)) for tid in by_syn_id.get(syn_id, [])]
            print(f"- {' + '.join(req)} => {target_name}")

    print("Can upgrade into:")
    if not upgrades:
        print("- No synthesis recipes use this talent as an ingredient.")
    else:
        for row in sorted(
            upgrades, key=lambda r: tid_to_name.get(r.get("TalentResultId"), "")
        ):
            syn_id = row["TalentSynthesisId"]
            req = [tid_to_name.get(tid, str(tid)) for tid in by_syn_id.get(syn_id, [])]
            result_name = tid_to_name.get(
                row.get("TalentResultId"), str(row.get("TalentResultId"))
            )
            print(f"- {' + '.join(req)} => {result_name}")

    print("Provides skills:")
    if not skill_rows:
        print("- No skill rows found for this talent.")
    else:
        for row in sorted(
            skill_rows,
            key=lambda r: (r.get("Points", 0), skill_by_id.get(r.get("SkillId"), "")),
        ):
            points = row.get("Points", "?")
            skill_name = skill_by_id.get(row.get("SkillId"), str(row.get("SkillId")))
            print(f"- {points} pts: {skill_name}")
    return 0


def cmd_refresh(args: argparse.Namespace, data: Data) -> int:
    _ = args
    for filename in RAW_FILES.values():
        load_json("raw", filename, True, 0)
    for filename in COMPUTED_FILES.values():
        load_json("computed", filename, True, 0)
    print("Cache refreshed.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="DQM3 synthesis/talent/location lookup helper")
    p.add_argument(
        "--refresh",
        action="store_true",
        help="Force refresh cache before command",
    )
    p.add_argument(
        "--ttl-hours",
        type=int,
        default=24,
        help="Cache TTL in hours (default: 24)",
    )

    sub = p.add_subparsers(dest="cmd", required=True)

    s_mon = sub.add_parser("monster", help="Show monster metadata")
    s_mon.add_argument("name")

    s_mons = sub.add_parser("monsters", help="List monsters with optional filters")
    s_mons.add_argument("--family", help='Filter by family (e.g. "Demon", "Nature", "Material")')
    s_mons.add_argument("--rank", help='Filter by rank (e.g. "S", "A", "B")')
    s_mons.add_argument("--name", help="Filter by partial monster name")
    s_mons.add_argument(
        "--named-only",
        action="store_true",
        help="Exclude family placeholder entries like 'Demon Family (S)'",
    )

    s_sr = sub.add_parser("synth-result", help="Show recipes that produce a result")
    s_sr.add_argument("result")

    s_su = sub.add_parser("synth-uses", help="Show recipes where a monster is a parent")
    s_su.add_argument("monster")
    s_su.add_argument("--limit", type=int, default=25)

    s_ep = sub.add_parser(
        "evolution-path",
        help="Show recursive child synthesis paths from a monster",
    )
    s_ep.add_argument("monster")
    s_ep.add_argument("--depth", type=int, default=3, help="Recursion depth (default: 3)")
    s_ep.add_argument(
        "--max-lines",
        type=int,
        default=80,
        help="Cap output lines to keep results readable (default: 80)",
    )
    s_ep.add_argument(
        "--include-family",
        action="store_true",
        help="Include generic Family-rank recipes in chain output",
    )

    s_loc = sub.add_parser("locations", help="Show scout locations for a monster")
    s_loc.add_argument("monster")

    s_tal = sub.add_parser("talent", help="Show talent recipes and upgrade paths")
    s_tal.add_argument("talent", nargs="?")
    s_tal.add_argument(
        "--list-upgrades",
        action="store_true",
        help="List all talents that can synthesize into upgraded talents",
    )
    s_tal.add_argument(
        "--contains",
        help="Filter list-upgrades results by text (matches ingredient or result talent names)",
    )

    sub.add_parser("refresh-cache", help="Refresh local JSON cache")
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    data = Data(refresh=args.refresh, ttl_seconds=max(1, args.ttl_hours) * 3600)

    handlers = {
        "monster": cmd_monster,
        "monsters": cmd_monsters,
        "synth-result": cmd_synth_result,
        "synth-uses": cmd_synth_uses,
        "evolution-path": cmd_evolution_path,
        "locations": cmd_locations,
        "talent": cmd_talent,
        "refresh-cache": cmd_refresh,
    }

    try:
        return handlers[args.cmd](args, data)
    except urllib.error.URLError as exc:
        print(f"Network error: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("Interrupted.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
