from hnormal import *
def spec(N=7,Y=1,full=0):
 q=Normal()
 q.prepare(2,1,bool(full))
 F=list(q.iterate(N))
 M=q.matrix(F,Y,extra={'m':0} if full else {})
 d=sp.Symbol('d')
 for dv in [-sp.Rational(3,4),-sp.Rational(21,11),-sp.Rational(3,8),0]:
    V=M.subs(d,dv)
    print(dv,'rank',V.rref()[1])
    print('kernels', [list(x) for x in V.nullspace()])
if __name__=='__main__':spec(*map(int,sys.argv[1:]))
