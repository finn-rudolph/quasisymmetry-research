from regular_zero import *
from indicial import fac
from pathlib import Path
from flint import fmpq_mpoly
def data(num=0,src=None):
    if src is None:
        a=ring()
        file=Path(__file__).resolve().parent/'scratch'/f'regzero{num}.txt'
        if file.is_file():
            return a,{v:fmpq_mpoly(h,a.ctx) for v,h in (t.split(' ',1) for t in file.read_text().splitlines())}
    r,F=initial(num,src)
    h={key:r.red(f*r.k**max(group(r,f,ki=1,k=-1))) for key,f in F.items()}
    assert all(f.degrees()[r.idx['ki']]<=0 for f in h.values())
    if src is None:file.write_text(''.join(key+' '+str(f)+'\n' for key,f in h.items()))
    return r,h
def jets(r,F,N):
    q=[]
    for i in range(N+1):
        q.append({key:f.subs({'k':0}) for key,f in F.items()})
        if i<N:F={t:r.D(h) for t,h in F.items()}
    return q
def base_env():
    t,b,s,v=sp.symbols("m b s v")
    return dict(J=J,nu=n,ni=1/n,k=0,ki=0,R0=J*n*t,V0=v)
def inspect(r,h,N=3):
    rows=jets(r,h,N)
    for j,F in enumerate(rows):
        print('order',j,flush=True)
        for key,f in F.items():
            rr,vv='R'+str(j+1),'V'+str(j+1)
            deg0=f.degrees()
            others=[(t,int(d)) for t,d in zip(r.names,deg0) if d>0 and t[0] in 'RV']
            co=[fac(coeff(r,f.derivative(r.idx[t]),base_env())) for t in [rr,vv]]
            print(key,len(f),others,co,flush=True)
    y,v=sp.symbols('R1 V1')
    z={key:fac(coeff(r,f,base_env())) for key,f in rows[0].items()}
    a0=z['Q']
    print('Q',a0,flush=True)
    for key,h0 in z.items():
        ratio=fac(h0.diff(v)/a0.diff(v))
        print(key,ratio,fac(h0-ratio*a0),flush=True)
if __name__=='__main__':
    import sys
    arg=[int(x) for x in sys.argv[1:]]
    inspect(*data(arg[0]),*arg[1:])
