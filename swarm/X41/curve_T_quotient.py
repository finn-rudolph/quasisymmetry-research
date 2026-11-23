# Last updated 2026-11-22 22:00 by X41 (Codex)
"""Closed-fibre unit controls for the exact T-cubic quotient on content curves."""
import gzip,hashlib,json,subprocess
from pathlib import Path
from flint import fmpq_mpoly_ctx,nmod_poly,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent;p=65521
src=HERE/'runs/scaled_offset_T_compact.json.gz';d=json.loads(gzip.decompress(src.read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
polys={key:parse(d[key],c,d['names']) for key in ('P','q','H','C')}
directions=[parse(s,c,d['names']) for s in d['direction']]
records=[]
for curve,r,z in [('r3',3,1),('H',6,-18)]:
    def special(f):
        cs={}
        for ex,co in f.to_dict().items():
            assert int(co.denominator)%p
            value=int(co.numerator)*pow(int(co.denominator),-1,p)*pow(r,int(ex[1]),p)*pow(z,int(ex[2]),p)%p
            k=int(ex[0]);cs[k]=(cs.get(k,0)+value)%p
        return nmod_poly([cs.get(k,0) for k in range(max(cs,default=-1)+1)],p)
    P=special(polys['P']);q=special(polys['q']);h=special(polys['H']);con=special(polys['C'])
    assert P.degree()==3 and q.degree()==h.degree()==0 and q and h
    pi=[special(f)%P for f in directions];common=P;trace=[]
    for j,v in enumerate(pi):
        gg,bb,cc=common.xgcd(v)
        trace.append({'direction_index':j,'previous_gcd':list(map(int,common.coeffs())),
          'gcd_cofactor':list(map(int,bb.coeffs())),'direction_cofactor':list(map(int,cc.coeffs())),
          'new_gcd':list(map(int,gg.coeffs()))})
        common=gg
    assert common.degree()==0
    records.append({'curve':curve,'r':r,'z':z,'P':list(map(int,P.coeffs())),'q':int(q[0]),'H':int(h[0]),'C':int(con[0]),
      'direction': [list(map(int,v.coeffs())) for v in pi],'unit_ideal_trace':trace,'P_squarefree':P.gcd(P.derivative()).degree()==0})
    print('CUBIC_QUOTIENT_CONTROL',curve,'P_degree',P.degree(),'direction_ideal_unit',True,flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
 'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'prime':p,'curves':records,
 'scope':'Closed-fibre unit controls lift to the finite monic cubic over localO. Combine with the existing exact source matrix*pi=P*Q identities to get a rank3 quotient of the full maximal-minor algebra.'}
(HERE/'runs/curve_T_quotient.json').write_text(json.dumps(out,indent=2)+'\n')
