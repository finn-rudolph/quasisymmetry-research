"""Check the five boundary identities and evaluate their radial limits."""
from collections import defaultdict
from math import comb

from flint import fmpq, fmpq_mpoly_ctx

from generators import DEGREES, STATE_DEGREES, UNITS, data, own

R = fmpq_mpoly_ctx.get(("a","u","v","e","h"))
RG = fmpq_mpoly_ctx.get(("a","u","v","e","g"))


def sources(position=(1,3,5)):
    """Boundary at G indeterminate and state limit at the specified direction."""
    boundary, state = [], []
    omidx = own.PROF.index("omF")
    t0,c0,d0 = map(fmpq,position)
    for i,deg in enumerate(DEGREES):
        b,s = defaultdict(fmpq),defaultdict(fmpq)
        unit = t0**UNITS[i//3]*c0*d0
        for (t,c,d,a,u,v,e,*prof),co in data(i):
            vd = a+u+v+2*e
            if vd == deg:
                k = prof[omidx]
                assert sum(prof) == k
                # The accepted single-unit boundary formula allows positions (1,1,1).
                for j in range(k+1):
                    b[a,u,v,e,j] += co*comb(k,j)*4**(k-j)*16**j
            if t+c+d+vd == STATE_DEGREES[i]:
                assert not any(prof)
                s[a,u,v,e,deg-vd] += co*t0**t*c0**c*d0**d/unit
        boundary.append(RG.from_dict(dict(b)))
        state.append(R.from_dict(dict(s)))
    return boundary,state


def corrected(relation,boundary,state):
    degrees={DEGREES[i]+a+u+v+2*e for i,a,u,v,e,g,c in relation}
    assert len(degrees)==1
    b,s = RG.constant(0),R.constant(0)
    for i,a,u,v,e,g,c in relation:
        b += RG.from_dict({(a,u,v,e,g):c})*boundary[i]
        if g==0:
            s += R.from_dict({(a,u,v,e,0):c})*state[i]
    assert not b and all(m[-1]>0 for m,c in s.terms())
    return s//R.gen(4)
