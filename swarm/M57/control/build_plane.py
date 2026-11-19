# Last updated 2026-11-19 16:55 by M57
"""Build X37's chart B of (AX)(ii-a) on the (h0, g0)-plane (generate.build('plane', LEVEL, 0, 'imag_h')) over Q and dump
integer-primitive rows + guard h0 g0 (16 h0 + g0) s1v as JSON, in the format of swarm/M53/runs/planeB_Q.json (M53's
prior/build_q.py, generalised to the level).  Reads the cached raw export (X37 runs/iia_L<LEVEL>.raw.json or M31
runs/iia_L<LEVEL>.json); writes nothing outside the output path.
usage: build_plane.py LEVEL OUT.json   (run from the repository root)"""
import sys, json, math, contextlib, io, time
sys.path.insert(0, 'swarm/X37'); sys.path.insert(0, 'swarm/M31')
import generate
from generate import build, parameters
from flint import fmpq_mpoly_ctx, Ordering
level, outf = int(sys.argv[1]), sys.argv[2]
src = generate.raw_export.__globals__['RUNS'] / ('iia_L%d.raw.json' % level)
src2 = generate.HERE.parent / 'M31' / 'runs' / ('iia_L%d.json' % level)
assert src.is_file() or src2.is_file(), 'no cached raw export for this level (would be written into swarm/X37)'
t0 = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    raw, names, rows, _ = build('plane', level, 0, 'imag_h')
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
json.dump(dict(vars=used, rows=out, guard={",".join(map(str, e)): str(c) for e, c in G.to_dict().items()},
               source=dict(level=level, raw=str(src if src.is_file() else src2))), open(outf, 'w'))
print('level', level, 'vars', used, 'rows', len(rows), 'terms', [len(r['terms']) for r in out], 'time', round(time.time()-t0, 1))
