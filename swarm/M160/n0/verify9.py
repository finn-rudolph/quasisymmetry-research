"""M160: N = 0 from rows 0-8 alone (6H03, W12/i, W21/i with orders 0, 1, 2), in X89's form.

Regenerates the 24 universal rows (X89 generators.py, unchanged) and checks that rows 0-8 hash as in X89's
verify.txt, then runs every characteristic-0 check of X89 restricted to rows 0-8:
  Sec. 1-2  five boundary identities of rows 0-8 (lifts9.json; exact polynomial check inside lifts.corrected),
            integer minors bounding J_0 by length 42 at (3,5), (2,3) (state_minors9.json), local lengths of I_0;
  Sec. 3    symbolic four-jets at p_u, p_v over Q(t,c,d, profiles);
  Sec. 5    the axis layer at g = k = 0;
  Sec. 4-5  X89's collision_certificate unchanged: it reads only rows 0, 1, 2, 3, 4, 6, 7 (asserted here).
Run from the repository root: swarm/sw run M160 swarm/M160/n0/verify9.py"""
import gzip
import hashlib
import re

import common
from common import SUB, X89
import generators
import state_ranks9
import branch9
import axis9
import radial
import collision_certificate


def row_hashes():
    ref = {}
    for line in (X89/"verify.txt").read_text().splitlines():
        m = re.match(r"^(\d\d) (\S+) (\d) (\d+) ([0-9a-f]{64})$", line)
        if m:
            ref[int(m.group(1))] = m.group(5)
    for i in SUB:
        sha = hashlib.sha256()
        with gzip.open(generators.OUT/f"{i:02d}.gz", "rb") as f:
            for line in f:
                sha.update(line)
        assert sha.hexdigest() == ref[i], i
    print("rows", list(SUB), "hash as in X89 verify.txt", flush=True)


def guarded_collision():
    seen = set()
    original = radial.data

    def spy(i):
        seen.add(i)
        return original(i)
    radial.data = spy
    collision_certificate.main()
    radial.data = original
    print("collision certificate read rows", sorted(seen), flush=True)
    assert seen <= set(SUB)


if __name__ == "__main__":
    generators.main()
    row_hashes()
    state_ranks9.main()
    for centre in ("u", "v"):
        branch9.verify(centre)
    axis9.main()
    guarded_collision()
    print("All rows-0-8 checks finished.", flush=True)
