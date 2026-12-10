#!/usr/bin/env bash
# Referee: the lane's generator reproduces its certificates, and its checker fails closed under three mutations.
# Works on a copy in $1 (default: a temporary directory); run from the worktree root:
#   bash swarm/X116/review/mutations.sh > swarm/X116/review/mutations.txt 2>&1
set -u
ROOT=$(pwd)
S=${1:-$(mktemp -d)}
fresh() {
  rm -rf "$S"; mkdir -p "$S/swarm/X116" "$S/lean/QS/Data" "$S/lean/QS/Statements" "$S/swarm/M146/attach/rows"
  cp "$ROOT"/swarm/X116/*.py "$ROOT"/swarm/X116/certificate_*.json "$S/swarm/X116/"
  cp "$ROOT/lean/QS/Data/TStar4.lean" "$S/lean/QS/Data/"
  cp "$ROOT/lean/QS/Statements/GermCellII.lean" "$S/lean/QS/Statements/"
  cp "$ROOT/swarm/M146/attach/rows/field.txt" "$S/swarm/M146/attach/rows/"
}
run() { SW_CORES=4-7 "$ROOT/swarm/sw" run X116 "$S/swarm/X116/$1" 2>&1 | tail -1; }

fresh; rm "$S"/swarm/X116/certificate_*.json
echo "== regenerate certificates with the lane's make_certificate.py"; run make_certificate.py >/dev/null
for c in Z C D; do cmp -s "$S/swarm/X116/certificate_$c.json" "$ROOT/swarm/X116/certificate_$c.json" \
  && echo "certificate_$c.json byte-identical" || echo "certificate_$c.json DIFFERS"; done

fresh; echo "== unmutated copy"; run check.py

fresh; echo "== mutation 1: the face on the hull of Z's first leaf doubled"
python3 - "$S/swarm/X116/certificate_Z.json" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1])); leaf = d['tree']['children'][0]['children'][0]
leaf['faces']['F']['on_hull'] = 'L**2*b/32'; json.dump(d, open(sys.argv[1], 'w'), indent=1)
EOF
run check.py

fresh; echo "== mutation 2: one strict comparison witness of the leaf 'large spin' reweighted"
python3 - "$S/swarm/X116/certificate_Z.json" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1])); leaf = d['tree']['children'][2]['children'][2]['children'][0]
for c in leaf['faces']['F']['comparisons']:
    if len(c) == 1 and c[0]:
        c[0] = [[c[0][0][0], '2/3']] + c[0][1:]; break
json.dump(d, open(sys.argv[1], 'w'), indent=1)
EOF
run check.py

fresh; echo "== mutation 3: source term -1/4*ti of D_u, D_v (and A) changed to -9/32*ti in field.txt and the Lean tables"
sed -i 's/-1\/4\*ti-u\*v/-9\/32*ti-u*v/g' "$S/swarm/M146/attach/rows/field.txt"
python3 - "$S/lean/QS/Data/TStar4.lean" <<'EOF'
import re, sys
p = sys.argv[1]; s = open(p).read()
for name in ('D_u_terms0', 'D_v_terms0'):
    m = re.search(r'def ' + name + r' : List \(ℤ × ℕ\) :=\s*\[(.*?)\]', s, re.S)
    assert m.group(1).count('(-8, 8)') == 1
    s = s[:m.start(1)] + m.group(1).replace('(-8, 8)', '(-9, 8)') + s[m.end(1):]
open(p, 'w').write(s)
EOF
run check.py
rm -rf "$S"
