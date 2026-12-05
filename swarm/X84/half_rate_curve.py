"""The generic two-rate half-wall lies on explicit curves; test both constant-profile functions on them."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from itertools import combinations
from flint import fmpq_mpoly_ctx,fmpq
import sympy as s
from half_elimination import prepare

def main(engine):
    with redirect_stdout(StringIO()):(r,h,o,x,_),guards,cc,diag,_=prepare(engine)
    K=fmpq_mpoly_ctx.get(('r','h'))
    def convert(t):
        p=s.Poly(t,r,h,domain='QQ')
        return K.from_dict({m:fmpq(int(a.p),int(a.q)) for m,a in p.terms()})
    def solve(pol):
        M=[]
        for p in pol:
            z=s.Poly(p,o,x)
            M.append([convert(z.coeff_monomial(a)) for a in (o,x,1)])
        for (a,b,c),(d,e,f) in combinations(M,2):
            den=a*e-b*d
            if not den:continue
            no=b*f-e*c;nx=d*c-a*f
            com=den.gcd(no).gcd(nx)
            return no//com,nx//com,den//com
        raise AssertionError
    no,nx,de=solve(cc);po,px,pe=solve(diag)
    print('profile functions agree on both position alternatives',no*pe==po*de,nx*pe==px*de,flush=True)
    for label,N,X,D in [('coeff',no,nx,de),('diag',po,px,pe)]:
        if label=='diag' and no*D==N*de and nx*D==X*de:continue
        log=Path(__file__).with_name('half_radial_quick_review.txt').read_text().splitlines()
        assert log[-1]=='complete'
        radial=s.Poly(s.sympify(next(v.split(' ',1)[1] for v in log if v.startswith('polynomial ')),locals={str(k):k for k in (r,h,o)}),o)
        P=sum((convert(radial.coeff_monomial(o**i))*N**i*D**(2-i) for i in range(3)),K.constant(0))
        base=D
        for u in guards[:-1]:base*=convert(u)
        base*=N-4*D
        safe=[]
        for p,e in P.factor()[1]:
            if base%p==0:continue
            J=[]
            for v in (N,X):
                der=p.derivative('r')*(v.derivative('h')*D-v*D.derivative('h'))-p.derivative('h')*(v.derivative('r')*D-v*D.derivative('r'))
                J.append(bool(der%p))
            safe.append(any(J))
            print(label,'curve degree',p.degrees(),'terms',len(p),'multiplicity',e,'profile derivatives nonzero',J,flush=True)
            if len(p)<65:print('curve',p,flush=True)
        print('admissible factors',len(safe),'all positive-dimensional fixed-profile fibres excluded',all(safe),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
