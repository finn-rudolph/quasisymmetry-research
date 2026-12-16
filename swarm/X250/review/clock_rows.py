"""Read the four pressure polynomials. Check X250 §4 against another disk export.
swarm/sw run X250 swarm/X250/review/clock_rows.py
"""
import re,sys
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import sympy as sp
names='k ki nu ni x P0 P1 P2 P3 P4 P5 P6 T0 T1 T2 T3 T4 T5 T6 a b c d a3 c3 b20 b11 b02 c30 c21 c12 e31 e22 e13 e04 I2 I4 pp pp2'.split()
def tables():
    ans={}
    for name,scale in zip(['Q2','C','M','N'],[3,24,12,360]):
        src=Path('lean-pressure/QS/Data/RowLiftJet'+name+'.lean').read_text()
        name0='jet_'+name+'_0'
        src=src.split('def '+name0,1)[1].split('def jet_'+name+'_1',1)[0]
        chunks=re.findall(r'(?:^|def '+name0+r')_c(\d+) : CPoly',src)
        if chunks:
            assert chunks==re.findall(name0+r'_c(\d+)',src.split('List.flatten')[1])
        pairs=re.findall(r'Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)',src)
        assert len(pairs)==src.count('Int.')>0
        terms={}
        for kind,c,m in pairs:
            e=tuple(int(m).to_bytes(39,'little'))
            assert e not in terms
            terms[e]=Fraction(int(c) if kind=='ofNat' else -1-int(c),scale)
        ans[name[0]]=terms
    return ans

def compare(rows):
    sys.path.insert(0,'swarm/X161')
    from rows import build
    r,F=build()
    mp=dict(ki='L',nu='n',ni='h',x='X')
    idx=[r.names.index(mp.get(k,k)) for k in names]
    for key,poly in F.items():
        comp={}
        for m,c in poly.to_dict().items():
            e=tuple(int(m[i]) for i in idx)
            assert sum(m)==sum(e) and e not in comp
            comp[e]=Fraction(str(c))
        assert comp==rows[key]
        print(key,'all',len(comp),'terms match X161')

def clock(rows):
    T,S,n,X,B,F,E,C,d,b,r=sp.symbols('T S n X B F E C d b r')
    g=T**2
    j=sp.I
    J=j*n
    U=sp.symbols('u0:7')
    V=sp.symbols('v0:7')
    env=dict(zip(names,sp.symbols(' '.join('raw_'+name for name in names))))
    env.update(k=1,ki=1,nu=n,ni=1/n,x=J*X,b20=b,b02=b+E,b11=-j*B,c21=-j*F,c12=r,c30=r+C,pp=2-2*b+2*E-d)
    for z in range(7):
        env['P'+str(z)]=J**(z+1)*U[z]
        env['T'+str(z)]=J**z*V[z]
    zenith={X:1,**dict.fromkeys(U,0),**{v:(-1)**k*T for k,v in enumerate(V)}}
    forced={E:B-sp.Rational(1,2)-3*g,C:(58*g*g+8*g+1)/6-F}
    groups=defaultdict(lambda:[0]*4)
    for h,(key,cap) in enumerate(zip('QCMN',(2,3,2,4))):
        dist={}
        for m,c in rows[key].items():
            loss=cap-m[0]+m[1]-sum(m[12:19])
            assert loss>=0
            pair=tuple(m[19:25])
            typ=(sum(pair[:2]),sum(pair[2:4]),sum(pair[4:]))
            assert sum(bool(e) for e in typ)<=1
            a,b2,c3=typ
            assert a<=2 and b2<=1 and c3<=1
            if typ!=(0,0,0):
                dist[typ]=min(dist.get(typ,100),loss)
                assert loss>=(4 if c3 or a==2 else a+2*b2)
            if (a==2 or c3 or loss>1+a+2*b2):continue
            coeff=sp.Rational(c.numerator,c.denominator)/J**(2+(h==3))
            for k,e in enumerate(m):
                if e and not 19<=k<25: coeff*=env[names[k]]**e
            if a+b2:
                idx=pair.index(1)
                line=1+idx//2
                groups[loss,line][h]+=coeff*n**line*(j if idx%2==0 else -1)
                if line==1: groups[loss,-line][h]+=coeff*n*(j if idx%2==0 else 1)
            else:
                groups[loss,0][h]+=coeff
        print(key,'losses',dict(sorted(dist.items())))
    P={k:sp.Matrix(v) for k,v in groups.items()}
    for line in (1,2):
        assert sp.expand(P[line,line].subs(X,1))==sp.zeros(4,1)
    alg=lambda m:m.applyfunc(sp.expand)
    top=P[0,0]
    at=lambda p:alg(p.xreplace(zenith).xreplace(forced))
    print('steady equations',alg(top.xreplace(zenith)).T)
    assert at(top)==sp.zeros(4,1)
    # Linear jet variations. Sum the finite geometric progression for spin.
    jets=[X]+list(U)+list(V)
    variations=[[1,0,0]]+[[0,S**k,0] for k in range(7)]
    for k in range(7):
        q=sum((S-1)**(k-1-i)*(-1)**i for i in range(k))*T
        variations.append([-q,q,(S-1)**k])
    columns=alg(at(top.jacobian(jets))*sp.Matrix(variations))
    D=columns[:,1:]
    x=columns[:,0]
    def minors(k):
        src=at(P[k+1,k])+2*T/n*(x.subs(S,1) if not k else at(P[k,k].diff(X)))
        aug=D.subs(S,1).row_join(src)
        return [sp.factor(aug[[0,1,i],:].det()) for i in (2,3)]
    m,h=minors(2)
    print('second',m,h)
    assert sp.expand(m+4*T*(2*g-1)*(3*g+2))==sp.expand(h-32*T*(4*g*g+g-1)/15)==0
    assert sp.gcd(m,h)==T
    m,_=minors(1)
    print('first',m)
    assert sp.expand(m-3*g*(g+1)*(2*g-1))==0
    m,h=minors(0)
    p=sp.cancel(-n*(15*h+4*m)/(2*T))
    print('unforced',sp.factor(p))
    for a0,y in [(sp.Rational(1,2),-sp.Rational(1,2)),(-1,3*d-26-9*B)]:
        assert sp.rem(p-y,g-a0,T)==0
    for t in (j,-j):
        subs={T:t,B:0,F:0,d:sp.Rational(26,3)}
        M=columns.subs(subs)
        assert sp.expand(M[:2,1:].det()-(S-3)*(S-2)*(5*S-3)/2)==0
        opp=alg(at(P[1,-1]).subs(subs)/n)
        assert opp==sp.Matrix([0,0,2*t,-4*t/15])
        ker=sp.Matrix([2*t/3,1])
        m=M.subs(S,2)
        assert m[:,1:]*ker==sp.zeros(4,1)
        det=m[:,:2].row_join(M[:,1:].diff(S).subs(S,2)*ker).row_join(opp).det()
        print('order two',t,det)
        assert det==-448*t/45 and m[:3,:2].row_join(opp[:3,:]).det()!=0

if __name__=='__main__':
    polynomials=tables()
    compare(polynomials)
    clock(polynomials)
