"""Exact interior oscillatory strength coefficients of X144's cable."""
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,'swarm/X144')
import cable as c
X=c.start()
for j in range(1,4):
    X=c.correct(X,j)
    f=c.osc(c.take(c.fields(X,j)[5],j))
    print(j,len(f), 'terms, all traces zero', c.circle(f)=={})
    if j<=2:
        print([(a,b,n,str(v)) for (d,a,b,n),v in sorted(f.items()) if n>0])
    if j==3:
        print('constant spatial coefficient',[(n,str(v)) for (d,a,b,n),v in sorted(f.items()) if n>0 and a+b==0])

