"""export the line-model compatibility ideal to a Singular script (primary decomposition / dimension)."""
import sys
sys.path.insert(0, 'swarm/M22')
from line_model import build, u2_coords, poly_str
L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3]); out = sys.argv[4]
mode = sys.argv[5] if len(sys.argv) > 5 else 'minAssGTZ'
M = build(L, pars, prime, verbose=False)
names = list(M.names)
active = sorted(set(j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0))
vs = [names[j] for j in active]
eqs = [poly_str(e, names) for e in M.eqs]
txt = 'LIB "primdec.lib";\nring r=%d,(%s),dp;\nideal I=%s;\nideal G=std(I);\nprint("DIM");dim(G);print("MULT");mult(G);\n' % (prime, ','.join(vs), ',\n'.join(eqs))
if mode == 'minAssGTZ':
    txt += 'list P=minAssGTZ(I);\nint i;\nfor(i=1;i<=size(P);i++){print("COMPONENT");dim(std(P[i]));P[i];}\n'
txt += 'quit;\n'
open(out, 'w').write(txt)
print('written', out, 'vars', vs, 'eqs', len(eqs))
