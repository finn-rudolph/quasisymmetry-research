# Last updated 2026-11-23 03:40 by M75 (Claude Fable 5.2)
"""M75 route 1: second engine for the generic statement (theorem.md Prop. 2). The linearised kernel system
N(r, z, A2) Y = 0, Y_(U_m) = 1 over the FUNCTION FIELD Q(r, z): Singular, ring (0, r, z), unknowns Y (29 monomial
unknowns) and A2; std (exact arithmetic in Q(r, z)). Result 1 means: for generic (r, z) the linear criterion holds in
the direction U_m at every A2 (in the algebraic closure of Q(r, z)), i.e. no background carries a kernel vector with
U_m != 0 over generic (h0, g0). usage: maclin_ff.py m [timeout] [Lmax]"""
import sys, subprocess, time
sys.path.insert(0, 'swarm/M75')
import mac, m75lib
m = int(sys.argv[1]); timeout = float(sys.argv[2]) if len(sys.argv) > 2 else 300
Lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 11
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
c3, order, N = mac.build(Lmax)
S = m75lib.SNAMES
yname = lambda k: 'y' + ''.join('%s%d' % (S[3 + i].lower(), e) for i, e in enumerate(k[0]) if e) + 'u%d' % (k[1] + 1)
ys = [yname(k) for k in reversed(order)]
def pstr(f):
    out = []
    for mon, co in f.to_dict().items():
        out.append('(%s)' % co + ''.join('*%s^%d' % (v, int(e)) for v, e in zip(['r', 'z', 'A2'], mon) if int(e)))
    return '(' + '+'.join(out) + ')'
lines = ['ring R = (0,r,z),(%s,A2),dp;' % ','.join(ys), 'option(redSB);', 'ideal I;']
for i, (st, lab, row) in enumerate(N):
    lines.append('I[%d] = %s;' % (i + 1, '+'.join('%s*%s' % (pstr(f), yname(k)) for k, f in row.items())))
uk = [k for k in order if not any(k[0])][m - 1]
lines.append('I[%d] = %s - 1;' % (len(N) + 1, yname(uk)))
lines += ['ideal G = std(I);', 'print("M75RESULT size " + string(size(G)) + " first " + string(G[1]));', 'quit;']
path = '%s/maclin_ff_m%d_L%d.sing' % (SCR, m, Lmax)
open(path, 'w').write('\n'.join(lines) + '\n')
t0 = time.time()
try:
    out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=timeout)
    txt = [l for l in out.stdout.splitlines() if l.startswith('M75RESULT')]
    res = txt[0] if txt else 'NO ANSWER ' + (out.stdout[-200:] + out.stderr[-200:]).replace('\n', ' ')
except subprocess.TimeoutExpired:
    res = 'NO ANSWER (timeout after %.0f s): unfinished' % timeout
print('maclin_ff Lmax=%d: linearised system over Q(r, z), U%d = 1, unknowns %d Y + A2: %.1fs: %s' % (Lmax, m, len(ys), time.time() - t0, res[:200]), flush=True)
