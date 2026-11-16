"""Check whether the bivariate modular witness lifts to one common pressure."""
import itertools,json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_poly
b=Path('swarm/X30/runs');prime=32003;X=22119;Y=17860
d=json.load(open(b/'scope_z0_system.json'));C=fmpq_mpoly_ctx.get(['K2','T','p','y','x'],ordering='lex')
raw=[fmpq_mpoly(s,C) for s in d['equations'][:-1]]
def evaluate(f,k,t):
    cs={}
    for m,c in zip(f.monoms(),f.coeffs()):
        if m[:2]!=(k,t):continue
        v=int(c.numerator)*pow(int(c.denominator),-1,prime)*pow(Y,int(m[3]),prime)*pow(X,int(m[4]),prime)%prime
        cs[int(m[2])]=(cs.get(int(m[2]),0)+v)%prime
    return nmod_poly([cs.get(j,0) for j in range(max(cs,default=0)+1)],prime)
F=evaluate(raw[0],0,0);rows=[(evaluate(f,1,0),evaluate(f,0,1),evaluate(f,0,0)) for f in raw[1:]]
out={'prime':prime,'x':X,'y':Y,'F':list(map(int,F.coeffs())),'F_factorization':str(F.factor()),'minor_records':[]};print('F',F,'FACTORS',F.factor(),flush=True)
common=F;minors={}
for ids in itertools.combinations(range(6),3):
    i,j,k=ids;ai,bi,ci=rows[i];aj,bj,cj=rows[j];ak,bk,ck=rows[k]
    M=ai*(bj*ck-cj*bk)-bi*(aj*ck-cj*ak)+ci*(aj*bk-bj*ak);tag=''.join(map(str,ids));minors[tag]=M;common=common.gcd(M)
    out['minor_records'].append({'tag':tag,'F_gcd':str(F.gcd(M).factor()),'common_degree':common.degree()})
print('ALL_MINOR_COMMON_GCD',str(common.factor()),flush=True)
out['common_gcd_factorization']=str(common.factor());out['pair_tests']=[]
for pair in [('012','013'),('012','014'),('013','014')]:
    for coefficient in [1,2,3]:
        h=F.gcd(minors[pair[0]]+coefficient*minors[pair[1]])
        out['pair_tests'].append({'pair':pair,'coefficient':coefficient,'common_gcd_degree':h.degree(),'gcd':str(h.factor())})
        print('COMBO',pair,coefficient,'F_gcd',h.degree(),flush=True)
(b/'resume_z0cert_pressure_slice.json').write_text(json.dumps(out,indent=2))
