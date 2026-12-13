"""X165. Two linear endpoint tests and the quadratic zero-spin response.

Uses X162 bounded scalings with distinct variables for the pressure
combination d0 and the second sine. See endpoint.md and second.md.
"""
import sys,traceback
sys.path.insert(0,'swarm/X162')
from bounded import *

def get(tab,m=3):
    polys={}
    for name in cap:
        for mono,coeff in terms(tab[name]):
            k,_,y=degree(mono)
            loss=cap[name]-k-y
            if loss>m:continue
            val=s.Rational(str(coeff))*s.prod((s.Symbol("osc_"+a) if a in osc else env[a])**i for a,i in mono.items())/norm[name]
            key=name,loss
            polys[key]=polys.get(key,s.S.Zero)+val
    return polys

def vals(r,t):
    g=t**2
    e=B+q(1,2)-r+(1-4*r)*g
    c=(-F+16*r**2*g**2+41*r**2*g/4+r**2-15*r*g**2/2-151*r*g/12-4*r/3+7*g**2/6+11*g/3+q(1,2))
    mp={X:1,E:e,C0:c}
    for i in range(10):
        mp[P[i]]=1-r if i==0 else 0
        mp[V[i]]=t*(-r)**i
    return mp

x,a,v=s.symbols('x a v')
def columns(polys,r,t,rate,dx=x):
    mp=vals(r,t)
    dxs={X:dx}
    vi=v
    for i in range(10):
        dxs[P[i]]=a*rate**i
        dxs[V[i]]=vi
        vi=(rate-r)*vi+(a-dx)*t*(-r)**i
    def first(f):
        return sum(co*f.diff(k).xreplace(mp) for k,co in dxs.items() if f.has(k))
    return s.Matrix([s.expand(first(polys[k,0])) for k in cap])

def term(polys,r,t,loss,pair=0,sign=1,diff=False):
    mp=vals(r,t)
    mp.update({s.Symbol("osc_"+k):0 for k in osc})
    var=None
    if pair:
        var=s.Symbol("osc_"+osc[2*(pair-1)])
        mp[var]=s.I*n**pair
        mp[s.Symbol("osc_"+osc[2*(pair-1)+1])]=-sign*n**pair
    def at(f):
        if pair:f=f.diff(var)*mp[var]+f.diff(s.Symbol("osc_"+osc[2*(pair-1)+1]))*mp[s.Symbol("osc_"+osc[2*(pair-1)+1])]
        if diff:f=f.diff(X)
        return s.expand(f.xreplace(mp))
    return s.Matrix([at(polys.get((k,loss),s.S.Zero)) for k in cap])

def first(ps):
    r=s.S.One
    for g,sign in [(-1,1),(-1,-1),(q(1,2),1),(q(1,2),-1)]:
        t=sign*s.sqrt(g)
        rel={B:0,F:0}
        print('g',g,'spin',t)
        # Rate one response at Z, after the Riccati comparison.
        v1=(columns(ps,r,t,1,2*t/n).subs(v,t*a)+term(ps,r,t,1)).subs(rel)
        aa=s.solve(v1[0],a)[0]
        rem=s.factor(v1[1].subs(a,aa))
        print('Q solves',aa,'C gives',rem)
        assert s.cancel(rem-((3*d-26)/(4*n) if g==-1 else -1/(8*n)))==0
        if g==-1:
            opp=term(ps,r,t,1,1,-1).subs(rel)
            assert opp==s.Matrix([0,0,2*t*n,-4*t*n/15])
            print('opposite column',opp)
            rr=columns(ps,r,t,2).subs(rel)+opp
            sol=s.solve(rr[0],a)[0]
            checks=rr.subs(a,sol).applyfunc(s.factor)
            print('rate two post Q',checks)
            assert s.expand(checks[1]-t*x*(54-5*d)/4)==0
            assert s.expand(checks[2]-((21*d-234)*x+2*t*n))==0


