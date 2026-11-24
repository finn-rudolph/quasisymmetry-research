# Last updated 2026-11-24 14:29 by M85 (Claude Fable 5.2)
"""M85: hypothesis (R1) of Lemma R (theorem.md Sec. 4) for a corner unit with theta = the product of its boundary
variables: is the chart ideal modulo p REDUCED at the corner points? Input: the degrevlex basis of
J := Ibar + (theta) with t a variable (pickle of work/ffam.py drl, k = 1). Singular modulo p:
   R := radical(J);  Q := J : R;  C := Q + (boundary variables).
C = (1): J is reduced at every corner point over every t0. Otherwise the fibres of C over given t0 are tested
(C + (t - t0) = (1): reduced at the corner points over t0), and dim/mult of C are printed.
usage: radp.py PKL P t0[,t0...]      (the boundary variables are read from the spec in the pickle)"""
import sys, pickle, time, os, subprocess
pk, P, t0s = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(',')
d = pickle.load(open(pk, 'rb')); order = d['order']; spec = dict(item.split('=', 1) for item in d['spec'].split(';')); bd = spec['bd'].split(',')
assert d['P'] == P and d['k'] == 1 and d.get('mo') == 'drl' and 'th' not in spec, 'needs the drl basis of J_1 with theta = the product'
gens = ',\n'.join(g.replace(' ', '') for g in d['basis'])
tests = ''
for a in t0s:
    num, _, den = a.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, P) % P
    tests += 'ideal C0 = std(C + ideal(t - %d)); print("F %s " + string(dim(C0)) + " " + string(size(reduce(1, C0)) == 0));\n' % (t0, a)
code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\nideal J = %s;\nattrib(J, "isSB", 1);\nprint("J " + string(dim(J)) + " " + string(mult(J)));\nideal R = radical(J);\nR = std(R);\n'
        'print("R " + string(size(reduce(R, J))) + " of " + string(ncols(R)) + " " + string(dim(R)) + " " + string(mult(R)));\nideal Q = quotient(J, R);\nideal C = std(Q + ideal(%s));\n'
        'print("C " + string(size(reduce(1, C)) == 0) + " " + string(dim(C)) + " " + string(mult(C)));\n%squit;\n' % (P, ','.join(order), gens, ','.join(bd), tests))
t1 = time.time()
kb = int(os.environ.get('M85_SING_KB', 5000000)); tmo = float(os.environ.get('M85_SING_TMO', 3000))
try:
    r = subprocess.run('ulimit -v %d; Singular -q' % kb, shell=True, input=code, capture_output=True, text=True, timeout=tmo); out = r.stdout + r.stderr[-300:]
except subprocess.TimeoutExpired:
    print('p = %d, %s: Singular radical: no answer in %.0f s: unfinished' % (P, os.path.basename(pk), tmo)); sys.exit(0)
L = {l.split()[0]: l.split()[1:] for l in out.split('\n') if l[:2] in ('J ', 'R ', 'C ')}
F = [l.split()[1:] for l in out.split('\n') if l.startswith('F ')]
if 'C' not in L:
    print('p = %d, %s: Singular gave no answer (%.0f s): %s' % (P, os.path.basename(pk), time.time() - t1, out[-300:].replace('\n', ' | '))); sys.exit(0)
print('p = %d, chart ideal J = Ibar + (%s) (%d elements; dim %s mult %s), Singular radical, %.0f s: generators of the radical not in J: %s of %s (radical: dim %s mult %s)' %
      (P, '*'.join(bd), len(d['basis']), L['J'][0], L['J'][1], time.time() - t1, L['R'][0], L['R'][2], L['R'][3], L['R'][4]))
print('   C = (J : radical) + (%s): unit ideal: %s (dim %s, mult %s)   [unit ideal = J is reduced at every corner point {%s = 0} over every t0]' % (', '.join(bd), L['C'][0], L['C'][1], L['C'][2], ' = '.join(bd)))
for f in F:
    print('   over t0 = %s: C + (t - t0) is the unit ideal: %s   [1 = reduced at every corner point over t0: (R1) of Lemma R there]' % (f[0], f[2]))
