"""Second calculation of the corner matrices directly in the physical spin.

Use the complex disk longitudinal version. Read the degree <=3 multipliers
on unshifted jets. Vary the spin itself, without a logarithmic derivative.
"""
import re,traceback
from pathlib import Path
from flint import fmpq as Q,fmpq_mpoly
import sympy as s
from complex_disk import Disk,Algebra

names='QCM'
def equations(d):
    raw=d.compute(3)
    p,t,x,n,L=d.get('P0 T0 X n L')
    env={}
    for prefix,f in [('P',p+x),('T',t+n*L**2)]:
        for i in range(3):
            env[prefix+str(i)]=f
            f=d.D(f)
    linefile=Path(__file__).resolve().parent.parent/'X151'/'row_lifts.txt'
    start=dict(Q=raw['Q2'],C=raw['C32'],M=raw['Q3'])
    out=dict(start)
    for line in linefile.read_text().splitlines():
        hdr,_,val=line.partition(' ')
        if not re.fullmatch('(CQ|MC|MQ)[012]',hdr):continue
        label,src,deg=hdr
        val=re.sub(r'\b(x|nu|ni|ki)\b',lambda m:dict(x='X',nu='n',ni='h',ki='L')[m[0]],val)
        a=d.sub(fmpq_mpoly(val,d.ctx),**env)
        b=start[src]
        for _ in range(int(deg)):b=d.D(b)
        out[label]=d.red(out[label]+a*b)
    assert [len(out[k]) for k in names]==[75,369,1070]
    return out

class Linear(Algebra):
    def __init__(self,d):
        self.init('eps J n h R S U V T D b20 b11 c21 c12 c30 pp I2 I4 pp2 e04 e13 e22 e31 e40')
        e,j,n,h,R,S,U,V,T,dx=self.get('eps J n h R S U V T D')
        self.rules=[e*e,j*j+1,n*h-1]
        self.e=e
        X=1+dx*e
        # D denotes the variation of X only. D log k /(j n)=U_normal-X.
        env=dict(k=self.one,L=self.one,X=j*n*X,
                 a=j*n,b=-n,b02=self.g['b20']+j*self.g['b11']+self.one/2-R+(1-4*R)*T*T)
        dp=U-dx
        base,slope=T,V
        for i in range(8):
            env['P'+str(i)]=self.red((j*n)**(i+1)*((-R if i==0 else self.zero)+e*dp*S**i))
            env['T'+str(i)]=self.red((j*n)**i*(base+e*slope))
            base,slope=-R*base,(S-R)*slope+base*dp
        self.env={s:env.get(s,self.g.get(s)) for s in d.names}
        self.wt={s:1 for s in d.names if s.startswith('T')}
        self.wt.update(k=1,L=-1)

    def eval(self,d,f,weight,linear):
        vals={}
        for m,c in f.to_dict().items():
            key=sum(m[d.pos[s]] for s in ['a','b'])
            if key!=linear:continue
            if key:assert not any(m[d.pos[s]] for s in ['c','d','a3','b3','c3','d3'])
            if sum(i*self.wt.get(s,0) for i,s in zip(m,d.names))==weight:vals[m]=c
        p=d.ctx.from_dict(vals)
        assert all(e0<=0 or self.env[k] is not None for e0,k in zip(p.degrees(),d.names))
        return self.red(-self.g['h']**2*p.compose(*(self.env[k] if self.env[k] is not None else self.zero for k in d.names)))

    def row(self,d,f,b):
        e,j,n,h,R,S,U,V,T,dx=self.get('eps J n h R S U V T D')
        base=self.sub(self.eval(d,f,b,0),D=self.zero)
        lin=self.diff(base,'eps')
        assert lin==U*self.diff(lin,'U')+V*self.diff(lin,'V')
        first=self.eval(d,f,b-1,1)
        second=self.eval(d,f,b-2,1)
        assert not self.extract(first,'eps',0)
        assert self.diff(first,'eps')==dx*self.diff(self.diff(first,'eps'),'D')
        col=self.red((2-R)*self.extract(second,'eps',0)
                   +2*T*h*self.diff(self.diff(first,'eps'),'D'))
        return [self.diff(lin,'U'),self.diff(lin,'V'),col]

def verify():
    d=Disk(use_norm=False)
    rows=equations(d)
    w=Linear(d)
    pol=[w.row(d,rows[k],b) for k,b in zip(names,[2,3,2])]
    T,R,S,G=s.symbols('T R S G')
    profile=s.Symbol('Lambda')
    env={'T':T,'R':R,'S':S,'J':s.I,'pp':profile-s.I*s.Symbol('b11')-2*s.Symbol('b20')}
    mat=s.Matrix([[s.expand(s.sympify(str(z).replace('^','**'),locals=env)) for z in row] for row in pol])
    assert mat.free_symbols<={T,R,S,profile},mat
    print('columns U, physical T, (2-R) times forcing')
    for k in range(3):print(names[k],[s.factor(mat[k,i]) for i in range(3)])
    # The remaining profile contribution adds a multiple of the Q row.
    assert all(not z.has(profile) for z in mat[:2,:])
    for col in range(3):
        diff=(S-3)*mat[2,col].diff(profile)-9*mat[0,col]/4
        if col==2:diff=diff.subs(S,2*R-1)
        assert not s.expand(diff)
    print('profile cancellation verified')
    D=[s.expand(mat[[0,i],[0,1]].det()) for i in (1,2)]
    def test(f,r,g):
        return s.factor(s.rem(s.expand(f.subs(R,r)),T*T-g,T))
    rat=s.Rational
    for r,g in [(rat(2,3),-1),(rat(7,16),rat(1,32))]:
        minors=[test(D[0],r,g),test(T*D[1],r,g)]
        print('R,g',r,g,'minors',minors)
        assert s.monic(s.gcd(*minors),S)==S-3
    u,v=[test(m,1,G) for m in (D[0],T*D[1])]
    assert s.monic(s.gcd(u.subs(S,0),v.subs(S,0)),G)==G
    assert s.factor(u.subs(G,-1))==(S-3)*(S-2)*(5*S-3)/2
    res=s.factor(s.resultant(u,v,G))
    print('R=1 resultant',res)
    assert res==rat(32,81)*S*(S-4)**2*(S-3)**5*(S-2)*(S-1)*(2*S-3)**2*(5*S-3)*(4*S*S-8*S+7)
    # Restore the factor 1/(2-R) only at the listed values of R.
    for r,g,want in [(rat(7,16),rat(1,32),rat(3848229,8388608)),(rat(2,3),-1,rat(308,9)),
                     (1,G,3*G*(G+1)*(2*G-1))]:
        det=test(mat.det().subs(S,2*R-1),r,g)/(2-r)
        print('augmented QCM',r,g,det)
        assert s.expand(det-want)==0
    for r,diag,want in [(1,-S*(S-1)/4,2),(rat(1,2),-(2*S-1)**2/16,6)]:
        m=mat.subs({T:0,R:r})
        assert s.simplify(m[:2,:2]-s.diag(2*(S-3)/3,diag))==s.zeros(2)
        assert not m[2,1]
        det=m[[0,2],[0,2]].det().subs(S,2*r-1)/(2-r)
        print('augmented QM',r,0,det)
        assert det==want
    print('PASS')
if __name__=='__main__':
    try:verify()
    except Exception:traceback.print_exc();raise SystemExit(3)
