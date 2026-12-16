"""X245 internal diagnostic, with the X257 arithmetic and the X152 recurrence.
Run with swarm/sw run X245 swarm/X245/recheck.py from the repository root.
This is outside the proof. Only Lean checks the guards and the frozen input.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'lean-pressure/gen'))
from clock_harmonic import OUT, Filter, axis


def postsolve():
    import pressure_input_tables as m
    import pressure_quartic_tables as q
    from clock_disk_five import inputs5
    def terminal(X):
        w = q.WO(5, I, X)
        return m.termOf(5, q.PuOf(5,I,w,X,m.mulR), q.PvOf(5,I,w,X,m.mulR), 5)
    I,X = inputs5()
    w = q.WO(5, I, X)
    pu = q.PuOf(5, I, w, X, m.mulR)
    pv = q.PvOf(5, I, w, X, m.mulR)
    t = m.mulO(m.B, m.cstO(5, m.const(1)), m.hcO(5, m.addO(m.shiftUO(pu), m.shiftVO(pv))))
    Y = X[0], X[1], m.subO(X[2], t)
    a = m.mulR(m.B, I.k2i, m.hcO(5, q.longO(5, I, Y, m.mulR)))
    Z = m.addO(Y[0], a), Y[1], Y[2]
    b = m.mulR(m.B, I.k, m.intVO(120, m.hcO(4, q.jacO(5, I, Z, m.mulR))))
    F = Z[0], m.subO(Z[1], b), Z[2]
    T = m.advTOf(I,5,F,terminal(F))
    allowed = set(I.cs) | {j for j,_ in I.rs} | set(range(61,65))
    for _,table in T:
        assert all(code < 256**64 for p in table.values() for code in p)
        used = set().union(*(q.variables(p) for p in table.values()))
        print('Missing rates',used-allowed,flush=True)
    I.rs += [(52,m.var(66)),(53,m.var(67))]
    for i,r in [(61,2),(63,4)]:
        I.rs += [(i,m.pscale(m.pmul(m.var(2),m.var(i+1)),-r)),
                 (i+1,m.pscale(m.pmul(m.var(2),m.var(i)),r))]
    den,tab = terminal(T)
    p = m.pscale(m.pmul(m.var(2),tab[4,0]),4)
    print('Q5 scale',den,'terms',len(p),flush=True)
    return den, p


def entries(key):
    fs = list(OUT.glob('ClockDiskInputRow'+(key if key=='Q4' else key[1:])+'*.lean'))
    if key=='C43':
        fs = [OUT/'RowLiftJetC43.lean',OUT/'PlaceProjection.lean']
    for path in fs:
        source = path.read_text()
        if path.name=='PlaceProjection.lean':
            source = source.split('def row :')[1].split('def ')[0]
        for tag,coef,code in re.findall(r'Int\.(negSucc|ofNat) \(nat_lit (\d+)\), nat_lit (\d+)',source):
            yield (-1-int(coef) if tag=='negSucc' else int(coef)),int(code)

def compare(matched):
    f = Filter(matched)
    r = f.r
    k,L,S,n,h,A = r.get('k L S n h A')
    t = r.z if matched else n/2
    P,Y = -t*S, t*(L**2-A)
    x = [r.z]*68
    x[:5] = [k,L,n,h,-n*S]
    for j in range(11):
        i = j+5 if j<7 else (42 if j==7 else 48+2*(j-8))
        x[i],x[i+7 if j<7 else i+1] = P,Y
        P,Y = r.D(P),r.D(Y)
    x[66],x[67] = P,Y
    for i,name in ((25,'b20 b11 b02 c30 c21 c12'),(35,'I2 I4 pp pp2 e40'),
                   (44,'e31 e22 e13 e04'),(54,'g50 g41 g32 g23 g14 g05 I6'),(65,'pp4')):
        for j,s in enumerate(name.split()):
            x[i+j]=r.g[s]
    for i,j,pair in ([(21,22,'U V'),(61,62,'U2 V2')] if matched else [(23,40,'Ua Va')]):
        a,b = r.get(pair)
        x[i],x[j] = a*(k*k-A)+b*k*k*S, b*(k*k-A)-a*k*k*S
    for key,scale in [('C42',120),('C43',360),('Q4',60),('C52',4320),('C54',8640),('Q5',0)]:
        if key in ('C54','Q5') and not matched:
            continue
        p = r.z
        if key=='Q5':
            scale,raw=postsolve()
            terms=((c,k) for k,c in raw.items())
        else:
            terms=entries(key)
        for count,(a,m) in enumerate(terms,1):
            q = r.R.constant(a)
            for i,j in enumerate(m.to_bytes(68,'little')):
                if j:
                    q *= x[i]**j
                    if not q: break
            p += q
        p = r.red(p)
        d = axis.coefficients(r,{key:p})
        for i,k0 in enumerate(f.keys):
            if k0[0]==key:
                assert d[k0]*f.mult[i] == scale*f.rows[i], (k0, d[k0]*f.mult[i]-scale*f.rows[i])
        print(f.name,key,'raw',count,'reduced',len(p),'selected coefficients match',flush=True)
compare(False)
compare(True)
