import sys, time
sys.argv = ['x'] + sys.argv[1:]
exec(open('ana.py').read().split("mode = sys.argv[1]")[0])
from math import isqrt
def rr(c, P):
    r0, r1, s0, s1 = P, c % P, 0, 1
    B = isqrt(P // 2)
    while r1 > B:
        q = r0 // r1; r0, r1, s0, s1 = r1, r0 - q*r1, s1, s0 - q*s1
    return '%d/%d' % (r1 * (1 if s1 > 0 else -1), abs(s1)) if abs(s1) <= B else '?'
for fn in sys.argv[1:]:
    P, ctx, F = load(fn); G, _ = strip(F, ctx, P)
    for x, e in G.factor()[1]:
        if x.total_degree() <= 8:
            d = x.to_dict(); lead = max(d); inv = pow(int(d[lead]), -1, P)
            print(fn, 'factor deg', x.total_degree(), {k: rr(int(v) * inv, P) for k, v in sorted(d.items())})
