import re
from pathlib import Path

data_dir = Path(r"C:\Users\danie\.gemini\antigravity\scratch\deadlock-daggerheart-codex\data")
txt = (data_dir / "citadel_heroes_english.txt").read_text(encoding="utf-8-sig")
names = (data_dir / "citadel_gc_hero_names_english.txt").read_text(encoding="utf-8-sig")

print("=== HERO NAMES ===")
for m in re.finditer(r'"(hero_[^"]+:n)"\s+"([^"]+)"', names):
    print(f"  {m.group(1)} -> {m.group(2)}")

print("\n=== LORE KEYS ===")
for m in re.finditer(r'"(hero_[^"]*_lore)"\s+"((?:\\.|[^"\\])*)"', txt):
    val = m.group(2).replace("\\n", " ")[:120]
    print(f"  {m.group(1)}: {val}...")

print("\n=== PLAYSTYLE KEYS ===")
for m in re.finditer(r'"(hero_[^"]*_playstyle)"\s+"((?:\\.|[^"\\])*)"', txt):
    print(f"  {m.group(1)}: {m.group(2)}")
