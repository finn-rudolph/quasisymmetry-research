"""Half-integer powers on the boundary x=1, large tilt."""
from hfront import *
def setup(q):
    g=q.g
    a,d,y=g['a'],g['d'],g['y']
    mp=dict(a=a+d*y/12)
    q.FF['a']-=d*q.FF['y']/12
    q.FF={k:q.map(f,**mp) for k,f in q.FF.items()}
    q.R0=q.map(q.R0,**mp)
    q.N0=q.map(q.N0,**mp)
    return q
def solve(N,verbose=True):
    q=setup(build())
    free={2:[('u','X'),('v','V')],4:[('b','B'),('y','Y')],7:[('b','J')],8:[('z','U')]}
    T=Recurrence(q,point(q),N,sp.Rational(-1,2),free,names='X V Y B J U d h')
    T.solve(verbose)
    if N>=10:print('w slot',T.xs['K'][10])
    return T
if __name__=='__main__':
    try:solve(int(sys.argv[1]))
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

