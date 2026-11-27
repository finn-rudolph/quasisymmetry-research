# Last updated 2026-11-27 15:28 by X51
"""Direct quadratic compatibility at rational points of the R=0 line support."""
from flint import nmod_mpoly_ctx, nmod_mat, nmod_poly
from a_face import face, NORMAL
from a_f2 import geometry
from a_residue import P

r,J,Q,R,labels,v=geometry(P)
q,rows=face()
fp=nmod_mpoly_ctx.get(q.names,P,"degrevlex")
indexes=[q.names.index(n) for n in NORMAL]


def reduce_poly(f):
    return fp.from_dict({e:int(c.p)*pow(int(c.q),-1,P)%P for e,c in f.to_dict().items()})


hess=[[[reduce_poly(f.derivative(i).derivative(j)) for j in indexes] for i in indexes]
      for f in rows.values()]
for time,b,e42 in [(30745,-3319,1),(30745,-3319,2),(-3953,6262,-32530)]:
    h,s=(3+5*time)%P,(7+11*time)%P
    x=(h,s,pow(h,-1,P),pow(s,-1,P),b%P,e42%P)
    assert not R(*x)
    point=(h,s,x[2],x[3],b%P,(-h*h*s)%P,0,e42%P,h**3*s%P,0)
    mat=nmod_mat([[int(f(*x)) for f in row] for row in J],P)
    N,k=mat.nullspace()
    L,m=mat.transpose().nullspace()
    print("line point",time,b,e42,"rank",mat.rank(),"tangent",[int(f(*x)) for f in v],flush=True)
    if k>2:
        continue
    directions=[[int(N[i,j]) for i in range(4)] for j in range(k)]
    print("kernel directions",directions,flush=True)
    values=[[[int(f(*point)) for f in row] for row in ff] for ff in hess]

    def polar(vv,ww):
        return [sum(vv[i]*ww[j]*M[i][j] for i in range(4) for j in range(4))%P for M in values]

    a=directions[0]
    b=directions[-1]
    coeffs=[polar(a,a),[(2*c)%P for c in polar(a,b)],polar(b,b)]
    polys=[]
    for j in range(m):
        cc=[sum(int(L[i,j])*v for i,v in enumerate(V))%P for V in coeffs]
        if any(cc):
            polys.append(nmod_poly(cc,P))
    if k==1:
        print("unique tangent quadratic compatible",not polys,flush=True)
        continue
    if not polys:
        print("pencil identically zero",flush=True)
        continue
    g=polys[0]
    for f in polys[1:]:
        g=g.gcd(f)
    print("finite pencil gcd",g,"second direction compatible",
          all(f.degree()<2 for f in polys),flush=True)
