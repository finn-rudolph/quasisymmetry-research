import json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx
T=time.time(); d=json.loads(Path('swarm/X19/runs/pencil_minors.json').read_text());ctx=fmpq_mpoly_ctx.get(['a','b','c']);ps=[x['poly'] for x in d['minors']]
# Write Singular inputs. Characteristic-zero and prime-field paths match exactly.
for p in [32003,32009,65521,100003,100019,100043,0]:
 out=[f'ring r={p},(a,b,c),dp;','option(redSB);']
 for i,poly in enumerate(ps):out.append(f'poly p{i+1}={str(poly)};')
 polys=','.join(f'p{i+1}' for i in range(len(ps)))
 out+=[f'ideal I={polys},c-1;','ideal G=std(I);','print("AFFINE_GB");','print(G);','print("FINITE_DIM");','print(vdim(G));',f'ideal H=std(ideal({polys},c,b-1));','print("INFINITY_B1");','print(H);','quit;']
 Path(f'swarm/X19/pencil_ideal_p{p}.sing').write_text('\n'.join(out)+'\n')
print('generated, seconds',time.time()-T,flush=True)
