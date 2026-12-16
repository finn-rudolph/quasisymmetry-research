"""Exact checks against the packed Q,C,M rows and the unrestricted X162 disk.

Run from root with swarm/sw run X224 swarm/X224/check.py.
"""
import re
import sys
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
from math import factorial

from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0, 'swarm/X162')
import cartesian as disk

def packed(name, key=None):
    source = Path(f'lean-pressure/QS/Data/RowLift{name}.lean').read_text()
    terms = {}
    for match in re.finditer(r'def '+key+r'(?:_c\d+)? : CPoly :=\s*\[(.*?)\]',source,re.S):
        for op,c,m in re.findall(r'Int\.(\w+) \(nat_lit (\d+)\), nat_lit (\d+)',match[1]):
            assert op in ('ofNat','negSucc')
            ex = int(m).to_bytes(39,'little')
            assert len(slots)==39
            factors = tuple(ex[slots.index(s)] if s in slots else 0 for s in disk.names)
            assert sum(ex)==sum(factors)
            assert factors not in terms
            terms[factors]=int(c) if op=='ofNat' else -int(c)-1
    assert terms, (name,key)
    return disk.ring.from_dict(terms)

slots = ['k','ki','nu','ni','x']+[f'{s}{i}' for s in 'PT' for i in range(7)] + \
    disk.osc[:4] + ["a3","c3"] + disk.profiles[:6] + ['e31','e22','e13','e04','I2','I4','pp','pp2']

def compare():
    raw = disk.raw(top=4,plateau=False)
    rows = disk.reduced(raw,width=4)
    pilot = {s:packed('Jet'+a,'jet_'+a+'_0') for s,a in zip('QCMN',('Q2','C','M','N'))}
    # Pilot slots 31..34 here have their original values.
    baseline = disk.reduced(disk.raw(top=4),width=4)
    for s,factor in zip('QCMN',(3,24,12,360)):
        assert pilot[s]==factor*baseline[s],s
        pilot[s]=pilot[s].subs(dict.fromkeys(disk.osc,0))
    print('packed pilot agrees at scales 3,24,12,360')
    # In the particular regime the shear and B03 corrections go in other slots.
    assert not any(pilot[s].derivative(j) for s in 'QCM' for j in slots[31:35])
    k,ki,n,ni,x,T,p,B,j = (disk.g[a] for a in 'k ki nu ni x T0 P0 c03 j2'.split())
    corr=-36*k*k*x*B+6*(k*k+3*ki*ki+3*k*k*x*x*ni*ni)*j
    qc=6*n*((12*ki*ki*p-6*k*k*x-12*ni*x*T)*B+(5*k*k-ki*ki+4*ni*T-k*k*x*x*ni*ni)*j)
    pilot['C']+=corr
    pilot['M']+=qc+packed('MultM','mult_M_1')*corr+packed('MultM','mult_M_2')*disk.D(corr)
    for s,factor in zip('QCM',(3,24,12)):
        assert not disk.red(pilot[s]-factor*rows[s]),s
    print('packed Rows.Mrow, angularRow and Q2 agree after corrections and guard reductions')
    return rows,pilot['N']/360

