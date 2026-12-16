"""Reproduce the 33272082 failure and test the corrected signed C42 face.

Run from repository root with swarm/sw run X219 swarm/X219/diagnose.py.
Use the original terminal construction (indexed as in 7013569) and the
shared input from X257. This is diagnostic integer arithmetic only.
The kernel checks the corrected face in PlaceZeroSignedQuarticCheck.
"""
import sys
sys.path.insert(0,"lean-pressure/gen")
from pressure_input_tables import *
import pressure_input_tables as m
import pressure_quartic_tables as q
def tables():
    Q=q.quarticQ()
    P=Q.P
    b=P.b
    P.b=lambda i,j:var(31) if (i,j)==(0,3) else var(44+j) if i+j==4 else b(i,j)
    P.j2,P.j4,P.jn=var(32),var(33),var(34)
    I=q.Ins4(4,Q,q.RS4)
    I.cs=q.CS4+list(range(44,49))
    m.ALLOWED.update([31,32,33,34])
    X=shapeO(3,Ins(3,P),3)
    print("shape3",[(s,len(t),sum(map(len,t.values()))) for s,t in X])
    w=q.WO(4,I,X)
    pu=q.PuOf(4,I,w,X,mulR)
    pv=q.PvOf(4,I,w,X,mulR)
    t=mulO(B,cstO(4,const(1)),hcO(4,addO(shiftUO(pu),shiftVO(pv))))
    Y=X[0],X[1],subO(X[2],t)
    a=mulR(B,I.k2i,hcO(4,q.longO(4,I,Y,mulR)))
    Z=addO(Y[0],a),Y[1],Y[2]
    b=mulR(B,I.k,intVO(24,hcO(3,q.jacO(4,I,Z,mulR))))
    F=Z[0],subO(Z[1],b),Z[2]
    print("beforeE",[(s,len(t),sum(map(len,t.values()))) for s,t in F])
    w=q.WO(4,I,F)
    pu=q.PuOf(4,I,w,F,mulO)
    pv=q.PvOf(4,I,w,F,mulO)
    d,p=divO(redO(coeffO(1,3,pu)))
    e,h=divO(redO(coeffO(2,2,pv)))
    return 5*d*e,padd(pscale(h[0,0],2*d),pscale(p[0,0],-3*e))
def pretty(p):
    def mono(k):return '*'.join(str(i)+'^'+str(digit(k,i)) for i in sorted(variables({k:1})))
    return [(v,mono(k)) for k,v in sorted(p.items())[:10]]
def sub(p,tab):
    out={}
    for m,c in p.items():
        term=const(c)
        while m:
            i=((m&(-m)).bit_length()-1)//8
            f=tab.get(i,var(i))
            assert q.noCarry(q.orAll(term),q.orAll(f))
            term=pmul(term,f)
            m-=256**i
        for k,b in term.items():
            r=min(digit(k,19)//2,8)
            j=red_code(k)-r*2*256**19
            out[j]=out.get(j,0)+b*(-1)**r
    return {i:c for i,c in out.items() if c}
def run(N,p,corrected):
    print('corrected substitution' if corrected else 'original substitution')
    print("row",N,len(p),"support",sorted(variables(p)))
    assert len(p)==7811 and max(p)<256**(48 if N==120 else 49)
    print("valid range", True, "old noSeven", not (variables(p)&{42,43}))
    seventh={k:v for k,v in p.items() if digit(k,42) or digit(k,43)}
    assert seventh=={4+3*256**3+256**4+256**i+256**j:-8*(N//120)
                     for i,j in [(5,42),(12,43)]}
    j=var(19)
    jn=pmul(j,var(2))
    changes={k:{} for k in [19,20,21,22,23,24,26,35,40,41]}
    changes[37]=padd(pscale(var(27),2),var(25),-4)
    changes[4]=padd(var(4),pmul(jn,{512:1}),-1)
    for i in range(5,12):
        changes[i]=padd(var(i),var(i+7))
        changes[i+7]=pmul(j,padd(var(i+7),var(i),-1))
    print("seventh",pretty(seventh))
    if corrected:
        changes[42]={256**20+15*256:1,256**21+10*256:1}
        changes[43]=pmul(j,{256**20+15*256:-1,256**21+10*256:1})
    u=sub(p,changes)
    w=[-1,1,0,0,1]+[1+2*i for i in range(7)]+[-4+2*i for i in range(7)]
    wt=lambda k:sum(digit(k,i)*j for i,j in enumerate(w))
    top={k:v for k,v in u.items() if wt(k)==9}
    over={k:v for k,v in u.items() if wt(k)>9}
    print('moved',len(u),'max weight',max(map(wt,u)),'over',len(over),pretty(over))
    print('top',len(top),'support',sorted(variables(top)))
    assert not over and max(top)<256**39
    assert len(top)==(43 if corrected else 41)
    model={0:const(1),1:const(1),4:pscale(var(4),4)}
    T,U=var(4),var(12)
    for i in range(7):
        model[i+5]=T; model[i+12]=U
        T=pscale(pmul(T,jn),-1-2*i)
        U=pscale(pmul(U,jn),4-2*i)
    if corrected:
        model[20]=T; model[21]=U
    value=sub(pscale(top,5),model)
    ans=pscale(pmul({256**4+4*256**2:1},padd(pscale(pmul(var(12),var(2)),12984),j,43)),-21*N)
    delta=padd(value,ans,-1)
    print('value',len(value),pretty(value),'diff',len(delta),pretty(delta))

    if corrected:
        assert not delta
    else:
        assert delta=={5*256**2+256**4+256**12:10810800*(N//120)}


if __name__=="__main__":
    N,p=tables()
    assert N==17280
    run(N,p,False)
    run(N,p,True)
    with open('lean-pressure/QS/Data/ClockDiskInputRow42.lean') as f:
        g=parse_terms(f.read())
    # Old b40,...,b04 occupy 44..48. New b40 is 39 and b31,...,b04 are 44..47.
    def reindex(code):
        return code + sum((256**dst-256**src)*digit(code,src)
                          for src,dst in zip(range(44,49),[39,44,45,46,47]))
    diff=padd({reindex(k):c for k,c in p.items()},pscale(g,N//120),-1)
    # Old qE.c4 = -pp2 assumes I2 = 0. X257 keeps the term 2*j2*I2.
    print("differences before imposing I2 = 0",len(diff),pretty(diff))
    assert len(diff)==3 and all(digit(k,35)==1 and digit(k,32)==1 for k in diff)
    print("All coefficients agree under the original I2 = 0 hypothesis.")
    run(120,g,False)
    run(120,g,True)
    print('All diagnostics passed.')
