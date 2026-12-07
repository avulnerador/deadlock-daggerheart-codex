#!/usr/bin/env python3
"""
Download official Deadlock localization & hero/ability JSON from deadlock-wiki/deadlock-data
and build data/official_ptbr_abilities.json mapping all 44 heroes' 4 abilities (EN -> official PT-BR).
"""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
CODEX_FILE = DATA_DIR / "heroes_codex.json"

BASE_URL = "https://raw.githubusercontent.com/deadlock-wiki/deadlock-data/master/data"
FILES = {
    "deadlock_brazilian.json": f"{BASE_URL}/localizations/brazilian.json",
    "deadlock_english.json": f"{BASE_URL}/localizations/english.json",
    "deadlock_hero_data.json": f"{BASE_URL}/json/hero-data.json",
    "deadlock_ability_data.json": f"{BASE_URL}/json/ability-data.json",
}

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"


def download_if_needed(url: str, dest: Path) -> None:
    if dest.exists() and dest.stat().st_size > 1000:
        return
    print(f"Downloading {url}...")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        dest.write_bytes(resp.read())


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for fname, url in FILES.items():
        download_if_needed(url, DATA_DIR / fname)

    ptbr = json.loads((DATA_DIR / "deadlock_brazilian.json").read_text(encoding="utf-8"))
    en = json.loads((DATA_DIR / "deadlock_english.json").read_text(encoding="utf-8"))
    hero_data = json.loads((DATA_DIR / "deadlock_hero_data.json").read_text(encoding="utf-8"))
    ability_data = json.loads((DATA_DIR / "deadlock_ability_data.json").read_text(encoding="utf-8"))

    codex = json.loads(CODEX_FILE.read_text(encoding="utf-8"))

    by_en_name: dict[str, tuple[str, dict]] = {}
    for hkey, hobj in hero_data.items():
        if not isinstance(hobj, dict):
            continue
        disp = en.get(hkey) or en.get(f"{hkey}:n") or hobj.get("Name") or ""
        if disp:
            by_en_name[disp.strip().lower()] = (hkey, hobj)

    result: dict[str, dict] = {}
    missing: list[str] = []

    for hero in codex:
        slug = hero["slug"]
        name = hero["name"]
        match = by_en_name.get(name.lower())
        if not match:
            for hkey, hobj in hero_data.items():
                if not isinstance(hobj, dict):
                    continue
                if hobj.get("Name", "").lower() == name.lower() or en.get(hkey, "").lower() == name.lower():
                    match = (hkey, hobj)
                    break

        if not match:
            missing.append(f"{slug} (hero not found)")
            continue

        hkey, hobj = match
        bound = hobj.get("BoundAbilities", {})
        abilities_list = []

        for slot in ("1", "2", "3", "4"):
            entry = bound.get(slot)
            if not entry:
                missing.append(f"{slug}:slot_{slot}")
                continue
            ab_key = entry["Key"] if isinstance(entry, dict) else str(entry)
            en_name = (entry.get("Name") if isinstance(entry, dict) else None) or en.get(ab_key) or ab_key
            pt_name = ptbr.get(ab_key) or ""
            if not pt_name:
                for cand in (ab_key.lower(), f"{ab_key}:n"):
                    if cand in ptbr:
                        pt_name = ptbr[cand]
                        break
            if not pt_name:
                missing.append(f"{slug}:{ab_key} (en={en_name})")
            abilities_list.append(
                {
                    "slot": slot,
                    "ability_key": ab_key,
                    "en": en_name,
                    "pt_br": pt_name,
                    "pt_br_desc": ptbr.get(f"{ab_key}_desc", ""),
                    "pt_br_quip": ptbr.get(f"{ab_key}_quip", ""),
                }
            )

        result[slug] = {
            "name": name,
            "hero_key": hkey,
            "pt_br_hero_name": ptbr.get(hkey, name),
            "abilities": abilities_list,
        }

    out = DATA_DIR / "official_ptbr_abilities.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {out} ({len(result)} heroes)")
    print(f"Missing entries ({len(missing)}): {missing}\n")

    print("=== AUDIT TABLE (44 HEROES) ===")
    for slug, info in result.items():
        pts = [f"{a['en']} -> {a['pt_br']}" for a in info["abilities"]]
        print(f"  {info['name']} ({slug}): " + " | ".join(pts))


if __name__ == "__main__":
    main()
