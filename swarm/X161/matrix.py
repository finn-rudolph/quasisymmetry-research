"""Linear tests at the successive curvature and clock limits, including forcing."""
from slow import *

R,S,A,U,t=s.symbols('R S A V t')
index=['Q','C','M','N']
fra=s.Rational
E0=B-s.expand(4*R*g)+g-R+s.S.Half

def linear(raw):
    # T = T_* (1 + V e), U=1-R+A e, d e = S e. The letter t is e here.
    y={x:1,p:1-R+t*A,u:S*t*A,v:S**2*t*A,
       h:-R+t*(A+S*U),H[1]:S*t*(A+S*U),H[2]:S**2*t*(A+S*U),g:g*(1+2*t*U)}
    assert not any(f.has(*P[3:],*H[3:]) for f in raw.values())
    f={k:s.expand(z0.subs(y)) for k,z0 in raw.items()}
    assert s.expand(solve(f['Q'].coeff(t,0),E)-E0)==0
    m=s.Matrix([[f[k].coeff(t,1).coeff(a) for a in (A,U)] for k in index])
    return m.subs(E,E0)

def zero(raw,rr):
    # T_* = 0. No log coordinate. T = V e. At T=0 the C row
    # has no T-free term, so C is linear in V at first variation.
    assert not any(raw[k].subs(g,0).has(*H) for k in 'QMN')
    m=linear(raw).subs({R:rr,g:0})
    assert m[0,0]==2*(S-3)/3
    for j in (0,2,3):assert not m[j,1]
    col=raw['C'].subs({x:1,p:1-rr,u:0,v:0,g:0,h:S-rr,H[1]:0,H[2]:0,E:E0.subs({R:rr,g:0})})
    m[1,0],m[1,1]=0,s.factor(col)
    return m

def minors(raw):
    m=linear(raw)
    for rr,gg,goal in [(fra(2,3),-1,S-3),(fra(7,16),fra(1,32),S-3)]:
        M=m.subs({R:rr,g:gg})
        D=[s.factor(M[[0,j],:].det()) for j in (1,2)]
        print('R',rr,'g',gg,'QC, QM',D)
        assert s.monic(s.gcd(*D),S)==goal
    M=m.subs(R,1)
    D=[s.factor(M[[0,j],:].det()) for j in (1,2)]
    print('R=1 QC, QM',D)
    assert s.monic(s.gcd(*[q.subs(S,0) for q in D]),g)==g
    res=s.factor(s.resultant(*D,g))
    print('resultant in g',res)
    pattern=S*(S-4)**2*(S-3)**5*(S-2)*(S-1)*(2*S-3)**2*(5*S-3)*(4*S**2-8*S+7)
    assert s.cancel(res/pattern)==fra(32,81)
    qm=s.factor(D[0].subs(g,-1))
    assert s.monic(qm,S)==s.monic((S-3)*(S-2)*(5*S-3),S)
    print('R=1,g=-1 QC',qm)
    for rr,want in [(1,-S*(S-1)/4),(fra(1,2),-(2*S-1)**2/16)]:
        Z=zero(raw,rr)
        print('R',rr,'g=0 diagonal in Q and C',Z[0,0],Z[1,1])
        assert s.expand(Z[1,1]-want)==0

def losses(src):
    r,rows=src
    # Independent weights before selecting the growing exponentials.
    E1=weights(0,1,1)
    groups=['a b','c d','a3 b3 c3 d3']
    J=r.g['J']
    r.rules.insert(0,J**2+1)
    try:
        for name,f in rows.items():
            assert delta(r,f)==sum((delta(r,f,pair) for pair in groups),r.z)
            bounds=[]
            for pair,bound in zip(groups,[{1:1,2:4},{1:2},{1:4}]):
                terms=delta(r,f,pair)
                for degree,part in sorted(group(r,terms,{v0:1 for v0 in pair.split()}).items()):
                    if not part:continue
                    loss=powers[name]-max(group(r,part,E1))
                    assert loss>=bound[degree]
                    bounds.append((pair,degree,loss))
                    if loss==bound[degree] and degree==1 and pair in groups[:2]:
                        lead=group(r,part,E1)[powers[name]-loss]
                        a0,b0=pair.split()
                        assert not r.sub(lead,X=J*r.n,**{b0:J*r.g[a0]})
            print(name,'losses',bounds)
    finally:
        r.rules.pop(0)

def column(src):
    r,rows=src
    env=jets(Y)
    env.update(a=i*n,b=-n)
    wt=weights(0,1,1)
    answer=[]
    for name in index:
        osc=delta(r,rows[name],'a b')
        lin=group(r,osc,dict(a=1,b=1))[1]
        parts=group(r,lin,wt)
        a1=s.expand(convert(r,parts.get(powers[name]-1,r.z),env)/divs[name])
        assert not a1.subs(x,1).expand()
        a2=s.expand(convert(r,parts[powers[name]-2],env)/divs[name])
        at0={x:1,p:1-R,h:-R,u:0,v:0,H[1]:0,H[2]:0}
        # X_H = 2 T_* / (n(2-R)) from Riccati.
        c=s.cancel((a2+2*Y/(n*(2-R))*a1.diff(x)).subs(at0))
        if name=='C':c=s.cancel(c/Y)
        c=s.factor(c.subs(Y**2,g))
        assert not c.has(Y)
        answer.append(c)
    return s.Matrix(answer).subs(E,E0)

def forces(raw,src):
    mat=linear(raw)
    col=column(src)
    M=mat.row_join(col).subs(S,2*R-1)
    for rr,gg,val in [(fra(2,3),-1,fra(308,9)),(fra(7,16),fra(1,32),fra(3848229,8388608)),
                      (1,g,3*g*(g+1)*(2*g-1))]:
        m=M.subs({R:rr,g:gg})
        a=s.factor(m[:3,:].det())
        print('augmented QCM',rr,gg,a)
        assert s.expand(a-val)==0
    for rr,val in [(fra(1,2),6),(1,2)]:
        m=M.subs({R:rr,g:0})
        a=s.factor(m[[0,2],[0,2]].det())
        print('augmented QM',rr,0,a)
        assert a==val

def verify(src):
    raw=head(*src,2)
    losses(src)
    minors(raw)
    forces(raw,src)
    print('PASS')
if __name__=='__main__':
    try:verify(build())
    except Exception:traceback.print_exc();raise SystemExit(3)
