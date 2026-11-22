"""X41: turn a strict msolve input (sigma.py) into a Singular script that computes the dimension of the ideal, the
elimination of the kernel vector v (Sigma's fibre in a-space), its dimension, degree and minimal associated primes.
usage: ms2sing.py IN.ms OUT.sing [nodecomp]"""
import sys
lines = open(sys.argv[1]).read().split('\n')
vars_ = lines[0].strip().split(',')
p = int(lines[1].strip())
polys = ' '.join(l.strip() for l in lines[2:] if l.strip()).rstrip(',').split(',')
av = [v for v in vars_ if not v.startswith('v_')]
vv = [v for v in vars_ if v.startswith('v_')]
dec = len(sys.argv) <= 3
out = []
out.append('option(redSB);')
out.append('ring R = %d, (%s), dp;' % (p, ','.join(vv + av)))
out.append('ideal I = ' + ',\n'.join(polys) + ';')
out.append('ideal G = std(I);')
out.append('print("dim I = " + string(dim(G)));')
out.append('ideal E = eliminate(I, %s);' % '*'.join(vv))
out.append('ring S = %d, (%s), dp;' % (p, ','.join(av)))
out.append('ideal E = imap(R, E);')
out.append('ideal GE = std(E);')
out.append('print("Sigma fibre (a-space): dim " + string(dim(GE)) + ", degree " + string(mult(GE)) + ", " + string(size(GE)) + " generators");')
out.append('int i; for (i = 1; i <= size(GE) && i <= 12; i++) { print("  gen " + string(i) + ": deg " + string(deg(GE[i])) + ", " + string(size(GE[i])) + " terms"); }')
if dec:
    out.append('LIB "primdec.lib";')
    out.append('list P = minAssGTZ(E);')
    out.append('print("minimal primes: " + string(size(P)));')
    out.append('for (i = 1; i <= size(P); i++) { ideal Q = std(P[i]); print("  prime " + string(i) + ": dim " + string(dim(Q)) + ", degree " + string(mult(Q))); if (size(string(Q)) < 600) { print(Q); } }')
out.append('quit;')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
