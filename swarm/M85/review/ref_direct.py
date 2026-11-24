# Last updated 2026-11-24 16:26 by the referee of M85 (Claude Opus 5.5)
"""Referee of M85: (T2f) of one unit WITHOUT the lane's reconstruction: Singular std over Q of J_k = I + theta^k +
(zg g(t) - 1) with t a ring variable (degrevlex), from the exact rows with an own chart transform (as ref_fam.py);
then (Lemma G'' with G = this reduced basis made monic): denominators prime to q, and the leading ideal of J_k mod q
(Singular std, degrevlex) equal to that of G, for q = 65521, 65519.
usage: ref_direct.py UNIT SPEC K"""
import sys, subprocess, time, re
sys.argv = sys.argv[:4] + ['/dev/null']
exec(open('swarm/M85/review/ref_fam.py').read().split("GF = json.load")[0])
th_s = '*'.join('%s^%d' % (b, K) for b in th)
Jq = lambda q=None: ',\n'.join([qs(r, q) for r in gens] + [th_s, 'zg*(8*t^2+6*t)-1'])
order = V + ['zg', 't']
code = ('ring r = 0, (%s), dp;\noption(redSB);\nideal J = %s;\nint tt = rtimer;\nideal G = std(J);\nG = simplify(G, 1);\n'
        'print("GQ " + string(size(G)) + " (" + string(rtimer - tt) + " s)");\nint i; int j; int bad1 = 0; int bad2 = 0; number c; poly f;\n'
        'for (i = 1; i <= size(G); i++) { f = G[i]; while (f != 0) { c = leadcoef(f); if (bigint(denominator(c)) mod 65521 == 0) { bad1++; } if (bigint(denominator(c)) mod 65519 == 0) { bad2++; } f = f - lead(f); } }\n'
        'print("DEN " + string(bad1) + " " + string(bad2));\nideal L0 = lead(G);\n'
        'ring r1 = 65521, (%s), dp;\nideal J = %s;\nideal S = std(J);\nideal L1 = lead(S); attrib(L1, "isSB", 1); ideal L0 = fetch(r, L0); ideal L0s = std(L0);\n'
        'print("LM65521 " + string(size(reduce(L0, L1)) == 0) + " " + string(size(reduce(L1, L0s)) == 0));\n'
        'ring r2 = 65519, (%s), dp;\nideal J = %s;\nideal S = std(J);\nideal L1 = lead(S); attrib(L1, "isSB", 1); ideal L0 = fetch(r, L0); ideal L0s = std(L0);\n'
        'print("LM65519 " + string(size(reduce(L0, L1)) == 0) + " " + string(size(reduce(L1, L0s)) == 0));\nquit;\n'
        % (','.join(order), Jq(), ','.join(order), Jq(65521), ','.join(order), Jq(65519)))
t1 = time.time()
r = subprocess.run('ulimit -v 5000000; Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=3300)
print('%s k=%d direct over Q (%.0f s): %s' % (unit, K, time.time() - t1, ' | '.join(l for l in r.stdout.split('\n') if l[:2] in ('GQ', 'DE', 'LM')) or r.stdout[-300:] + r.stderr[-300:]), flush=True)
