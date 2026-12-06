"""Referee cross-checks of the real-profile exclusion with other engines (msolve, Singular) on the lane's forms,
which m23_chain.py validated against M23's engine:
  * nonzero slope: the nine real-part equations and the flux identity (1), guard N: msolve at 65521, 49157; the nine
    alone (is (1) needed?); Singular std over Q of the ten with an explicit inverse of N (time-limited).
  * zero slope: the symmetric X=0 equations through h^5 (lane's physical_cert input), guard N: msolve at two primes.
Run with X87_POLE_SCRATCH=/tmp/x87s3/swarm/X87/scratch."""
import sys, time
sys.path.insert(0, "/tmp/x87s3/swarm/X87")
from qslib import msolve, singular
from real_pole_system import make

def ms(tag, polys, guard, prime):
    path = "/tmp/x87s3/ref_%s_%d.ms" % (tag, prime)
    info = msolve.write_input(path, polys, prime, guards=[guard], guard_weight=1)
    run = msolve.run_msolve(info.path, timeout=900, mode="g2", threads=4)
    ans = run.answer
    res = "NO ANSWER (%s)" % ans.reason if not ans.ok else ("[1]" if ans.is_unit else "basis of %d elements, vdim %s" % (len(ans.basis), ans.vdim()))
    print("%s prime %d: %s | %s" % (tag, prime, res, run.summary()), flush=True)

ps, _ = make("nonzero", 5)
ctx = next(iter(ps.values())).context()
g = dict(zip(ctx.names(), ctx.gens()))
d, p, i, N = (g[s] for s in ("d", "p", "i", "N"))
flux = 15 * N * (d + 4 * p) + d * (17 * p - 18 * i) + 36 * i ** 2 + 540 * i * p - 270 * p ** 2 - 16 * p
ten = list(ps.values()) + [flux]
for prime in (65521, 49157):
    ms("real10", ten, N, prime)
    ms("real9", list(ps.values()), N, prime)
z, _ = make("zero", 5)
zctx = next(iter(z.values())).context()
for prime in (65521, 49157):
    ms("zero", list(z.values()), zctx.gens()[list(zctx.names()).index("N")], prime)
# Singular over Q, ten forms, w*N - 1
names = list(ctx.names()) + ["w"]
from flint import fmpq_mpoly_ctx, Ordering
R = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
emb = [R.gen(k) for k in range(len(ctx.names()))]
polys = [q.compose(*emb, ctx=R) for q in ten] + [R.gen(len(names) - 1) * R.gen(names.index("N")) - 1]
code = singular.ring(0, names, "dp") + "\n" + singular.ideal(polys, names, 0) + "\noption(redSB);ideal G=std(I);\n" + singular.emit("basis", "G")
t0 = time.time()
c = singular.run(code, timeout=900, max_rss_gb=5)
print("Singular std over Q, ten forms + w N - 1:", c.value("basis") if c.ok else "NO ANSWER: " + c.summary(), "%.0f s" % (time.time() - t0), flush=True)
