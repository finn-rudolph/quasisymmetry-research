# Degrees of CORE10's polynomials in each variable (x = s1v,s2v,nr2,nr3,ni2; p = h0,g0,s0); light check.
import sys, time
sys.path.insert(0, 'swarm/M46')
import m46lib as L
t0 = time.time()
core = L.load_core('stage10')
names = L.X + L.PARS
print('loaded', len(core), 'polys in %.1fs' % (time.time() - t0))
for i, q in enumerate(core):
    nterms = sum(len(cp) for cp in q.values())
    dx = [max(e[j] for e in q) for j in range(5)]
    dp = [max(a[j] for cp in q.values() for a in cp) for j in range(3)]
    tot = max(sum(e) + sum(a) for e, cp in q.items() for a in cp)
    totx = max(sum(e) for e in q)
    totp = max(sum(a) for cp in q.values() for a in cp)
    wdeg = max(L.bdeg(e) for e in q)
    print('core[%2d] terms %6d  deg x %s  deg p %s  tot %d  totx %d  totp %d  wdeg(B) %d' % (i, nterms, dx, dp, tot, totx, totp, wdeg))
