"""Scalar level-six first derivative from the frozen H23 residual, on the guarded quotient."""
from collections import defaultdict
from math import comb

NS=('nFFFF','nFFFG','nFFGG','nFGGG','nGGGG')


def quartic_coefficients(R,t,a,b,values):
    """Input is N(A^(4-j),B^j), scaled by a common denominator."""
    inv=R.inv(t)
    quartic={}
    for k,name in enumerate(NS):
        value=R.constant(0)
        for j,vj in values.items():
            factor=R.constant(0)
            for l in range(max(0,j-k),min(4-k,j)+1):
                v=j-l
                factor+=comb(4-k,l)*comb(k,v)*(-1)**(k-v+l)*a**l*b**(4-k-l)
            value+=factor*vj
        quartic[name]=(value*inv**4).reduced()
    return quartic


def hrow(R,ts,i,raw,xi,upper,det,mixed_power,quartic,j,extra,log_derivative=None):
    """Numerator after clearing det^power*extra. Quartic denominator is det^mixed_power*extra."""
    buckets=defaultdict(list)
    for n,d,mon in raw['L6_H'+str(j)+str(5-j)]:
        if any(v=='hFFFFF' for v,e in mon):continue
        key=tuple((v,e) for v,e in mon if v in upper or v=='hFFF' or v in NS)
        buckets[key].append((n,d,[(v,e) for v,e in mon if v not in upper and v!='hFFF' and v not in NS]))
    def power(key):return sum(e if v in upper else mixed_power*e if v in NS else 0 for v,e in key)
    count=max(power(k) for k in buckets)
    total=R.constant(0)
    for key,terms in buckets.items():
        factor=det**(count-power(key))
        assert sum(e for v,e in key if v in NS)<=1
        for v,e in key:factor*=((xi if v=='hFFF' else upper[v] if v in upper else quartic[v])**e)
        if not any(v in NS for v,e in key):factor*=extra
        prepared=ts.prepare(terms,i);h=ts.evaluate(prepared,0)
        if log_derivative is not None:h=ts.evaluate(prepared,1)-log_derivative*h
        total+=factor*h
    return total.reduced(),count


def scalar(R,ts,i,t,a,b,raw,xi,upper,det,mixed_power,mixed,collect,alpha,eta,Ka,Kb):
    """Return raw H23[1] as numerator/denominator after inferring N and h_FFFFF."""
    extra=alpha*eta
    values={j:v*extra for j,v in mixed.items()}
    d1=collect(1,1)-(3*Ka+Kb)*mixed[1]
    d3=collect(3,1)-(Ka+3*Kb)*mixed[3]
    values[0]=values[1]-alpha*(d1-3*alpha*(mixed[2]-mixed[1]))
    values[4]=values[3]+eta*(d3-3*eta*(mixed[3]-mixed[2]))
    quartic=quartic_coefficients(R,t,a,b,values)
    numerator,power=hrow(R,ts,i,raw,xi,upper,det,mixed_power,quartic,2,extra,3*Ka+2*Kb)
    return numerator,(det**power*extra).reduced(),quartic,(det**mixed_power*extra).reduced()


def audit(R,ts,i,t,c,d,lower,coords,data):
    from proj6_point import evaluate
    p=R.p;num,den,quartic,n_den=data
    def at(f):
        value=int(f.n(*coords))
        for base,e in zip(R.bases,f.ex):value=value*pow(int(base(*coords)),e,p)%p
        return value
    aa,u,v,e,y=coords;tt,cc,dd=map(at,(t,c,d))
    J=e*cc*dd*pow(i,-1,p)%p
    res=evaluate([tt,cc,dd,aa,u,v,J],lower,p)
    tensor=[at(quartic[k])*pow(at(n_den),-1,p)%p for k in NS]
    assert tensor==[int(z[0]) for z in res[3]]
    raw=at(num)*pow(at(den),-1,p)%p
    assert raw==int(res[5][3][0]),(raw,int(res[5][3][0]))
    g=[int(z[0]) for z in res[2]]
    print('H23 raw scalar audit',p,coords,'frozen G',g,'Psi',int(res[5][0][0]),'all N',tensor,'raw H23[1]',raw,flush=True)
