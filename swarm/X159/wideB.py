"""Positive directions at the two B points with possible growing tilt."""
from wide import *

def both(q):
    for name,depth,rate,free in [
      ('B2',4,1,{1:[('x','X')]}),
      ('B3',6,2,{1:[('x','X'),('y','Y')],3:[('v','T')]})]:
        print(name)
        T=Recurrence(q,points(q)[name],depth,rate,free).solve(True)
        print('U start',T.xs['u'][3])
        X,Y,t,d,h=sp.symbols("X Y T d h")
        for mp,vs in [({'X':1},[d] if name=='B2' else [Y,t,d,h])]+([({'X':0,'Y':1},[t])] if name=='B3' else []):
            k=5 if mp['X']==0 else depth
            L=[sp.expand(expr(T,f.subs(mp))) for f,(r,key) in zip(T.rows,T.labels) if f.subs(mp) and r<=k]
            gb=sp.groebner(L,*vs,order='grevlex',domain=sp.QQ)
            print(mp,k,'basis',list(gb))
            assert list(gb)==[1]
        if name=='B3':assert all(not f.subs({'X':0,'Y':0}) for f in T.rows)
    print('B2,B3 PASS')
if __name__=='__main__':
    try:both(wide())
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

