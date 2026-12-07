#!/usr/bin/env python3
"""
Assemble HEROES_PART_1..4 into data/heroes_codex.json sorted alphabetically.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from data_part1 import HEROES_PART_1
from data_part2 import HEROES_PART_2
from data_part3 import HEROES_PART_3
from data_part4 import HEROES_PART_4


def main() -> None:
    all_heroes = HEROES_PART_1 + HEROES_PART_2 + HEROES_PART_3 + HEROES_PART_4
    all_heroes.sort(key=lambda h: h["name"].lower())

    out = ROOT / "data" / "heroes_codex.json"
    out.write_text(json.dumps(all_heroes, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Assembled {len(all_heroes)} heroes into {out}")


if __name__ == "__main__":
    main()