def second(ps):
    rr=q(2,3)
    for r,t,want in [(rr,s.I,-58*s.I),(rr,-s.I,58*s.I),
                     (q(7,16),-s.sqrt(2)/8,3749745*s.sqrt(2)/1048576),(q(7,16),s.sqrt(2)/8,-3749745*s.sqrt(2)/1048576),
                     (s.S.One,T,-4*T*(2*T**2-1)*(3*T**2+2))]:
        mr=columns(ps,r,t,S,0)[:3,:].jacobian((a,v))
        src=term(ps,r,t,3,2)+2*t/(n*(2-r))*term(ps,r,t,2,2,1,True)
        det=s.factor(mr.row_join(src[:3,:]).subs(S,3*r-2).det())
        print('R',r,'spin',t,'source',src[:3,:].T,'det',det)
        assert src[:3,:]==s.Matrix([0,-q(1,2),-12*t])
        assert s.expand(det-want)==0
        if r==1:
            z=mr.subs(S,1)*s.Matrix([1,T])
            print('Riccati restricted',list(map(s.factor,z[:2])))
            assert s.expand(z[1]-3*T*z[0])==0
    for g,sign in [(q(-2,3),1),(q(-2,3),-1),(q(1,2),1),(q(1,2),-1)]:
        print('transverse',g,'sign',sign)
        t=sign*s.sqrt(g)
        j0=columns(ps,s.S.One,t,S).jacobian((x,a,v)).subs({B:0,F:0})
        det=s.factor(j0[:2,1:].det())
        print('QC',det,'rational roots',s.ground_roots(det,S))
        assert all(p>=2 for p in s.ground_roots(det,S))
        both=[s.factor(j0[[0,1,i],:].subs(S,2).det()) for i in (2,3)]
        print('rate two minors',*both)
        assert all(p.free_symbols=={d} for p in both)
        assert s.gcd(*both)==1


def zero(ps):
    e=s.symbols('e')
    for r in (q(1,2),s.S.One):
        print('zero spin R',r)
        ss=3*r-2
        mp=vals(r,s.S.Zero)
        mp[X]=1+x*e**2
        for i in range(10):
            mp[P[i]]+=e**2*a*(2*ss)**i
            mp[V[i]]+=e*v*(ss-r)**i
        def val(k):
            return ps[k,0].xreplace(mp).subs({B:0,F:0}).expand()
        assert all(val(k).coeff(e,1)==0 for k in 'QM')
        assert val('C').coeff(e,1)==-ss*(ss-1)*v/4 if r==1 else val('C').coeff(e,1)==-v/4
        ans=s.solve(val('Q').coeff(e,2),a)[0]
        post=val('M').coeff(e,2).subs(a,ans).expand()
        print('linear C',val('C').coeff(e,1),'U from Q',ans,'M after Q',post)
        slope=term(ps,r,s.S.Zero,2,2,1,True)[2]
        direct=term(ps,r,s.S.Zero,3,2)
        assert direct[:3,:]==s.Matrix([0,-q(1,2),0])
        f=ps['M',3]
        resp=(f.diff(s.Symbol('osc_c'))*s.I*n**2-f.diff(s.Symbol('osc_d'))*n**2)
        linear=s.factor(resp.xreplace(mp).expand().coeff(e,1))
        print('second M X slope',slope,'spin change',linear)
        amp=s.Symbol('amp')
        if r==q(1,2):
            assert post.subs(x,0)==2*v**2
            total=post.subs(x,0)+amp*(slope*v/n+linear)
            print('after C and Riccati',s.factor(total.subs(v,-2*amp)))
            assert s.expand(total.subs(v,-2*amp))==30*amp**2
        else:
            src=term(ps,r,s.S.Zero,1).subs(B,0)
            print('unforced H',src[:3,:].T)
            assert src[:3,:]==s.Matrix([0,d/(4*n),0])
            assert post==2*d*x-4*v**2 and slope==-2*n
            Z=s.Symbol('Z')
            ell=d*Z/n-2*amp*Z**3
            tot=post.subs({x:-Z*ell/n,v:ell})-amp*Z**3*slope*ell/n
            print('M log squared',s.factor(tot))
            assert s.expand(tot).coeff(Z,6)==-20*amp**2


if __name__=='__main__':
    try:
        ps=get(reduced(raw(),width=4))
        first(ps)
        second(ps)
        zero(ps)
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
