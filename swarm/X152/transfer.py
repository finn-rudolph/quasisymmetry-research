"""Arclength-jet tests at a finite nonzero value of the exponential."""
from flint import fmpq_mpoly, fmpq
from pathlib import Path
from meridian import Meridian
from check import pair_power
import re


def force(r):
    r.p.update(c03=0)
    for j, m, a, b in [(1,1,'a','b'),(2,2,'c','d'),(3,1,'a3','b3'),(3,3,'c3','d3')]:
        ca, si = pair_power(r.x, r.y, m, r.one, r.z)
        r.osc[j] = r.osc.get(j,r.z)+r.q**((j-m)//2)*(ca*r.g[a]+si*r.g[b])
        r.d[a], r.d[b] = -m*r.n*r.g[b], m*r.n*r.g[a]


pairs = 'a b c d a3 b3 c3 d3'


def jets(r, names):
    for s in names:
        for j in range(9):
            r.d[s+str(j)] = r.g[s+str(j+1)]
        r.block.append(s+'9')


def raw(top=4):
    r = Meridian(pairs+' X J '+' '.join(s+str(i) for s in 'PT' for i in range(10)))
    x, p, y, n, k, L, I = r.get('X P0 T0 n k L I2')
    r.sigma = -x*r.h
    r.tau = I+y-n*L**2
    r.d.update(k=k*(p-x), L=L*(x-p), X=x*x+n*n*(1-L**4)+2*n*L**2*y)
    jets(r,'PT')
    force(r)
    rows = r.compute(top)
    rows['H'] = r.red(rows['Q3']+2*x*r.h*(r.D(rows['C32'])-2*p*rows['C32']))
    return r, rows


def group(r, f, wt):
    out = {}
    w = [wt.get(s,0) for s in r.names]
    for m,c in f.to_dict().items():
        b = sum(j*v for j,v in zip(m,w))
        out.setdefault(b,{})[m] = c
    return {i:r.R.from_dict(v) for i,v in out.items()}


def triangular(r, f, jet, rhs, top, cut, wt):
    solved = {1:rhs}
    for i in range(2,top+1):
        solved[i] = r.D(solved[i-1])
    for j in range(int(max(group(r,f,wt),default=-1)),cut-1,-2):
        for i in range(top,0,-1):
            var = jet+str(i)
            v = r.g[var]
            h = group(r,f,wt).get(j,r.z)
            f -= h
            while h.degrees()[r.idx[var]] > 0:
                deg = h.degrees()[r.idx[var]]
                mul, rem = divmod(h,v)
                parts = group(r,r.red(mul*solved[i]),wt)
                assert max(parts,default=j)<=j
                h = parts.pop(j,r.z)+rem
                assert h.degrees()[r.idx[var]]<deg
                f += sum(parts.values(),r.z)
            f += h
    return r.red(f)


def reduced(r,rows):
    # Follow X151/pole_edges.md exactly, including degree-lowering tails.
    x,p,y,n,k,z,h,I,B,pp,b02 = r.get('X P0 T0 n k L h I2 b11 pp b02')
    Q = rows['Q2']
    q1 = r.D(Q)
    q2 = r.D(q1)
    C = r.red(rows['C32']-k**2*h*(q2+x*q1-5*(x*x+n*n)*Q)/8)
    H = r.red(rows['H']-(z**2/4+3*h**2*k**2*x**2/4-7*h*y/2-3*h*I/2+k**2/2)*q2)
    rhs = r.red(r.g['P1']-3*z**2*Q/2)
    H = triangular(r,H,'P',rhs,3,4,dict(k=1,L=-1))
    U = 14*z**4*n-16*z**2*y-4*z**2*I-2*n
    V = z**2*(-10*x-16*p/3)+x*(4*b02+2*pp)*h**2+h*(80*x*y/3+8*x*I+16*p*y+8*p*I-16*r.g['T1']+2*B)
    J = r.red(H-3*V*q1/8-U*C)
    M = triangular(r,J,'P',rhs,3,2,dict(k=1,L=-1))
    return dict(Q=Q,C=C,M=M)


def lower(r,F,raw,tag='drop43'):
    # The exact multipliers used by X151, with names translated.
    path = Path(__file__).resolve().parent.parent/'X151'/(tag+'.txt')
    jets = dict(F)
    for line in path.read_text().splitlines():
        if line.startswith('jet '):
            _,s,q = line.split(' ',2)
            name = 'Q'+'1'*int(s)
        else:
            name,q = line.split(' ',1)
            if not re.fullmatch('[QCM]1*',name):
                continue
        assert '...' not in q
        for j in range(1,len(name)):
            tag = name[:j+1]
            if tag not in jets:
                jets[tag] = r.D(jets[tag[:-1]])
        q = re.sub(r'\b(x|ni|nu|ki)\b',lambda m:dict(x='X',ni='h',nu='n',ki='L')[m[0]],q)
        raw -= fmpq_mpoly(q,r.R)*jets[name]
    return r.red(raw)


def delta(r,f,omit=pairs):
    return f-r.sub(f,**{s:r.z for s in omit.split()})


def weights(a, c, power, x=None):
    v = dict(k=power,L=-power,X=a if x is None else x)
    for i in range(10):
        v['P'+str(i)] = (i+1)*a
        v['T'+str(i)] = c+i*a
    return v


def bound(r, F, wt, cap):
    out = {}
    for k,b in cap.items():
        d = max(group(r,F[k],wt),default=-100)
        out[k] = d
        assert d<=b,(k,d,b)
    print('bounds',out)


def no_first(r,rows):
    F = reduced(r,rows)
    F['N'] = lower(r,F,rows['C43'])
    f = {k:delta(r,r.sub(v,a=r.z,b=r.z)) for k,v in dict(**rows,**F).items()}
    a,b,c,d,p,n = r.get('a b c d P0 n')
    assert not f['Q2'] and f['C32']==-d/2 and f['Q3']==2*c*p+3*d*n
    for k in ('C32','Q3','M','N'):
        print(k,f[k])
    print('zero at finite clock')
    bound(r,f,weights(2,2,-1),dict(C42=4))
    print('nonzero finite k')
    bound(r,f,weights(1,0,0),dict(Q4=5))
    bound(r,f,weights(1,1,0),dict(M=2,N=3))
    print('large k, speed k^a with x at most k^a')
    for a,c in [(0,0),(0,1),(1,0),(1,1),(2,2)]:
        bound(r,f,weights(a,c,1),dict(M=2*a,N=2+3*a))
    print('large k, fast and bounded x')
    bound(r,f,weights(1,0,1,x=0),dict(M=1,N=4))
    print('third pair alone')
    f = {k:r.sub(p,c=r.z,d=r.z) for k,p in f.items()}
    for k in ('Q4','C42','C43'):
        print(k,f[k])
    assert f['N'] == f['C43'] == (3*r.g['c3']-r.g['a3'])/5
    assert f['C42'] == (r.g['b3']-9*r.g['d3'])/5


if __name__=='__main__':
    try:
        no_first(*raw())
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)

