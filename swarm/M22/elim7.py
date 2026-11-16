"""stage-L line ideal over a fixed slice: eliminate the variables of level >= 4, print the elimination ideal in the
level-3 kernel coordinates (Singular, char p)."""
import sys, subprocess
sys.path.insert(0, 'swarm/M22')
from line_model import build, poly_str
L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3]); out = sys.argv[4]
M = build(L, pars, prime, verbose=False)
names = list(M.names)
active = sorted(set(j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0))
hi = [names[j] for j in active if not names[j].startswith('k3')]
lo = [names[j] for j in active if names[j].startswith('k3')]
eqs = [poly_str(e, names) for e in M.eqs]
txt = ('LIB "primdec.lib";\nring r=%d,(%s,%s),(dp(%d),dp(%d));\nideal I=%s;\noption(redSB);\nideal G=std(I);\n'
       'ideal E=nselect(G,1..%d);\nprint("ELIM");E;\n'
       'ring r2=%d,(%s),dp;\nideal E=imap(r,E);\nprint("DIM");dim(std(E));\nlist P=minAssGTZ(E);\nint i;\n'
       'for(i=1;i<=size(P);i++){print("COMPONENT");dim(std(P[i]));P[i];}\nquit;\n'
       % (prime, ','.join(hi), ','.join(lo), len(hi), len(lo), ',\n'.join(eqs), len(hi), prime, ','.join(lo)))
open(out, 'w').write(txt)
print('written', out, hi, lo)
