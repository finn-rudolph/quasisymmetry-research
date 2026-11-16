"""Independent exact replay of the necessary-ideal reductions.
Checks span membership using exact rational matrix rank, each polynomial
substitution/pivot, and every claimed cancellation. No Groebner solver.
"""
import json,hashlib,sys,math
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,fmpq
D=json.loads(Path('swarm/X34/m22/two_pivots.json').read_text());names=D['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');gens=list(C.gens());P=lambda x:fmpq_mpoly(x,C)
def contained(src,dst):
    src=[f for f in src if f];dst=[f for f in dst if f]
    mons=sorted(set().union(*(set(f.to_dict()) for f in src+dst)))
    rows=[[f.to_dict().get(m,0) for m in mons] for f in src+dst]
    assert fmpq_mat(rows[:len(src)]).rank()==fmpq_mat(rows).rank(),'failed rational span inclusion'
def replay(src,d):
    basis=list(map(P,d['basis']));contained(src,basis);fs=list(basis)
    for step in d['elimination_trace']:
        j=step['variable'];pivot=P(step['pivot']);c=fmpq(step['coefficient']);rhs=P(step['rhs'])
        assert pivot in fs and c and pivot.derivative(j)==c and not rhs.degrees()[j]
        assert pivot==c*(gens[j]-rhs)
        fs.remove(pivot);sub=list(gens);sub[j]=rhs;fs=[f.compose(*sub) for f in fs];fs=[f for f in fs if f]
    dst=list(map(P,d['equations']));contained(fs,dst);return dst
S=Path(D['source']);assert hashlib.sha256(S.read_bytes()).hexdigest()==D['source_sha256']
s=S.read_text();raw=[P(q.replace('(','').replace(')','').strip().replace('+-','-')) for q in s.split('ideal I=',1)[1].split(';',1)[0].split(',')]
u,t,w,k,a,b,k5,k6,k7=gens
assert raw[0]==4*((2*u-3)*t+(12*u+3)*w)
# Check the global quotient map and the constant Bezout inverses.
sub1,sub2,sub3=[list(map(P,vs)) for vs in D['transforms']]
assert (12*u+3)-6*(2*u-3)==21
assert sub1[1]==(12*u+3)*t and sub1[2]==(3-2*u)*t
fs=[f.compose(*sub1) for f in raw];assert not fs[0]
A=12*u+3;B=-4*u-15;R=fs[2]-A*a-B*b
assert A+3*B==-42 and not R.degrees()[4] and not R.degrees()[5]
assert sub2[4]==R/42+B*b and sub2[5]==R/14-A*b
assert (sub2[5]-3*sub2[4])/42==b
fs=[f.compose(*sub2) for f in fs];assert not fs[2]
assert sub3==[t*b if j==5 else g for j,g in enumerate(gens)]
fs=[f.compose(*sub3) for f in fs];fs=[f for f in fs if f]
qs=[]
for f in fs:
    q,r=divmod(f,t);assert not r;qs.append(q)
base=replay(qs,D)
for tag in ['h_zero','h_nonzero']:
    E=json.loads(Path(f'swarm/X34/m22/{tag}.json').read_text());fs=list(base)
    if tag=='h_zero':
        sub=list(gens);sub[0]=C.constant(fmpq(13,4));fs=[f.compose(*sub) for f in fs]
    else:
        H=4*u-13
        for step in E['steps']:
            j=names.index(step['variable']);coef=P(step['pivot']);R=P(step['remainder']);f=coef*gens[j]+R
            assert f in fs and not R.degrees()[j]
            q,r=divmod(coef,H);assert not r and q and q.is_constant()
            fs.remove(f);out=[]
            for f in fs:
                dj=max(0,f.degrees()[j]);parts={}
                for mon,c in f.to_dict().items():
                    m=list(mon);power=m[j];m[j]=0;parts.setdefault(power,{})[tuple(m)]=c
                g=sum((C.from_dict(vals)*(-R)**power*coef**(dj-power) for power,vals in parts.items()),C.constant(0))
                while g:
                    q,r=divmod(g,H)
                    if r:break
                    g=q
                if g:
                    cs=list(g.to_dict().values());den=math.lcm(*(int(c.denominator) for c in cs));content=math.gcd(*(int(c.numerator)*(den//int(c.denominator)) for c in cs));g*=fmpq(den,content)
                out.append(g)
            fs=out
    replay(fs,E);print('EXACT_BRANCH_REDUCTION_PASS',tag,flush=True)
if '--source' in sys.argv:
    sys.path.insert(0,'swarm/M22');from line_model import build,u2_coords
    M=build(9,['1','1','1','1','-1'],0,verbose=False)
    rebuilt=[P(str(f)) for f in M.eqs if f]
    assert raw==rebuilt
    uv=u2_coords(M);assert P(str(uv['ux_110']))==-2*t and P(str(uv['ux_101']))==2*w
    assert P(str(M.ranktwo()))==-8*u-4
    za=list(gens);za[1]=C.constant(0);za[2]=C.constant(0);assert all(not P(str(f)).compose(*za) for f in uv.values())
    print('SOURCE_REGENERATION_PASS',len(raw),flush=True)
print('M22_REDUCTION_CERTIFICATE_PASS',flush=True)
