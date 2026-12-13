import sys
sys.path.append('swarm/X151')
import pole7
a,F=pole7.build(True)
pr=a.names[a.idx["b20"]:]
print('params',pr)
for j,f in F.items():
    print(j,len(f))
    s0=dict(nu=3,k=1,ki=-1,ni=-3,x=1,I2=1,b11=2,b02=4,pp=4,**{f"{v}{k}":k+1 for v in 'PT' for k in range(13)})
    r=pole7.group(a,f,**s0)
    for d,z in sorted(r.items()):
        print(d,len(z),[t for t in pr if t not in s0 and z.degrees()[a.idx[t]]>0], z if len(z)<5 else '')
    d0=dict(C=5,Q=4,M=4,N=7,A=0,B=0)[j]
    for t in pr:
        if t not in s0 and f.degrees()[a.idx[t]]>0:
            q=f.derivative(a.idx[t])
            print('coeff',t,len(q),d0-min(pole7.group(a,q,**s0)), q if len(q)<10 else '...')
