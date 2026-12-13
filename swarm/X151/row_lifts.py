"""Explicit differential combinations producing Q,C,M,N,A,B.
Only the three multipliers of Q_j in M require computation. All other
coefficients were already explicit. Re-evaluate by direct multiplication.
"""
from speed import raw,group
from reduced import reduce,step
from pole7 import lower,parse
from math import comb
import hashlib
def check(r,rows,full=True):
    g=r.g
    x,p,T,I,B,n,ni,K,h=g['x'],g['P0'],g['T0'],g['I2'],g['b11'],r.nu,r.ni,r.k**2,r.ki**2
    Q,C0,H0=rows['Q2'],rows['C32'],rows['H']
    def dj(y,j):
        for _ in range(j):y=r.D(y)
        return y
    slope=K*ni/8
    cm=[-5*(x*x+n*n)*slope,x*slope,slope]
    C=r.red(C0-sum(c*dj(Q,i) for i,c in enumerate(cm)))
    u=14*n*h*h-16*h*T-4*h*I-2*n
    v=h*(-10*x-16*p/3)+x*(4*g['b02']+2*g['pp'])*ni**2+ni*(80*x*T/3+8*x*I+16*p*T+8*p*I-16*g['T1']+2*B)
    z=h/4+3*ni**2*K*x**2/4-(7*T+3*I)*ni/2+K/2
    # Track multipliers in the raw basis. M = Q3 + c0*C32 + c1*DC32
    #                                    + sum(m[i]*D^i Q).
    c0=-4*x*p*ni-u
    c1=2*x*ni
    M=r.red(H0-z*dj(Q,2))
    m=[r.red(u*cm[i]-[r.zero,3*v/8,z][i]) for i in range(3)]
    def drop(f,j):
        for power in [4,2]:
            if power<j:break
            for i in (3,2,1):
                while True:
                    layer=group(r,f,k=1,ki=-1).get(power,r.zero)
                    q=divmod(layer,g['P'+str(i)])[0]
                    if not q:break
                    q=3*q/2
                    f=r.red(f-q*dj(h*Q,i-1))
                    for l in range(i):m[l]=r.red(m[l]-q*comb(i-1,l)*dj(h,i-1-l))
        return f
    M=drop(M,4)
    M=drop(r.red(M-3*v*dj(Q,1)/8-u*C),2)
    assert M==r.red(rows['Q3']+c0*C0+c1*dj(C0,1)+sum(c*dj(Q,i) for i,c in enumerate(m)))
    a=reduce(r,rows)
    assert C==a['C']
    assert M==step(r,a)
    print('C = C32 + sum(CQj D^j Q2)',flush=True)
    for i,y in enumerate(cm):print('CQ'+str(i),-y,flush=True)
    print('M = Q3 + sum(MCj D^j C32) + sum(MQj D^j Q2)',flush=True)
    for i,y in enumerate([c0,c1]):print('MC'+str(i),r.red(y),flush=True)
    for i,y in enumerate(m):print('MQ'+str(i),r.red(y),flush=True)
    fs={'Q':Q,'C':C,'M':M}
    if full:
        base=dict(fs)
        for tag,orig,path in [('N','C43','drop43'),('A','C42','drop42'),('B','Q4','dropQ4')]:
            coeffs=parse(r,path)
            assert all(k[0] in base and set(k[1:])<=set('1') for k in coeffs)
            fs[tag]=r.red(rows[orig]-sum(z*dj(base[k[0]],len(k)-1) for k,z in coeffs.items()))
            assert fs[tag]==lower(r,base,rows[orig],path)
    for k,f in fs.items():
        assert f.degrees()[r.idx['pi']]<=0
        print(k,'terms',len(f),'top P,T',[max(i for i in range(13) if f.degrees()[r.idx[q+str(i)]]>0) for q in 'PT'],'sha256',hashlib.sha256(str(f).encode()).hexdigest(),flush=True)
    print('ROW_LIFTS_PASS',flush=True)
    return fs
if __name__=='__main__':check(*raw(4))
