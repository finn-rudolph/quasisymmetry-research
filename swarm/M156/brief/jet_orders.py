"""First test for M156: the highest derivative order of Q, Qb (Bishop jets Q_j = Q^(j)) and the
profile constants that occur in the level-3..5 rows (M145's Theorem (H): C3, L4_W11, L4_H03..H30, L5_W12,
L5_W21, L5_H04..H40). Reads swarm/X64/lane/polys/C3.txt and swarm/X73/brief/res_L45.json (the files
M145's checker matches exactly). Prints, per row: max j with Q_j or Qb_j present, the set of constants.
"""
import json, re, sys, hashlib, pathlib

root = pathlib.Path(__file__).resolve().parents[3]
c3p = root / "swarm/X64/lane/polys/C3.txt"
l45p = root / "swarm/X73/brief/res_L45.json"
for p in (c3p, l45p):
    print(p.relative_to(root), hashlib.sha256(p.read_bytes()).hexdigest())

def jets_from_names(names):
    js = [int(m.group(2)) for n in names for m in [re.fullmatch(r"(Q|Qb)(\d+)", n)] if m]
    return max(js) if js else None

consts = {"hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"}
rows = {}
txt = c3p.read_text()
names = set(re.findall(r"[A-Za-z]+\d*", txt))
rows["C3"] = names
data = json.loads(l45p.read_text())
for key, terms in data.items():
    nm = set()
    for coef_num, coef_den, mono in terms:
        for v, e in mono:
            nm.add(v)
    rows[key] = nm
other = set()
for key, nm in rows.items():
    j = jets_from_names(nm)
    cs = sorted(nm & consts)
    other |= nm - consts - {n for n in nm if re.fullmatch(r"(Q|Qb)\d+", n)}
    print(f"{key:8s} max Q-jet order {j}   constants {cs}")
print("other variables:", sorted(other))
print("JET ORDER TEST DONE")
