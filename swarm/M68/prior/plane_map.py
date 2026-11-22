"""M68 prior-art test, part 2: the degeneracy of the stage-9 fibre at every point (1, g0, s0), g0 s0 != 0, of the
plane h0 = 1 mod p.  The escape (non-properness) locus D, where vdim < 536, is a cone (checked at three points mod
1009: vdim is constant along each ray, `scaling_check.txt`), so this plane shows all of D outside h0 = 0.
Per point: vdim (msolve -g 1) and the degree and squarefreeness of the eliminant of a random linear form
(msolve -P 1): 'gen' (vdim = deg = 536, squarefree), 'esc' (vdim < 536), 'nonred' (vdim = 536, eliminant of
smaller degree or not squarefree), 'NA'.
usage: python swarm/M68/prior/plane_map.py p workers WORKDIR > out.jsonl
Last updated 2026-11-22 10:58 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json, random
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L

p, NW, WORK = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
os.makedirs(WORK, exist_ok=True)


def work(pt):
    rnd = random.Random(hash(pt))
    F = L.spec(pt, p)
    tag = 'pm%d_%d_%d_%d' % (p, *pt)
    vd = L.vdim(F, p, WORK, tag)
    lin = [rnd.randrange(1, p) for _ in range(5)]
    txt, rc, dt = L.eliminant(F, p, WORK, tag, lin)
    el = L.parse_elim(txt, p)
    deg = sq = None
    if el is not None and el[0] != 'form':
        deg = el[0]
        sq = L.pattern(el[1], p)[1]
    if vd is None:
        kind = 'NA'
    elif vd < 536:
        kind = 'esc'
    elif vd == 536 and deg == 536 and sq:
        kind = 'gen'
    elif vd == 536:
        kind = 'nonred'
    else:
        kind = 'big'
    return {'pt': pt, 'vdim': vd, 'deg': deg, 'sqfree': sq, 'kind': kind}


if __name__ == '__main__':
    pts = [(1, g, s) for g in range(1, p) for s in range(1, p)]
    with Pool(NW) as pool:
        for rec in pool.imap(work, pts, chunksize=4):
            print(json.dumps(rec), flush=True)
