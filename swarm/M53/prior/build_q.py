"""Build X37 chart B (plane, stage 10, imag_h) over Q; dump integer-primitive rows + guard as JSON."""
import sys, json, math, contextlib, io, time
sys.path.insert(0, 'swarm/X37'); sys.path.insert(0, 'swarm/M31')
from generate import build, parameters
from flint import fmpq_mpoly_ctx, Ordering
t0 = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    raw, names, rows, _ = build('plane', 10, 0, 'imag_h')
jets = dict(zip(names, raw.gens()))
h, g = parameters('plane', raw, jets)
guard = jets['s1v'] * (16*h + g) * h * g
used = [n for i, n in enumerate(names) if guard.degrees()[i] or any(f.degrees()[i] for _, _, f in rows)]
ctx = fmpq_mpoly_ctx.get(used, Ordering.degrevlex)
out = []
for st, lab, f in rows:
    den = math.lcm(*(int(c.q) for c in f.coeffs()))
    F = (f*den).project_to_context(ctx)
    d = {",".join(map(str, e)): str(c) for e, c in F.to_dict().items()}
    out.append(dict(stage=st, label=lab, terms=d))
G = guard.project_to_context(ctx)
json.dump(dict(vars=used, rows=out, guard={",".join(map(str, e)): str(c) for e, c in G.to_dict().items()}), open(sys.argv[1], 'w'))
print('vars', used, 'rows', len(rows), 'time', round(time.time()-t0, 1))
for st, lab, f in rows:
    F = f.project_to_context(ctx)
    print(st, lab, len(F), 'deg', F.total_degree(), 'degs', dict(zip(used, F.degrees())), 'maxbits', max(max(abs(int(c.p)).bit_length(), int(c.q).bit_length()) for c in F.coeffs()))
