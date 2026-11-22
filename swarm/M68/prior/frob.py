"""M68 prior-art test, part 1: Frobenius cycle types of the stage-9 cover (CORE10's core[0..4]) at random F_p-points.

For each random (h0, g0, s0) in F_p^3 with h0 g0 s0 != 0: vdim of the fibre (msolve -g 1), and the eliminating
polynomial of a random linear form u of the 5 unknowns (msolve -P 1 with u the last variable; we check that msolve's
separating form is u).  When deg = vdim = generic degree and the eliminant is squarefree, the fibre is reduced, u
separates it, and the factor degrees are the cycle type of the Frobenius at that point (Dedekind / Chebotarev).
Output: one line per point (JSON), then nothing else; the analysis is frob_analyse.py.

usage: python swarm/M68/prior/frob.py p N seed workers WORKDIR > out.jsonl
Last updated 2026-11-22 10:45 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json, random, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L

p, N, seed, NW, WORK = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
os.makedirs(WORK, exist_ok=True)


def work(arg):
    k, pt, lin = arg
    t0 = time.time()
    F = L.spec(pt, p)
    tag = '%d_%d_%d' % (p, seed, k)
    vd = L.vdim(F, p, WORK, tag)
    txt, rc, dt = L.eliminant(F, p, WORK, tag, lin)
    el = L.parse_elim(txt, p)
    rec = {'pt': pt, 'lin': lin, 'vdim': vd, 'rc': rc}
    if el is None or el[0] == 'form':
        rec['elim'] = None if el is None else 'form %s' % el[1]
        rec['head'] = txt[:120]
    else:
        d, co = el
        pat, sq, mult = L.pattern(co, p)
        rec.update(deg=d, sqfree=sq, pattern=pat, mult=mult)
    rec['sec'] = round(time.time() - t0, 3)
    return rec


if __name__ == '__main__':
    rnd = random.Random(seed)
    args = []
    for k in range(N):
        pt = tuple(rnd.randrange(1, p) for _ in range(3))
        lin = [rnd.randrange(1, p) for _ in range(5)]
        args.append((k, pt, lin))
    with Pool(NW) as pool:
        for rec in pool.imap(work, args):
            print(json.dumps(rec), flush=True)