def parts(f,weight):
    groups=defaultdict(lambda: defaultdict(int))
    for mon,coef in f.to_dict().items():
        d=weight
        factors=[]
        ex=list(mon)
        for i,(s,e) in enumerate(zip(disk.names,mon)):
            if not e:
                continue
            if s in ('k','ki'):
                k=int(e) if s=='k' else -int(e)
                assert k%2==0
                coef*=fmpq(-4)**(k//2)
                d-=k
            elif s=='x' or s[0] in ('P','T'):
                d-=int(e)*(1 if s=='x' else 1+int(s[1:]))
                factors.extend([s]*int(e))
            else:
                continue
            ex[i]=0
        groups[d,tuple(factors)][tuple(ex)]+=coef
    return {key:f for key,val in groups.items() if (f:=disk.ring.from_dict(dict(val)))}

names = 'z w A B t Z R H S d nu ni'.split()+disk.profiles+['c03','j2','j4']
jets = 'x2 x3 x4 v3 v4 P Lx4 Lv3 Lv4 LLv4 LR LH LLH LLLH'.split()
jets += ['L'*j+'H' for j in range(4,8)]
names += jets
ctx=fmpq_mpoly_ctx.get(names)
v=dict(zip(names,ctx.gens()))
z,w,A,B,t,Z,R,H,S,d,n,ni=ctx.gens()[:12]
zero=ctx.constant(0)

def prepare(rows):
    images=[v.get(s,zero) for s in disk.names]
    images[disk.names.index('pp')]=2-4*v['b20']+2*v['b02']-d
    return {name:[(i,g,f.compose(*images)) for (i,g),f in parts(row,a).items()]
            for (name,row),a in zip(rows.items(),[4,5,5,7,7])}

def red(f):
    return (f%(n*ni-1))%(S**2+ctx.constant(1)/2)

def coef(f,k,name='z'):
    idx=names.index(name)
    return ctx.from_dict({m[:idx]+(0,)+m[idx+1:]:a for m,a in f.to_dict().items() if m[idx]==k})

def value(rows,X,V,U,m):
    def cut(f):
        return red(f%(z**(m+1)))
    def jet(f,j):
        return cut(V*(j*f-z*f.derivative('z')-f.derivative('w')))
    data={'x':X}
    for c,f in [('P',X+V),('T',U)]:
        for i in range(7):
            data[c+str(i)]=f
            f=jet(f,i+1)

    @lru_cache(None)
    def prod(g):
        return cut(data[g[-1]]*prod(g[:-1])) if g else ctx.constant(1)
    out={'Ric':cut(jet(X,1)-X*X-n*n*z*z*(1-z**4/16)+n*z**3*U/2)}
    for name,row in rows.items():
        assert min(i for i,g,f in row)>=0
        out[name]=cut(sum((a*z**i*prod(g) for i,g,a in row if i<=m),zero))
    return out

def inv(f,j):
    if not j:
        return f.integral('w')
    sol=zero
    while f:
        sol+=f/j
        f=-f.derivative('w')/j
    return red(sol)

def pivots(rows):
    # w is log z. Keep all jets remaining after Vanish s4 through
    # five arclength derivatives and two coefficient differentiations.
    x2,x3,x4,v3,v4,P,Lx4,Lv3,Lv4,LLv4,LR,LH,LLH,LLLH = (v[j] for j in jets[:14])
    X = z*A + z**2*x2 + z**3*x3 + z**4*(x4+w*Lx4)
    V = 1 + z**2*(Z+w*P) + z**3*(v3+w*Lv3) + z**4*(v4+w*Lv4+w*w*LLv4/2)
    h4 = sum((v['L'*j+'H']*w**j/factorial(j) for j in range(8)),zero)
    U = z*t + z**3*(R+w*LR) + z**4*h4
    f = value(rows,X,V,U,4)
    pp = 2-4*v['b20']+2*v['b02']-d
    g2 = -832*n*v['I2']-1344*v['b20']+960*v['b02']-192*pp-4
    g4 = 96-960*n*v['I2']-192*v['b02']-96*pp
    def energy(a):
        return red(a.compose(*[(-A*A-n*n if j=='x2' else v[j]) for j in names]))
    def s5(a):
        return a.subs(dict.fromkeys(['P','Lx4','Lv3','LLv4'],0))
    assert not energy(coef(360*f['N']-3*g2*f['Q'],2)-2304*(P-2*A*A-n*n))
    h = coef(360*f['N']-3*g4*f['Q'],4).derivative('w')
    assert h.derivative('w').subs({'w':0})==18432*P*P
    assert not red(s5(h.subs({'w':0}))-4608*(t+3*v['I2']-ni*pp)*LR)
    def supported(a, allowed):
        a = s5(a.subs({'w':0}))
        bad = [j for j in jets+['t','Z','R','H'] if j not in allowed and a.derivative(j)]
        assert not bad, bad
    Q2,Q3 = (3*coef(f['Q'],i) for i in [2,3])
    C3,C4 = (24*coef(f['C'],i) for i in [3,4])
    supported(energy(C3-18*t*Q2)+48*LR-t*(72*A*A+48*n*n),[])
    supported(coef(f['Ric'],3)+2*x3,['x2'])
    supported(24*coef(f['M'],4)-3*Q3-480*A*Z,['t','x2','x3'])
    supported(Q3-16*v3,['t','x2','x3','Z'])
    supported(C4-24*(3*LH+4*LLH+LLLH),['t','x2','x3','Z','v3','LR'])
    print('order-four residual pivots and all five scalar supports PASS')

def low(rows):
    X,V,U=z*A,1+z*B,z*t
    out=value(rows,X,V,U,1)
    assert out['N']==-32*B*z and not any(out[j] for j in ('Ric','Q','C'))
    assert not out['D']
    V=1+zero
    for i in range(2,5):
        f=value({j:rows[j] for j in 'QC'},X,V,U,i)
        dx=inv(coef(f['Ric'],i),i-1)
        q=coef(-3*f['Q']/8-(i-1)*f['Ric']-f['Ric'].derivative('w'),i)
        dv=inv(inv(q,i-1),i-2)
        du=inv(inv(inv(-coef(f['C'],i),i-1),i-3),i-4)
        X+=z**i*dx
        V+=z**i*(dv+(Z if i==2 else 0))
        U+=z**i*(du+{3:R,4:H}.get(i,zero))
    out=value(rows,X,V,U,4)
    assert not any(out[j] for j in ('Ric','Q','C'))
    P=coef(V,2).derivative('w')
    assert not P.derivative('w')
    assert coef(X,2)==-n*n-A*A and not coef(U,2)
    assert P==n*n+2*A*A+5*coef(out['N'],2)/32
    assert coef(coef(out['N'],4),2,'w')==128*P*P/5
    assert coef(out['D'],2)==0
    assert not any(coef(out["D"],i).derivative("w") for i in (3,4))
    assert not any(coef(out["D"],3).derivative(j) for j in "t Z R H".split())
    # The Lean route eliminates V3 from M4 with Q3. The projection of N
    # at order 3 and the unrestricted residual constant are both unused.
    assert coef(out['M'],4).derivative('Z') == 20*A
    assert not any(coef(out['M'],4).derivative(j) for j in ('R','H'))
    assert coef(U,3).derivative('w').derivative('t') == -2*P+3*A*A/2+n*n
    print("correction first affects N3, scalar after fixing A, L correction at 4 is zero")
    print('V1, P and log square PASS')
    def sub(f):
        args=list(ctx.gens())
        args[names.index('A')]=n*S
        args[names.index('b02')]=v['b20']+(d-7)/12+S*v['b11']
        return red(f.compose(*args))
    assert not sub(P)
    j3=sub(coef(out['N'],3))-32*n*S*Z/3
    j4=sub(coef(out['N'],4).derivative('w'))
    assert not sub(coef(out['M'],4)).derivative('w')
    assert not sub(coef(out['N'],4).derivative('w') -
                   fmpq(64,5)*(t+3*v['I2']-ni*(2-4*v['b20']+2*v['b02']-d))*coef(U,3).derivative('w'))
    assert j4.derivative('t').derivative('t')==32*n*n/5
    for f in [j3,j4,sub(coef(U,3)).derivative('w'),sub(coef(U,4)).derivative('w')]:
        assert not any(f.derivative(j) for j in 'A B Z R H w'.split())
    print('N3, L N4, LR, LH PASS')

def high(rows):
    # Compute actual series products first, extract top R,H degrees last.
    X=z*A
    V=1-z**4*t*R-z**6*R**2/2+z**7*(2*A*R**2/5-R*H)-z**10*t*R**3/2 - \
        z**12*R**4/8+z**13*(226*A*R**4/1155-11*R**3*H/21)
    U=z*t+z**3*R+z**4*H+z**10*(2*A*R**3/21+R**2*H/42)
    out=value({j:rows[j] for j in 'QCM'},X,V,U,14)
    for j,f in out.items():
        g=ctx.from_dict({m:c for m,c in f.to_dict().items() if
                        m[0]-3*(m[6]+m[7])<=(2 if j=='M' else 1)})
        print(j,'top',g)
        if j=='M':
            assert coef(g,8)==36*A*R**2-12*R*H and coef(g,14)==-34*A*R**4+14*R**3*H
        else:
            assert not g
    print('high parts PASS')

if __name__=='__main__':
    rows,packedN=compare()
    rows['D']=rows['N']-packedN
    rows=prepare(rows)
    pivots(rows)
    low(rows)
    high(rows)
