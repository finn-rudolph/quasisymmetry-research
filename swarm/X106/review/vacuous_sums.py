"""Referee scan: in every X106 checkSum data module, list identities that hold for any data.

An identity [(a1, b1), ...] is flagged if, after dropping products with an empty CPoly factor, at most one
product is left and it has an empty factor (1 * 0 = 0), or nothing is left, or two products share the same
named factor with opposite unit multipliers (p - p = 0)."""
import re
import sys
from pathlib import Path

LEAN = Path(__file__).resolve().parents[3] / "lean"
mods = sys.argv[1:] or ["NZeroC2Lifts", "NZeroC7Axis", "NZeroVertex135", "NZeroVertex123", "M164ConicRows",
                        "M164RowDivision", "M164Norms", "M164LineDivision"]
for mod in mods:
    s = (LEAN / "QS/Data" / f"{mod}.lean").read_text()
    chunks = {}
    for m in re.finditer(r"def (p\d+)_(\d+) : CPoly :=\n  (\[.*?\])\n\n", s, re.S):
        chunks.setdefault(m[1], []).append(m[3].strip())
    empty = {p for p, cs in chunks.items() if all(c == "[]" for c in cs)}
    unit = {p: cs[0] for p, cs in chunks.items() if len(cs) == 1 and re.fullmatch(
        r"\[\((Int\.ofNat \(nat_lit 1\)|Int\.negSucc \(nat_lit 0\)), nat_lit 0\)\]", cs[0])}
    total, flagged = 0, []
    for m in re.finditer(r"-- (.*)\ndef (sum\d+) : List \(CPoly × CPoly\) := (\[.*\])", s):
        total += 1
        label, name, pairs = m[1], m[2], re.findall(r"\((p\d+), (p\d+)\)", m[3])
        live = [(a, b) for a, b in pairs if a not in empty and b not in empty]
        why = None
        if not live:
            why = "every product has an empty factor"
        elif len(live) == 2 and live[0][1] == live[1][1] and {live[0][0], live[1][0]} <= set(unit) \
                and unit[live[0][0]] != unit[live[1][0]]:
            why = "p - p with the same stored p"
        if why:
            flagged.append(f"  {name} ({label}): {pairs}: {why}")
    print(f"{mod}: {total} identities, {len(flagged)} vacuous")
    print("\n".join(flagged)) if flagged else None
