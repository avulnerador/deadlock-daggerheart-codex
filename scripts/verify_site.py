#!/usr/bin/env python3
"""
Automated integrity & Daggerheart SRD math validator for deadlock-daggerheart-codex.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "heroes_codex.json"
OFFICIAL_FILE = ROOT / "data" / "official_ptbr_abilities.json"

REQUIRED_SLUGS = {
    "abrams", "apollo", "baba", "bebop", "billy", "calico", "celeste",
    "deadman-danny", "the-doorman", "drifter", "dynamo", "graves",
    "grey-talon", "haze", "holliday", "infernus", "ivy", "kelvin",
    "lady-geist", "lash", "mcginnis", "mina", "mirage", "mo-krill",
    "nurse-harrow", "paige", "paradox", "pocket", "rat-king", "rem",
    "seven", "shiv", "silver", "sinclair", "solomon", "venator",
    "victor", "vindicta", "violet", "viscous", "vyper", "warden",
    "wraith", "yamato",
}

SRD_BOUNDS = {
    1: {"diff": (8, 15), "major": (4, 10), "severe": (9, 17), "hp": (3, 10), "stress": (2, 6), "atk": (-1, 3)},
    2: {"diff": (11, 17), "major": (8, 15), "severe": (16, 28), "hp": (4, 11), "stress": (3, 7), "atk": (1, 4)},
    3: {"diff": (14, 20), "major": (15, 24), "severe": (26, 40), "hp": (5, 12), "stress": (3, 7), "atk": (2, 5)},
    4: {"diff": (17, 23), "major": (21, 32), "severe": (38, 56), "hp": (6, 14), "stress": (4, 8), "atk": (3, 6)},
}


def main() -> None:
    errors: list[str] = []

    if not DATA_FILE.exists():
        raise SystemExit(f"Missing {DATA_FILE}")

    heroes = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    official = json.loads(OFFICIAL_FILE.read_text(encoding="utf-8")) if OFFICIAL_FILE.exists() else {}
    slugs = {h["slug"] for h in heroes}

    if len(heroes) != 44:
        errors.append(f"Expected 44 heroes, got {len(heroes)}")
    if slugs != REQUIRED_SLUGS:
        errors.append(f"Slug mismatch! Missing={REQUIRED_SLUGS - slugs}, Extra={slugs - REQUIRED_SLUGS}")

    backdrop = ROOT / "assets" / "images" / "backdrop.jpg"
    if not backdrop.exists() or backdrop.stat().st_size < 5000:
        errors.append("Missing or invalid backdrop.jpg")

    for h in heroes:
        s = h["slug"]
        img = ROOT / h["image"]
        if not img.exists() or img.stat().st_size < 1500:
            errors.append(f"[{s}] Missing/small image: {img}")

        html_page = ROOT / "personagens" / f"{s}.html"
        if not html_page.exists():
            errors.append(f"[{s}] Missing HTML page: {html_page}")

        for field in ("name", "medieval_title", "quote", "faction", "campaign_role", "lore_original", "lore_medieval"):
            if not str(h.get(field, "")).strip():
                errors.append(f"[{s}] Empty field: {field}")

        conns = h.get("connections", [])
        if len(conns) < 2:
            errors.append(f"[{s}] Fewer than 2 connections ({len(conns)})")
        for c in conns:
            if c["target_slug"] not in REQUIRED_SLUGS:
                errors.append(f"[{s}] Invalid connection target: {c['target_slug']}")
            if c["target_slug"] == s:
                errors.append(f"[{s}] Self connection")

        dh = h["daggerheart"]
        tier = dh["tier"]
        if tier not in SRD_BOUNDS:
            errors.append(f"[{s}] Invalid tier {tier}")
        else:
            b = SRD_BOUNDS[tier]
            if not (b["diff"][0] <= dh["difficulty"] <= b["diff"][1]):
                errors.append(f"[{s}] Tier {tier} difficulty out of range: {dh['difficulty']}")
            if not (b["major"][0] <= dh["threshold_major"] <= b["major"][1]):
                errors.append(f"[{s}] Tier {tier} major threshold out of range: {dh['threshold_major']}")
            if not (b["severe"][0] <= dh["threshold_severe"] <= b["severe"][1]):
                errors.append(f"[{s}] Tier {tier} severe threshold out of range: {dh['threshold_severe']}")
            if dh["threshold_major"] >= dh["threshold_severe"]:
                errors.append(f"[{s}] major >= severe")
            if not (b["hp"][0] <= dh["hp"] <= b["hp"][1]):
                errors.append(f"[{s}] Tier {tier} HP out of range: {dh['hp']}")
            if not (b["stress"][0] <= dh["stress"] <= b["stress"][1]):
                errors.append(f"[{s}] Tier {tier} Stress out of range: {dh['stress']}")
            if not (b["atk"][0] <= dh["atk_bonus"] <= b["atk"][1]):
                errors.append(f"[{s}] Tier {tier} ATK out of range: {dh['atk_bonus']}")

        if len(dh.get("features", [])) < 4:
            errors.append(f"[{s}] Fewer than 4 features")

        if s in official:
            expected_pts = [a["pt_br"] for a in official[s]["abilities"]]
            feat_names = [f["name"] for f in dh.get("features", [])]
            for pt_name in expected_pts:
                if pt_name not in feat_names:
                    errors.append(f"[{s}] Missing exact official PT-BR ability: {pt_name!r} (has {feat_names})")
            en_to_pt = {a["en"].lower(): a["pt_br"] for a in official[s]["abilities"]}
            for f in dh.get("features", []):
                src = f.get("source_ability", "").strip()
                if src:
                    exp = en_to_pt.get(src.lower())
                    if exp and f["name"] != exp:
                        errors.append(f"[{s}] Feature name {f['name']!r} != official PT-BR {exp!r} for {src!r}")

        obs = h.get("gm_observations", {})
        if not obs.get("non_combat_use") or len(obs.get("world_hooks", [])) < 2 or not obs.get("encounter_tip"):
            errors.append(f"[{s}] Incomplete gm_observations")

    # Verify all relative href/src links in index.html + 44 pages
    all_pages = [ROOT / "index.html"] + [ROOT / "personagens" / f"{s}.html" for s in sorted(REQUIRED_SLUGS)]
    link_re = re.compile(r'(?:href|src)="([^"]+)"')
    for page in all_pages:
        if not page.exists():
            continue
        content = page.read_text(encoding="utf-8")
        for m in link_re.finditer(content):
            ref = m.group(1)
            if ref.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = (page.parent / ref).resolve()
            if not target.exists():
                errors.append(f"[{page.name}] Broken relative link: {ref}")

    if errors:
        print("VALIDATION FAILED:")
        for e in errors[:50]:
            print("  -", e)
        raise SystemExit(1)

    print("ALL CHECKS PASSED: 44/44 heroes, SRD math, portraits, HTML pages, and zero broken links.")


if __name__ == "__main__":
    main()
