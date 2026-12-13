"""k²/G=Y ->0 in a signed p pole, T/p -> -j. Only Q3 needed."""
from end_fast import *
from testhor import run
def point(N=10):
 q=End('u');q.init()
 G=Fast(q,N);G.solve(False)
 X,Y,B,V,A,C,W,d,h=G.ctx.gens()
 K=[f.subs(dict(X=0,Y=1,V=0,W=0)) for f in G.red]
 r=run(K,['A','B'])
 return r
if __name__=='__main__':point(*map(int,sys.argv[1:]))
