"""Mixed linear span and quadratic consistency on H2 at zero z."""
from hminus import *
def check(n):
    for D in [fmpq(-21,11),fmpq(-3,8)]:
        print('profile',D)
        q=fullnormal(setup(),2,val=D)
        h,mat=rows(q,2,n)
        P=rank(q,mat)
        init=dict(m=0,z=0,x=0)
        M=sp.Matrix([[sp.Rational(str(f.subs(init))) for f in row[:-1]] for row in mat])
        print('ker',[list(v) for v in M.nullspace()])
        ker,=M.nullspace()
        mp={k:q.one*qq(v) for k,v in zip(q.cols,ker)}
        Z=combine(q,P,[q.map(q.cut(f,2).subs(init),c=q.zero,**mp) for f in h])
        Z=basis(q,Z)
        print('projected basis',Z,flush=True)
        assert q.one in Z
if __name__=='__main__':
    try:check(int(sys.argv[1]))
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

