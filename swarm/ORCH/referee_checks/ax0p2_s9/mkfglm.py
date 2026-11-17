"""Build fglm.sing from msolve's reduced grevlex basis (msolve -g 2 output) of a zero-dimensional ideal; Singular then
gives vdim, the lex basis with the last variable (here h) eliminated last, and the factorisation of the univariate
eliminant mod p.  Usage: python3 mkfglm.py AX0P2_p32003_L9_ay.ms.out 32003 > fglm.sing; Singular -q fglm.sing"""
import sys
txt = open(sys.argv[1]).read(); p = sys.argv[2]
V = [v.strip() for v in [l for l in txt.splitlines() if l.startswith('#variable order')][0].split(':', 1)[1].split(',')]
body = txt[txt.index('['):].strip().rstrip(':').strip()[1:-1]
print('ring r = %s, (%s), dp;\noption(redSB);\nideal G = %s;\nattrib(G,"isSB",1);\n"VDIM"; vdim(G);' % (p, ','.join(V), body))
print('ring s = %s, (%s), lp;\nideal L = fglm(r,G);\npoly e = L[1];\n"DEG"; deg(e);\n"FACTORS"; factorize(e);' % (p, ','.join(V)))
print('write(":w eliminant_h.txt", e);\nquit;')
