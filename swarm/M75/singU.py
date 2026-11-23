# Last updated 2026-11-23 02:58 by M75 (Claude Fable 5.2)
"""M75 route 1 on X41's chart D != 0: the module of U-linear consequences, by Singular (exact over Q for p = 0).

N = the matrix of mac.py (rows of stage <= Lmax of the v_s0 = 0 kernel system as vectors over Q[r, z, A2]; components =
monomial unknowns (monomial in A3..)*U_m, the three pure U_m LAST). With the module ordering (c, dp) (position over
term, gen(1) > gen(2) > ...), the elements of std(N) whose leading component is one of the last three lie in
M_U = rowspace(N) cap Q[r, z, A2]^3 and form a Groebner basis of it. Every element of M_U is a Q[r, z, A2]-combination
of the original rows, so it vanishes at every kernel point: M_U(b) U = 0. Hence a kernel over b = (r, z, A2) needs
rank M_U(b) <= 2, i.e. all 3 x 3 minors of M_U vanish at b. If the ideal of these minors together with
w * z * delta(r) - 1 is the unit ideal, the v_s0 = 0 half of J_Lmax is injective at every background over every point
of the chart (exact for p = 0: Singular's std over Q is exact arithmetic).
usage: singU.py Lmax p [timeout]     (p = 0: over Q)"""
import sys, os, subprocess, time
sys.path.insert(0, 'swarm/M75')
import mac, m75lib
S = m75lib.SNAMES
Lmax, p = int(sys.argv[1]), int(sys.argv[2])
timeout = float(sys.argv[3]) if len(sys.argv) > 3 else 600
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
c3, order, N = mac.build(Lmax)
hi = [k for k in order if any(k[0])]; ucols = [k for k in order if not any(k[0])]
comp = list(reversed(hi)) + ucols                      # highest monomials first, U1, U2, U3 last
nc = len(comp)
def pstr(f):
    out = []
    for m, c in f.to_dict().items():
        if p: co = str((int(c.p) * pow(int(c.q), -1, p)) % p)
        else: co = '(%s)' % c
        if co == '0': continue
        out.append(co + ''.join('*%s^%d' % (v, int(e)) for v, e in zip(['r', 'z', 'A2'], m) if e))
    return '+'.join(out) if out else '0'
lines = ['ring R = %d,(r,z,A2,w),(c,dp);' % p, 'option(redSB);', 'module N;']
for i, (st, lab, row) in enumerate(N):
    lines.append('N[%d] = [%s];' % (i + 1, ','.join(pstr(row[k]) if k in row else '0' for k in comp)))
lines += ['int t0 = timer;', 'module G = std(N);', 'print("std size " + string(size(G)));',
          'module MU; int i; int n = 0;',
          'for (i = 1; i <= size(G); i++) { if (leadexp(G[i])[5] > %d) { n++; MU[n] = [G[i][%d], G[i][%d], G[i][%d]]; } }' % (nc - 3, nc - 2, nc - 1, nc),
          'print("pure-U generators " + string(n));',
          'matrix A = matrix(MU);', 'print("MU matrix " + string(nrows(A)) + " x " + string(ncols(A)));',
          'ideal F = minor(A, 3);', 'print("minors " + string(size(F)));',
          'ideal F1 = std(F);', 'print("std(minors) size " + string(size(F1)) + " dim " + string(dim(F1)));',
          'ideal J = F1, w*z*r*(r+8)*(r+16)*(r-2)*(r-8) - 1;', 'ideal J1 = std(J);',
          'print("chart ideal: " + string(J1[1]) + " size " + string(size(J1)));',
          'int k; for (k = 1; k <= size(F1); k++) { if (k <= 12) { print("F1[" + string(k) + "] lead " + string(lead(F1[k])) + " terms " + string(size(F1[k]))); } }',
          'if (size(F1) <= 3) { print(factorize(F1[1])); }',
          'quit;']
path = '%s/singU_L%d_p%d.sing' % (SCR, Lmax, p)
open(path, 'w').write('\n'.join(lines) + '\n')
t0 = time.time()
try:
    out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=timeout)
    txt = out.stdout[-6000:] + out.stderr[-1500:]
except subprocess.TimeoutExpired:
    txt = 'TIMEOUT after %.0f s: unfinished, no result' % timeout
print('singU Lmax=%d p=%d: %d rows, %d components (U1, U2, U3 last); %.1fs' % (Lmax, p, len(N), nc, time.time() - t0))
print(txt)
