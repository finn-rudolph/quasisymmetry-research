"""Referee derivation. Fixed Cartesian Q5 disk, shifted arbitrary jets.
Construct the changes of basis without using X152's derivative or elimination."""
from pathlib import Path
import sys
sys.path.insert(0, "swarm/X152")
import re
from flint import fmpq_mpoly
from rounds.R22.strategy.review.rows import Disk

def derive():
    jets = [f'{v}{i}' for v in 'PT' for i in range(10)]
    r = Disk('a b c d a3 b3 c3 d3 X J ' + ' '.join(jets))
    x,y,n,k,l = r.x,r.y,r.n,r.k,r.L
    a,b,c,d,e,f,g,h,X,P,T,I = r.get('a b c d a3 b3 c3 d3 X P0 T0 I2')
    r.sigma = -r.h*X
    r.tau = I+T-l*l*n
    r.p.update(c03=0,j2=0,j4=0)
    r.d.update(k=(P-X)*k, L=(X-P)*l, X=X**2+n*n+2*l*l*n*(r.tau-I)+n**2*l**4)
    for v in 'PT':
        for i in range(9):
            r.d[v+str(i)] = r.g[v+str(i+1)]
        r.block.append(v+'9')
    r.osc = {1:a*x+b*y, 2:c*(x*x-y*y)+2*d*x*y,
             3:e*x*r.q+f*y*r.q+g*(x**3-3*x*y*y)+h*(3*x*x*y-y**3)}
    r.d.update(a=-n*b,b=n*a,c=-2*n*d,d=2*n*c,a3=-n*f,b3=n*e,c3=-3*n*h,d3=3*n*g)
    rows = r.compute(4)
    # Independently reduce the free-jet rows. Use only the multipliers from X151.
    D,red=r.D,r.red
    Q=rows['Q2']
    m=r.h
    dQ,d2Q=D(Q),D(D(Q))
    C=red(rows['C32']+k*k*m*(5*(X*X+n*n)*Q-X*dQ-d2Q)/8)
    M=red(rows['Q3']+2*m*X*(D(rows['C32'])-2*P*rows['C32'])
          -d2Q*(l*l+3*(k*m*X)**2-14*m*T-6*m*I+2*k*k)/4)
    correction=[red(-3*l*l*Q/2)]
    for _ in range(2):
        correction.append(D(correction[-1]))
    def clear(F,bound):
        for power in range(int(F.degrees()[r.idx['k']]),bound-1,-1):
            for i in (3,2,1):
                name='P'+str(i)
                for repeat in range(20):
                    selected={u:c for u,c in F.to_dict().items() if
                              u[r.idx['k']]==power and u[r.idx[name]]}
                    if not selected: break
                    product=r.R.from_dict(selected)
                    factor,rem=divmod(product,r.g[name])
                    assert not rem
                    F=red(F+factor*correction[i-1])
                else: raise ArithmeticError
        return F
    M=clear(M,4)
    v=-l*l*(10*X+16*P/3)+m*m*X*(4*r.g['b02']+2*r.g['pp'])
    v+=m*(80*X*T/3+8*I*(P+X)+16*(P*T-r.g['T1'])+2*r.g['b11'])
    M=clear(red(M-3*v*dQ/8-(14*l**4*n-16*l*l*T-4*l*l*I-2*n)*C),2)
    basis=dict(Q=Q,C=C,M=M)
    rules=[('N','C43','drop43'), ('A','C42','drop42'), ('B','Q4','dropQ4')]
    derivatives={key:[val] for key,val in basis.items()}
    for out_name,raw_name,tag in rules:
        N=rows[raw_name]
        for line in Path('swarm/X151/'+tag+'.txt').read_text().splitlines():
            if line.startswith('jet '):
                _,count,coef=line.split(' ',2)
                name='Q'
            elif re.match('^[QCM]1* ',line):
                word,coef=line.split(' ',1)
                name,count=word[0],len(word)-1
            else: continue
            mult=re.sub(r'\b(ni|x|nu|ki)\b',lambda z:dict(ni='h',x='X',nu='n',ki='L')[z[0]],coef)
            series=derivatives[name]
            while len(series)<=int(count):
                series.append(D(series[-1]))
            val=series[int(count)]
            N-=val*fmpq_mpoly(mult,r.R)
        basis[out_name]=red(N)
    # Check all columns, including coefficients nonlinear in forcing.
    from transfer import raw,reduced,lower
    rr,ff=raw()
    assert r.names == rr.names
    target=reduced(rr,ff)
    for out_name,raw_name,tag in rules:
        target[out_name]=lower(rr,target,ff[raw_name],tag)
    for table,ref in ((rows,ff),(basis,target)):
        for name,val in table.items():
            assert val==ref[name],name
            print(name,len(val),'terms match')
    def delta(F):
        return F-r.sub(F,**dict.fromkeys('a b c d a3 b3 c3 d3'.split(),r.z))
    assert delta(Q)==2*(P*a+n*b)/3
    def last(F):
        return delta(r.sub(F,a=r.z,b=r.z,c=r.z,d=r.z))
    assert 5*last(basis['N'])==3*g-e
    assert 5*last(rows['C42'])==f-9*h
    assert 5*last(rows['Q4'])==2*P*(e+9*g)+4*n*(f+9*h)
    print('cubic and first changes verified')
    return r,rows

def polar(r,rows):
    import rates
    u,q=rates.build()
    y,gi,G,p,x,A,W,n,k,L,I=u.get('Y Gi G p X A W n k L I2')
    # Only the target field uses rates.build. Use an independent chain rule.
    T=dict(k=k*(p-x),L=L*(x-p),G=2*A*G,Gi=-2*A*gi,
           X=x*x+n*n*(1-L**4)+2*n*L*L*y,p=A*p-W*y,Y=W*p+A*y,
           a=-n*u.g['b'],b=n*u.g['a'],c=-2*n*u.g['d'],d=2*n*u.g['c'])
    for v in 'AW':
        for i in range(5):
            T[v+(str(i) if i else '')]=u.g[v+str(i+1)]
    def pull(row):
        F=rows[row]
        mp=dict(u.g)
        for label,t in [('P',p),('T',y)]:
            for i in range(10):
                mp[label+str(i)]=t
                if not any(F.derivative(label+str(j)) for j in range(i+1,10)):break
                t=u.red(sum((t.derivative(s)*v for s,v in T.items()),u.z))
        assert all(s in mp or not F.derivative(s) for s in r.names)
        return u.red(F.compose(*(mp.get(s,u.z) for s in r.names)))
    Q=pull('Q2')
    assert Q.derivative('A1')==8*G/3
    T['A']=u.red(-3*gi*Q.subs({'A1':0})/8)
    C=pull('C32')
    assert C.derivative('W2')==-G
    T['W1']=u.red(gi*C.subs({'W2':0}))
    assert not pull('Q2') and not pull('C32')
    assert (T['A'],T['W1'],pull('Q3'))==(u.d['A'],u.d['W1'],q)
    print('forced DA, D^2W and Q3 match after free-jet substitution')
if __name__=='__main__':
    polar(*derive())
