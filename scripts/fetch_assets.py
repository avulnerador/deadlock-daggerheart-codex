#!/usr/bin/env python3
"""
Download Deadlock localization files from SteamDatabase/GameTracking-Deadlock,
download all 44 hero portraits + backdrop from cdn.deadlock.wiki,
and extract raw hero lore/playstyle/tags/abilities into data/raw_heroes_extracted.json.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
IMG_DIR = ROOT / "assets" / "images" / "heroes"

HEROES = [
    ("abrams", "Abrams", "Abrams"),
    ("apollo", "Apollo", "Apollo"),
    ("baba", "Baba", "Baba"),
    ("bebop", "Bebop", "Bebop"),
    ("billy", "Billy", "Billy"),
    ("calico", "Calico", "Calico"),
    ("celeste", "Celeste", "Celeste"),
    ("deadman-danny", "Deadman Danny", "Deadman_Danny"),
    ("the-doorman", "The Doorman", "The_Doorman"),
    ("drifter", "Drifter", "Drifter"),
    ("dynamo", "Dynamo", "Dynamo"),
    ("graves", "Graves", "Graves"),
    ("grey-talon", "Grey Talon", "Grey_Talon"),
    ("haze", "Haze", "Haze"),
    ("holliday", "Holliday", "Holliday"),
    ("infernus", "Infernus", "Infernus"),
    ("ivy", "Ivy", "Ivy"),
    ("kelvin", "Kelvin", "Kelvin"),
    ("lady-geist", "Lady Geist", "Lady_Geist"),
    ("lash", "Lash", "Lash"),
    ("mcginnis", "McGinnis", "McGinnis"),
    ("mina", "Mina", "Mina"),
    ("mirage", "Mirage", "Mirage"),
    ("mo-krill", "Mo & Krill", "Mo_%26_Krill"),
    ("nurse-harrow", "Nurse Harrow", "Nurse_Harrow"),
    ("paige", "Paige", "Paige"),
    ("paradox", "Paradox", "Paradox"),
    ("pocket", "Pocket", "Pocket"),
    ("rat-king", "Rat King", "Rat_King"),
    ("rem", "Rem", "Rem"),
    ("seven", "Seven", "Seven"),
    ("shiv", "Shiv", "Shiv"),
    ("silver", "Silver", "Silver"),
    ("sinclair", "Sinclair", "Sinclair"),
    ("solomon", "Solomon", "Solomon"),
    ("venator", "Venator", "Venator"),
    ("victor", "Victor", "Victor"),
    ("vindicta", "Vindicta", "Vindicta"),
    ("violet", "Violet", "Violet"),
    ("viscous", "Viscous", "Viscous"),
    ("vyper", "Vyper", "Vyper"),
    ("warden", "Warden", "Warden"),
    ("wraith", "Wraith", "Wraith"),
    ("yamato", "Yamato", "Yamato"),
]

STEAMDB_HEROES_URL = "https://raw.githubusercontent.com/SteamDatabase/GameTracking-Deadlock/master/game/citadel/resource/localization/citadel_heroes/citadel_heroes_english.txt"
STEAMDB_NAMES_URL = "https://raw.githubusercontent.com/SteamDatabase/GameTracking-Deadlock/master/game/citadel/resource/localization/citadel_gc_hero_names/citadel_gc_hero_names_english.txt"
BACKDROP_URL = "https://cdn.deadlock.wiki/Broadway_01.jpg"

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"


def download_bytes(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def download_file(url: str, dest: Path, min_bytes: int = 1000) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size >= min_bytes:
        return True
    try:
        data = download_bytes(url)
        if len(data) < min_bytes:
            return False
        dest.write_bytes(data)
        return True
    except (urllib.error.URLError, TimeoutError, OSError):
        return False


def clean_text(val: str) -> str:
    val = val.replace("\\n", "\n")
    val = re.sub(r"<br\s*/?>", " ", val, flags=re.IGNORECASE)
    val = re.sub(r"<[^>]+>", "", val)
    val = re.sub(r"\{g:[^}]*:'([^']+)'\}", r"\1", val)
    val = re.sub(r"\{[^}]+\}", "", val)
    val = re.sub(r"\s+", " ", val).strip()
    return val


def parse_vdf_tokens(text: str) -> dict[str, str]:
    tokens: dict[str, str] = {}
    pair_re = re.compile(r'^\s*"([^"]+)"\s+"((?:\\.|[^"\\])*)"', re.MULTILINE)
    for m in pair_re.finditer(text):
        key = m.group(1)
        val = m.group(2).replace('\\"', '"').replace("\\n", "\n").replace("\\t", " ")
        tokens[key] = val
    return tokens


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    IMG_DIR.mkdir(parents=True, exist_ok=True)

    heroes_txt = DATA_DIR / "citadel_heroes_english.txt"
    names_txt = DATA_DIR / "citadel_gc_hero_names_english.txt"

    if not heroes_txt.exists():
        print("Downloading citadel_heroes_english.txt...")
        heroes_txt.write_bytes(download_bytes(STEAMDB_HEROES_URL, timeout=30))
    if not names_txt.exists():
        print("Downloading citadel_gc_hero_names_english.txt...")
        names_txt.write_bytes(download_bytes(STEAMDB_NAMES_URL, timeout=30))

    backdrop_dest = ROOT / "assets" / "images" / "backdrop.jpg"
    ok_bg = download_file(BACKDROP_URL, backdrop_dest, min_bytes=5000)
    print(f"Backdrop downloaded: {ok_bg}")

    portrait_results: dict[str, str] = {}
    missing_portraits: list[str] = []

    for slug, display, wiki_name in HEROES:
        dest = IMG_DIR / f"{slug}.png"
        candidates = [
            f"https://cdn.deadlock.wiki/{wiki_name}_vertical.png",
            f"https://cdn.deadlock.wiki/{wiki_name}_card.png",
            f"https://cdn.deadlock.wiki/{wiki_name}.png",
            f"https://cdn.deadlock.wiki/thumb/{wiki_name}_vertical.png/300px-{wiki_name}_vertical.png",
        ]
        saved = False
        used_url = ""
        for url in candidates:
            if download_file(url, dest, min_bytes=1500):
                saved = True
                used_url = url
                break
        if saved:
            portrait_results[slug] = used_url
        else:
            missing_portraits.append(slug)
        print(f"  [{slug}] {'OK' if saved else 'MISSING'} -> {used_url or 'none'}")

    heroes_raw = heroes_txt.read_text(encoding="utf-8-sig", errors="replace")
    names_raw = names_txt.read_text(encoding="utf-8-sig", errors="replace")
    hero_tokens = parse_vdf_tokens(heroes_raw)
    name_tokens = parse_vdf_tokens(names_raw)

    # Map display name -> internal codename (hero_<codename>)
    codename_by_display: dict[str, str] = {}
    for k, v in name_tokens.items():
        if k.startswith("hero_") and k.endswith(":n") and not k.endswith("_search:n"):
            codename = k[len("hero_"):-2]
            codename_by_display[v.strip().lower()] = codename

    # Also scan section headers in citadel_heroes_english.txt
    section_blocks = re.split(r"//-+\s*\n\s*//\s*Hero[^\n]*\n\s*//-+", heroes_raw)

    extracted: dict[str, dict] = {}
    for slug, display, wiki_name in HEROES:
        codename = codename_by_display.get(display.lower(), "")
        if not codename:
            # fallback lookup
            for k, v in name_tokens.items():
                if v.strip().lower() == display.lower() and k.startswith("hero_"):
                    codename = k.replace("hero_", "").split(":")[0].replace("_search", "")
                    break

        lore_raw = hero_tokens.get(f"hero_{codename}_lore", "") if codename else ""
        playstyle_raw = hero_tokens.get(f"hero_{codename}_playstyle", "") if codename else ""

        # Tags: Citadel_<Name>_HeroTag_1..3
        tag_prefix_candidates = [
            display.replace(" ", "").replace("&", ""),
            display.replace(" ", "_"),
            codename.title() if codename else "",
        ]
        tags = []
        for pref in tag_prefix_candidates:
            if not pref:
                continue
            found = [
                hero_tokens.get(f"Citadel_{pref}_HeroTag_{i}", "")
                for i in (1, 2, 3)
                if hero_tokens.get(f"Citadel_{pref}_HeroTag_{i}")
            ]
            if found:
                tags = found
                break

        extracted[slug] = {
            "slug": slug,
            "name": display,
            "wiki_name": wiki_name,
            "codename": codename,
            "portrait_source": portrait_results.get(slug, ""),
            "tags": tags,
            "playstyle": clean_text(playstyle_raw),
            "lore": lore_raw.strip(),
        }

    # Extract all ability titles + quips + descriptions keyed by codename hints
    abilities_dump: dict[str, dict] = {}
    for k, v in hero_tokens.items():
        if k.startswith("citadel_ability_") and not any(
            k.endswith(suf)
            for suf in ("_quip", "_desc", "_t1_desc", "_t2_desc", "_t3_desc", "_header", "_postvalue_label", "_label")
        ):
            if "/" in k or "modifier" in k:
                continue
            abilities_dump[k] = {
                "name": clean_text(v),
                "quip": clean_text(hero_tokens.get(f"{k}_quip", "")),
                "desc": clean_text(hero_tokens.get(f"{k}_desc", "")),
            }

    out_path = DATA_DIR / "raw_heroes_extracted.json"
    out_path.write_text(
        json.dumps(
            {
                "heroes": extracted,
                "missing_portraits": missing_portraits,
                "abilities_catalog": abilities_dump,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    print(f"\nSaved {out_path}")
    print(f"Missing portraits ({len(missing_portraits)}): {missing_portraits}")
    missing_lore = [s for s, d in extracted.items() if not d["lore"]]
    print(f"Heroes missing SteamDB lore ({len(missing_lore)}): {missing_lore}")


if __name__ == "__main__":
    main()
