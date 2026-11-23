# Last updated 2026-11-23 16:10 by the strategy assessor of round 10 (Claude Fable 5.2)
"""Solutions at infinity of M52's stage-10 core of (ii) at s0 = 0 outside the symmetric family: the saturation
of the top-form ideal T_w (written by rel_tops.py as SCRATCH/rel_tops_<tag>.sing) by L = (s1v, nr2, nr3), its
dimension and its minimal primes (Singular, primdec.lib).
usage: rel_sat.py SCRATCH tag"""
import sys, subprocess, time
scr, tag = sys.argv[1], sys.argv[2]
s = open('%s/rel_tops_%s.sing' % (scr, tag)).read()
head = s.split('ideal G = std(T);')[0]
text = head + '''ideal G = std(T);
LIB "elim.lib"; LIB "primdec.lib";
ideal L = s1v, nr2, nr3;
list S = sat(G, L);
ideal Q = std(S[1]);
print("sat(T, L): dim " + string(dim(Q)) + " mult " + string(mult(Q)));
list M = minAssGTZ(Q);
print("minimal primes of sat(T, L): " + string(size(M)));
int i; ideal Mi;
for (i = 1; i <= size(M); i++) { Mi = std(M[i]); print("prime " + string(i) + ": dim " + string(dim(Mi)) + " mult " + string(mult(Mi)) + " gens " + string(size(Mi)) + " first gens: " + string(Mi[1]) + " ; " + string(Mi[2]) + " ; " + string(Mi[3])); }
quit;
'''
f = '%s/rel_sat_%s.sing' % (scr, tag)
open(f, 'w').write(text)
t = time.time()
r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=600)
print('\n'.join(l for l in r.stdout.split('\n') if not l.startswith('//')))
print('%.1f s' % (time.time() - t))
