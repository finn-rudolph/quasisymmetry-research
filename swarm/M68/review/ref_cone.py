"""Referee of M68 (batch M68/M69/M73): is the escape locus D (stage-9 vdim < 536) a cone, and is the drop constant
along rays?  Points: the 15 F_p-rational poles of M68's trace on its random line mod 65521 (T4; P = P0 + t d), and the
five escape points of M68's 200-point sample mod 1009 (frob_p1009.jsonl).  At lam P for several lam: msolve vdim
(m68lib.vdim, CORE10 core[0..4]).  A cone gives vdim < 536 for every lam; a scale-invariant drop gives one value.
usage (from a copy of the repository root): python ref_cone.py WORKDIR"""
import sys, os, json
sys.path.insert(0, 'swarm/M68/prior')
import m68lib as L
W = sys.argv[1]; os.makedirs(W, exist_ok=True)
planes = {'h0=0': lambda h, g, s: h, 'g0=0': lambda h, g, s: g, 's0=0': lambda h, g, s: s,
          'h0=s0': lambda h, g, s: h - s, '4h0+5g0': lambda h, g, s: 4*h + 5*g, 'g0=2h0': lambda h, g, s: g - 2*h,
          '2h0+s0': lambda h, g, s: 2*h + s, '5g0=12h0': lambda h, g, s: 5*g - 12*h, '5g0=12s0': lambda h, g, s: 5*g - 12*s}
def on(P, p):
    return [n for n, f in planes.items() if f(*P) % p == 0]
d = json.load(open('swarm/M68/prior/line_trace_p65521.json'))
p = d['p']; P0, dd = d['P0'], d['d']
pts = [(p, tuple((a + t*b) % p for a, b in zip(P0, dd))) for t in d['trace']['den_roots']]
pts += [(1009, tuple(json.loads(l)['pt'])) for l in open('swarm/M68/prior/frob_p1009.jsonl') if json.loads(l)['vdim'] != 536]
for p, P in pts:
    lams = [1, 2, 3, 7, 12345, p - 1] if p == 65521 else [1, 2, 3, 5, 7, 11, 500, 1008]
    res = []
    for lam in lams:
        Q = tuple(lam * x % p for x in P)
        if min(Q) == 0:
            res.append((lam, 'coordinate plane')); continue
        res.append((lam, L.vdim(L.spec(Q, p), p, W, 'c%d' % lam)))
    vs = [v for _, v in res if isinstance(v, int)]
    if not vs:
        print('p %5d P %-22s on a coordinate plane (outside h0 g0 s0 != 0)' % (p, P), flush=True); continue   # None: positive-dimensional fibre (coordinate planes)
    print('p %5d P %-22s planes %-14s vdim along the ray %s  cone: %s  drop constant: %s' % (
        p, P, ','.join(on(P, p)) or '-', res, max(vs) < 536, len(set(vs)) == 1), flush=True)
