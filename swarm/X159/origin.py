"""Small sector x=Y=0 at P allowing the resonant cubic coefficient."""
from wide import wide,points,Recurrence,sp,expr
def check(q):
    free={1:[('s','B')],2:[('v','T'),('a','A')]}
    # x=Y=0 is an invariant subspace. Restrict beforehand.
    q.vars=[k for k in q.vars if k not in ('x','y')]
    for k in ('x','y'):assert not q.FF[k].subs(dict(x=0,y=0))
    q.FF={k:f.subs(dict(x=0,y=0)) for k,f in q.FF.items() if k in q.vars}
    q.R0=q.R0.subs(dict(x=0,y=0))
    q.H0=q.H0.subs(dict(x=0,y=0))
    S=Recurrence(q,points(q)['P'],11,2,free,second='H').solve(True)
    a,t=sp.symbols('A T')
    U=S.xs['u'][4]
    print('U4',U)
    for loc,vars in [(dict(B=1),[a,t]),(dict(B=0,T=1),[a]),(dict(B=0,T=0),[a])]:
        def convert(f):return sp.expand(expr(S,f.subs(loc)))
        G=sp.groebner([convert(f) for f in S.rows],*vars,order='grevlex',domain=sp.QQ)
        print(loc,'basis',list(map(sp.factor,G)))
        assert not G.reduce(sp.expand(convert(U)**4))[1]
    print('U vanishes PASS')
if __name__=='__main__':
    try:check(wide())
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

