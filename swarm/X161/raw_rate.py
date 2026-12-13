"""Indicial test from the two earliest norm rows only."""
import traceback
from flint import fmpq as Q
from complex_disk import Disk
from raw_clock import Clock

def rate(d,rows):
    k,h,x,n,J=d.get('k h X n J')
    Q0=rows['Q2'];C0=rows['C32']
    q=d.D(Q0)
    L=d.red(C0-k*k*h*(d.D(q)-x*q)/8)
    # Expand at x=J*n+O(r), assigning X to x-J*n.
    wt={v:1 for v in d.names if v[0]=='T'}
    wt.update(k=1,L=-1,X=-1,a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)
    for f,b in [(Q0,2),(L,3)]:
        part=d.sub(f,X=x+J*n)
        val={m:sum(wt.get(s,0)*v for v,s in zip(m,d.names)) for m in part.to_dict()}
        print('bounds',len(part),max(val.values()),b)
        if max(val.values())>b:
            print('excess',str(d.ctx.from_dict({m:z for m,z in part.to_dict().items() if val[m]>b}))[:1100])
        assert max(val.values())<=b
        assert all(all(not m[d.pos[k]] for k in ['a','b','c','d']) for m,v in val.items() if v==b)
    for g0 in (Q(-1),Q(1,2)):
        t=Clock(g0,1,1,symbolic=True)
        eq=t.pull(d,dict(Q2=Q0,L=L),['Q2','L'])
        q0=eq['Q2'][0,1];l0=eq['L'][1,1]
        assert not eq['L'][1,0]
        print('g',g0,'linear terms',q0,l0)
        a='K01';b='Y01'
        for f in (q0,l0):
            assert f==sum(t.diff(f,s)*t.g[s] for s in [a,b])
        det=t.red(t.diff(q0,a)*t.diff(l0,b)-t.diff(q0,b)*t.diff(l0,a))
        print('determinant',det)
        S=t.g['S']
        other=-(S-2)*(5*S-3) if g0<0 else 3*S**2-7*S+6
        assert det==t.n*S*(S-1)*(S-3)*other/4
    print('PASS')
if __name__=='__main__':
    try:
        disk=Disk()
        rate(disk,disk.compute(3))
    except Exception:traceback.print_exc();raise SystemExit(3)
