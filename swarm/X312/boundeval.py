"""Sparse exact evaluation of limiting columns and explicit sources on a clock face."""
from swarm.X165.modes import *

def sparse(tab,width=3):
    polys={}
    for name in cap:
        for mono,coeff in terms(tab[name]):
            k,_,y=degree(mono)
            loss=cap[name]-k-y
            assert loss>=0
            if loss>width: continue
            active=[s0 for s0 in osc if s0 in mono]
            if loss>=2 and not active:continue
            val=s.Rational(str(coeff))*s.prod((s.Symbol("osc_"+a) if a in osc else env[a])**i
                                              for a,i in mono.items())/norm[name]
            polys.setdefault((name,loss),[]).append(val)
    return {k:s.Add(*v) for k,v in polys.items()}

def direct_columns(polys,r,t,rate,dx=x):
    """Use a truncated linearized jet consisting of all terms in variables (a,v,x)."""
    mp=vals(r,t)
    directions={X:dx}
    vi=v
    for i in range(10):
        directions[P[i]]=a*rate**i
        directions[V[i]]=vi
        vi=(rate-r)*vi+(a-dx)*t*(-r)**i
    def first(f):
        ans=[]
        for term in s.Add.make_args(f):
            tg=term.free_symbols
            for key in tg.intersection(directions):
                if directions[key]:
                    ans.append(term.diff(key).xreplace(mp)*directions[key])
        return s.expand(s.Add(*ans))
    return s.Matrix([first(polys[k,0]) for k in cap])
