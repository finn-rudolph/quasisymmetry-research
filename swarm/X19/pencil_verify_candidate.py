import json
from pathlib import Path
from fractions import Fraction
D=json.loads(Path('swarm/X19/runs/pencil_minors.json').read_text());rec=json.loads(Path('swarm/X19/runs/pencil_candidate_gb.json').read_text());cs=rec['coefficients']
polys=','.join(f'p{i+1}' for i in range(len(D['minors'])))
setup=[f'poly p{i+1}={x["poly"]};' for i,x in enumerate(D['minors'])]
k=[f'b^2+({cs[0]})*a+({cs[1]})*b',f'a*b+({cs[2]})*a+({cs[3]})*b',f'a^2+({cs[4]})*a+({cs[5]})*b']
script=['ring r=0,(a,b,c),dp;','option(redSB);',*setup,f'ideal I={polys};','ideal K='+','.join(k)+',c-1;','ideal G=std(K);','print("CANDIDATE_GB");print(G);','print("ALL_MINOR_REMAINDERS");print(reduce(I,G));','print("INFINITY_REMAINDERS");print(reduce(I,std(ideal(c,b-1,120*a-23))));','quit;']
Path('swarm/X19/pencil_verify_candidate.sing').write_text('\n'.join(script)+'\n')
script=['ring r=32003,(a,b,c),dp;','option(redSB);',*setup,f'ideal I={polys};','ideal G=std(I);','print("PROJECTIVE_DIM");print(dim(G));','print("PROJECTIVE_MULT");print(mult(G));','print("HILBERT_2");print(hilb(G,2));','quit;']
Path('swarm/X19/pencil_hilbert.sing').write_text('\n'.join(script)+'\n')
print('candidate/hilbert scripts generated',flush=True)
