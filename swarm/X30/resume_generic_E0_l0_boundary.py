"""Exact final y=1/3 specialization of E0,L0. Run via sw X30."""
import gzip,json,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly,fmpq_mpoly_ctx,fmpq_poly
t=time.time();base=Path('swarm/X30/runs')
d=json.loads(gzip.decompress((base/'resume_generic_E0_l0_elimination.json.gz').read_bytes()))
C=fmpq_mpoly_ctx.get(('h','p','x','y'),ordering='lex');h,p,x,y=C.gens()
L=fmpq_mpoly(d['L'],C);Y=fmpq(1,3)
co={}
for m,c in L.to_dict().items():
    assert m[0]==m[1]==0;co[m[2]]=co.get(m[2],fmpq(0))+c*Y**m[3]
assert co.get(0,0)==0 and co[1] and co[2]
X=-co[1]/co[2];assert X
def evaluate(f,xx=X,yy=Y,pp=None,hh=None):
    value=fmpq(0)
    for m,c in f.to_dict().items():
        assert not m[0] or hh is not None
        assert not m[1] or pp is not None
        value+=c*xx**m[2]*yy**m[3]*(hh**m[0] if m[0] else 1)*(pp**m[1] if m[1] else 1)
    return value
gv=[evaluate(fmpq_mpoly(g,C)) for g in d['guards']];assert all(gv)
assert evaluate(L)==0
Flin=fmpq_mpoly(d['Flinear'],C)
F1=C.from_dict({(0,0,m[2],m[3]):c for m,c in Flin.to_dict().items() if m[1]==1})
F0=C.from_dict({(0,0,m[2],m[3]):c for m,c in Flin.to_dict().items() if m[1]==0})
aa,bb=evaluate(F1),evaluate(F0);assert aa;P=-bb/aa
texts=''.join((base/'resume_generic_E0simple.ms').read_text().splitlines()[2:]).split(',')
raw=[fmpq_mpoly(s,C) for s in texts[:-1]];assert evaluate(raw[0],pp=P,hh=0)==0
rows=[]
for f in raw[1:]:
    zero=evaluate(f,pp=P,hh=0);one=evaluate(f,pp=P,hh=1)
    rows.append((one-zero,zero))
pair=next((i,j) for i in range(5) for j in range(i+1,5) if rows[i][0]*rows[j][1]-rows[j][0]*rows[i][1])
det=rows[pair[0]][0]*rows[pair[1]][1]-rows[pair[1]][0]*rows[pair[0]][1]
out={'y':'1/3','L_at_y_coefficients':{str(k):str(v) for k,v in co.items()},
     'remaining_x':str(X),'guards_at_xy':list(map(str,gv)),'linear_pressure_coefficient':str(aa),
     'linear_pressure_constant':str(bb),'pressure':str(P),'geometric_rows':[[str(v) for v in r] for r in rows],
     'incompatible_pair':list(pair),'determinant':str(det),'seconds':time.time()-t}
(base/'resume_generic_E0_l0_boundary.json').write_text(json.dumps(out,indent=2))
print('BOUNDARY',{'x':str(X),'p':str(P),'pair':pair,'det_nonzero':bool(det),'seconds':time.time()-t},flush=True)
