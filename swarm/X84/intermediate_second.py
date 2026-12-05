"""Independent actual critical-valuation samples using the referee's row evaluator and finite-ring implementation."""
import sys
from pathlib import Path
from flint import fmpq as Q
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parent/'review'/'c2'))
from own_lib import TR,Chart,PROFILES,solve_linear,solve_normals,raw_table
from stationary_chart import TOP

class Physical(Chart):
    def row(self,k,order=None):
        p=super().row(k,order);i,j=TOP[k]
        i+=int(k not in ('C3','H30','H40'))
        shift=min(self.N*it-self.M*ma-self.K*dj for it,ma,dj,*_ in raw_table(k))+self.K*j-self.N*i
        if shift>=0:return self.r.red(p*self.r.g['q']**shift)
        qi=self.r.names.index('q');terms={}
        for ex,cf in p.terms():
            ee=list(ex);ee[qi]+=shift
            assert ee[qi]>=0,(k,shift)
            terms[tuple(ee)]=cf
        return self.r.ctx.from_dict(terms)

def test(M):
    N=3;K=3;order=6;r0=Q(2)
    r=TR(['c','d','r','X'],{'q':1,'n':1,'z':1},['Y','Y3'],order);g=r.g
    q,c,d,rr,X,n,z=[g[k] for k in ['q','c','d','r','X','n','z']]
    prof={k:r.zero for k in PROFILES};prof['omF']=4*r.one;prof['hF']=-r.one;prof['b']=r.one
    ch=Physical(r,N,M,K,prof)
    U=(1+rr)/16;V=(1+g['ir'])/16+n
    lam=r.red(Q(2,N)*(q**N*(c+d)-q**(N-M)*X))
    ch.put('q',q*lam);ch.put('c',U);ch.put('d',V)
    ch.put('r',16*(N*lam*U+z))
    ch.put('n',N*lam*V+g['Y']+g['ir']**2*ch.field['r']/16)
    ch.put('z',2*N*lam*z+g['Y3'])
    ch.put('X',M*lam*X+q**(N+M)*(-1+2*q**N*(c-d)-q**(2*N))-q**(N-M)*X**2)
    ch.build_jets(c,d,lam,kmax=3);Y,piv=solve_linear(r,ch.row('C3'),'Y')
    ch.put('n',r.subs(ch.field['n'],{'Y':Y}))
    ch.build_jets(c,d,lam,kmax=3);Y3,piv3=solve_linear(r,ch.row('W11'),'Y3')
    ch.put('z',r.subs(ch.field['z'],{'Y3':Y3}))
    ch.build_jets(c,d,lam,kmax=6)
    assert not ch.row('C3') and not ch.row('W11')
    def at(y):
        return r.subs(y,{'r':r.ctx.constant(r0),'ir':r.ctx.constant(1/r0)})
    sub,det=solve_normals(r,[at(ch.row(k)) for k in ('W30','W31')],['n','z'])
    F=r.subs(at(ch.row('H41')),sub);degree=5 if M==1 else 3
    assert all(not r.coeff(F,'q',i) for i in range(degree))
    actual=r.coeff(F,'q',degree)
    cc,dd,xx,rx=s.symbols('c d X r')
    value=s.sympify(str(actual).replace('^','**'),locals={'c':cc,'ic':1/cc,'d':dd,'id':1/dd,'X':xx})
    if M==1:
        line=next(l for l in Path(__file__).with_name('critical_graph_review.txt').read_text().splitlines() if l.startswith('H41 second '))
        t=s.Symbol('x')
        val=s.sympify(line.split(' second ')[1],locals={'r':rx,'c':cc,'d':dd,'x':t})
        expected=s.factor(val.diff(t).subs(rx,2)*xx/(cc*s.Rational(3,32)))
    else:
        from critical_jets import check
        from contextlib import redirect_stdout
        from io import StringIO
        with redirect_stdout(StringIO()):cur=check('review')['H41']
        expected=s.sympify(str(cur).replace('^','**'),locals={'c':cc,'d':dd,'r':rx})
        expected=expected.subs({'r':2,'b':1,'mGGG':0,'lGG':0,'omG':0})*xx**3
    assert s.factor(value-expected)==0,(value,expected)
    print('verified p=1, m=',M,'/3, H41 order',degree,'r=2, c,d,X free, det',det,flush=True)
if __name__=='__main__':
    test(1);test(2);print('complete',flush=True)
