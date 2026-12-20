"""Referee supplement. Real P5 solutions keeping only H or only L.
The starting guesses carry no proof burden. Only rational operations at verification.
"""
from disk import (Frenet, normal, A, w, I, Ki, b, u, K, one,
                  subst, exponents, fmpq_mpoly_ctx, Q, names, ctx)
from flint import fmpq_mat
import traceback,sys

cube=fmpq_mpoly_ctx.get(('A','W','I'))
xyz=cube.gens()
def clear(z,branch):
    z=subst(z,{'V':branch*w*(1-2*A*I*I)/4})
    # Multiply by positive powers of A and even powers of W as needed.
    Z=dict(exponents(z))
    a=max(0,-min(m[0] for m in Z))
    h=2*max(0,(-min(m[1] for m in Z)+1)//2)
    return cube.from_dict({(i+a,j+h,l):c for (i,j,l),c in Z.items()})

def certify(fs,extras,seed):
    pt=[Q(x,10**18) for x in seed]
    h=Q(1,10**10)
    assert pt[0]-h>1 and abs(pt[1])>h and pt[2]>h
    print('  center A,omega,I',*[str(x) for x in pt],'radius',h)
    inv=fmpq_mat([[z.derivative(i)(*pt) for i in range(3)] for z in fs]).inv()
    # Use coordinates t in [-1,1]^3. Iteration is
    # T(t) = t - DF(pt)^(-1) F(pt+h*t)/h.
    args=[x+h*t for x,t in zip(pt,xyz)]
    scaled=[z.compose(*args) for z in fs]
    for i,t in enumerate(xyz):
        rhs=t-sum((z*inv[i,j] for j,z in enumerate(scaled)),cube.constant(0))/h
        coeffs=rhs.to_dict()
        assert sum(map(abs,coeffs.values()))<Q(1,1000)
        assert sum(sum(m)*abs(c) for m,c in coeffs.items())<Q(1,1000)
    signs=[]
    for z in extras:
        coeffs=z.compose(*args).to_dict()
        c=coeffs.pop((0,0,0))
        assert abs(c)>sum(map(abs,coeffs.values()))
        signs.append('+' if c>0 else '-')
    print('  sup norm and contraction < 1/1000, signs (omitted test, pp, 1-2AI^2)',*signs)

def crosscheck(s,F,d,J,H,L):
    # Independent comparison to X312's scalar reconstruction and X313's
    # contraction after reinstating the fourth pole.
    from projection import Regular, Project, redirect_stdout, io
    p=Regular(1)
    with redirect_stdout(io.StringIO()):
        p.complete3()
        p.complete4()
    def translate(z):
        order=[p.names['B' if k=='b' else k] for k in names]
        return ctx.from_dict({tuple(m[i] for i in order):c for m,c in z.to_dict().items()})
    assert (F,d,J)==tuple(map(translate,(p.y3,p.d4,p.y4)))
    assert s.values['pp']==translate(p.source['pp'])
    assert all(s.rows[k]==translate(z) for k,z in p.data.items())
    x,y,t=p.V[4]
    p.V[4]=x,y+p.y4*p.B*p.g['Ki']*p.u**4,t
    p.forward(4)
    alt=Project(p)
    alt.sources(True)
    alt.shapes(True)
    out=alt.contract()
    assert (H,L)==(translate(out['H']),translate(out['L']))
    print('  matched P5 rows, pp, residues and H,L to scalar engine with fourth pole restored')

def main():
    s=Frenet(1)
    F,d,J,_=s.reduced()
    # The degree-four solve used the regular third shape (valid when F=0).
    # Audit every P5 coefficient, including the unused ones.
    assert not any(s.rows[key] for key in ('Q2','Q3','C32'))
    assert s.rows['Q4']==normal(39*w**4*F*K**2/5)
    assert s.rows['C42']==normal(d+3*w**3*F*K**2/5)
    assert s.rows['C43']==normal(-4*w**3*F*b*K/5)
    # Undo the degree-four deletion. L is evaluated even when H fails.
    x,y,t=s.shape[4]
    s.shape[4]=x,y+J*b*Ki*u**4,t
    s.solve(5)
    H,L=s.tests().values()
    assert H==normal(-8*w*w*I*I*J/3)
    print('all P5 rows checked, original H,L lengths',len(H),len(L))
    crosscheck(s,F,d,J,H,L)
    # Exact centers after refining guesses from X312/jacobi.txt (H)
    # and a numerical search (L). Entries in units of 10^-18.
    for branch,seeds in enumerate([
        ((2450689937160762224,488290670277643766,291280360724253132),
         (2418860393772980550,492716438943240625,292782671697679403)),
        ((3410398961549778472,205167129821871801,189757630626210987),
         (1046692920309253317,-656799397171820207,2016741077045449235))]):
        for key,test,other,seed in zip(('H','L'),(H,L),(L,H),seeds):
            print('branch',branch,'keep',key)
            fs=[clear(z,branch) for z in (F,d,test)]
            extras=[clear(z,branch) for z in (other,s.values['pp'],one-2*A*I*I)]
            certify(fs,extras,seed)
    print('PASS. Each deletion fails on each full-speed branch.')
if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('Assertions required')
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
