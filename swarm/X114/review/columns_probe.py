"""Referee probe (X114 light review): for each C5 certificate, which columns occur in some
kernel-built row, and how many relations meet at least one row with a nonempty pair list.
Reads the generated Lean data only (local codes of jets, relation columns)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def deg(m):
    return m % 256 + (m // 256) % 256 + m // 65536


COLS = [a + 256*s + 65536*h for h in range(5) for s in range(5-h) for a in range(5-h-s)]


def parse(path):
    text = path.read_text()
    jets = {}
    for name, body in re.findall(r"def (jet\d) : Jet := ⟨\[(.*?)\], \d+⟩\n", text, re.S):
        jets[name] = [int(m) for m in re.findall(r"^\s*\((\d+), \[", body, re.M)]
    certs = {}
    for name, body in re.findall(r"def (cert\d) : Certificate where\n(.*?)prime := \d+", text, re.S):
        gens = re.search(r"generators := (.*)\n", body).group(1)
        extra = [int(x) for x in re.findall(r"\(\((\d+), \[\(1,0\)\]\)\)|⟨\[\((\d+), \[\(1,0\)\]\)\]", gens) for x in x if x]
        pivots = eval(re.search(r"pivots := (\[.*?\])", body).group(1))
        rels = []
        for col, rest in re.findall(r"⟨(\d+), \[.*?\], \[(.*?)\]⟩(?:,|\])", body, re.S):
            ws = [int(j) for j in re.findall(r"\((\d+), \[\(", rest)]
            rels.append((int(col), ws))
        certs[name] = (extra, pivots, rels)
    return jets, certs


for chart in "UV":
    jets, certs = parse(ROOT / f"lean/QS/Data/CertBranchRank{chart}.lean")
    print(f"chart {chart}: {len(jets)} jets, local terms per jet {[len(v) for v in jets.values()]}")
    for name, (extra, pivots, rels) in sorted(certs.items()):
        gens = list(jets.values()) + [[e] for e in extra]
        rows = []
        for g in gens:
            for b in COLS:
                r = {m + b for m in g if deg(m) + deg(b) <= 4}
                if r:
                    rows.append(r)
        seen = set().union(*rows)
        free = [c for c in COLS if c not in pivots]
        absent = [c for c in free if c not in seen]
        relcols = [c for c, _ in rels]
        exercised = sum(1 for c, ws in rels if any((c in r) or any(w in r for w in ws) for r in rows))
        with_diag = sum(1 for c, ws in rels if any(c in r for r in rows))
        print(f"  {name}: rank {len(pivots)}, nonempty rows {len(rows)}, relations {len(rels)} "
              f"(match free columns: {relcols == free}), free columns absent from every row {len(absent)}, "
              f"relations meeting a row {exercised}, relations whose column occurs {with_diag}")
