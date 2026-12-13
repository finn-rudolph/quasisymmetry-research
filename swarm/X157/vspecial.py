from vrows import source,group,sub
from flint import fmpq
def check(r,F,y):
    g=r.g
    k,h,X,t,I=g['k'],g['ki']**2,g['x'],g['c03'],g['I2']
    s=k*k*y-t*h-h*h
    r.derivatives.update(x=k*k*y+t*h+2*h*h,k=X*k,ki=-X*g['ki'])
    env=dict(P0=2*X,T0=t+2*h,b20=r.ctx.constant((-6-80*y)/4),b11=r.zero,c21=r.zero)
    for j in 'PT':
        for i in range(1,7):env[j+str(i)]=r.D(env[j+str(i-1)])
    def impose(p):
        z=p.compose(*[env.get(n,q) for n,q in g.items()])
        return r.red(sum(z.subs({'x':1})*s**(j//2)*X**(j%2) for j,z in group(r,z,x=1).items()))
    print('y',y,'Q',impose(3*F['Q']))
if __name__=='__main__':
    r,F=source(3)
    for y in [-fmpq(1,9),fmpq(5,583)]:check(r,F,y)
