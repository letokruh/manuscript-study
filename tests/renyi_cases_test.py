"""Founder cases 4 and 5 on the renyi example, checked from its files (no scan, no build needed).
Run: python -I tests/renyi_cases_test.py"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from structure import systems, doubt_bars

ex = ROOT / "examples/renyi"
cfg = json.loads((ex / "study.json").read_text())
piece_sys = {p["slug"]: systems([ex / f for f in p["abc"]]) for p in cfg["pieces"]}

# case 4: 13 doubts remain, each with a Slovak reason keyed slug#n
reasons = json.loads((ex / "abc/doubts-sk.json").read_text())
keys = {f"{slug}#{i}" for slug, ss in piece_sys.items() for i, _ in enumerate(doubt_bars(ss))}
assert len(keys) == 13, len(keys)
assert set(reasons) == keys, set(reasons) ^ keys
assert all(r.strip() for r in reasons.values())
print("doubts: 13 with reasons")

# case 5: 19 systems carry hand barlines (one more x than bars each); page 4 skips the stave at y 1555
override = cfg["bars"]["override"]
assert len(override) == 19, len(override)
bars = {(s["page"], s["system"]): s["bars"] for ss in piece_sys.values() for s in ss}
for key, xs in override.items():
    page, system = map(int, key.split(":"))
    assert len(xs) == bars[(page, system)] + 1, (key, len(xs), bars[(page, system)])
    assert xs == sorted(xs), key
assert cfg["bars"]["skip_staves"] == {"4": [1555]}
print("barlines: ok")
