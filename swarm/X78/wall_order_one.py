"""Exact triangular elimination of first transverse wall equations at free amplitude."""
import argparse
from collections import defaultdict, OrderedDict
import sympy as s
from wall_exceptional_jets import Jets
from wall_exceptional import ROWS


def initial():
    m=Jets(None,2,1,{})
    names=m.ring.names();g=list(m.ring.gens()); amp=m.g['amp']
    indices=[names.index(k) for k in ('b','l1_0','z1_0','x1_0')]
    # Every first monomial has degree one in beta and the three first jets,
    # so setting beta to one represents the jets divided by nonzero beta.
    env=list(g);env[names.index('b')]=m.one
    # Parity reparametrization l1, x1 by amp; amp is a unit.
    for k in ('l1_0','x1_0'):
        env[names.index(k)]*=amp
    eq={}
    for n in ('slope',*ROWS):
        arr=m.slope() if n=='slope' else m.evalrow(n)
        for j,f in enumerate(arr):
            for e,cf in f.terms():assert sum(e[i] for i in indices)==j
            if f:eq[n,j]=f.compose(*env)
    return m,eq


def logarithmic_variation(m):
    # Normalize the resonant x coefficient to one. Evaluate the leading
    # Fréchet derivative at rate two in the actual three wall coordinates.
    raw=m.harm
    rr=raw.ring.names();lvar=m.g["v"];zvar=m.g["invb"]
    eq={}
    env=[m.g[k] if k in m.g else m.zero for k in rr]
    env[rr.index("hF")]=m.one;env[rr.index("x")]=m.one
    for j in range(7):
        env[rr.index("l"+str(j))]=2*m.one if j==0 else m.zero
        env[rr.index("z"+str(j))]=m.g["amp"] if j==0 else m.zero
    def value(f):return f.compose(*env,ctx=m.ring)
    for n in ROWS:
        _,layers=raw.row(n);f=next(y for y in layers if y)
        sol=value(f.derivative(rr.index("x")))
        for i in range(7):
            sol+=2**i*(lvar*value(f.derivative(rr.index("l"+str(i))))+zvar*value(f.derivative(rr.index("z"+str(i)))))
        assert sol.degrees()[m.ring.names().index("b")]<=0
        if sol:eq[n,2]=sol
    return eq

def run(case=0,logrank=False):
    m,eq=initial();names=m.ring.names();g=list(m.ring.gens())
    if logrank:eq.update(logarithmic_variation(m))
    a=names.index('amp');amp=g[a];known=[amp];guards=[]
    primepoly=[None,amp**2-2,9*amp**4-40*amp**2-32,80*amp**10+217*amp**8-3096*amp**6-16976*amp**4+66560*amp**2+1536][case]
    if primepoly is not None:
        print('amplitude factor',primepoly.factor(),flush=True)
        assert len(primepoly.factor()[1])==1
    allowed={('slope',1):'x1_0',('C3',0):'omG',('H30',0):'lGG',('H40',0):'mGGG',('C3',1):'z1_0',
             ('L4_W11',1):'hFFF',('W30',1):'hFFFF'}
    def reduce(f):
        if primepoly is not None:f=f%primepoly
        for unit in known:
            while f and not f%unit:f=f//unit
        if f:f=f/f.leading_coefficient()
        return f
    eq={k:h for k,f in eq.items() if (h:=reduce(f))}
    while eq:
        uni=[f for f in eq.values() if all(i==a or d<=0 for i,d in enumerate(f.degrees()))]
        if uni:
            gcd=uni[0]
            for f in uni[1:]:gcd=gcd.gcd(f)
            if primepoly is not None:gcd=gcd.gcd(primepoly)
            print('necessary amplitude polynomial',gcd.factor(),flush=True)
            if gcd.is_constant():break
        opts=[]
        for n,f in eq.items():
            for i,d in enumerate(f.degrees()):
                if d!=1 or i==a:continue
                dv=f.derivative(i)
                if any(j!=a and q>0 for j,q in enumerate(dv.degrees())):continue
                priority=0 if len(dv)==1 else 1
                if n in allowed and allowed[n]==names[i]:priority=-10+list(allowed).index(n)
                opts.append((priority,len(f),len(dv),i,n,dv))
        if not opts:break
        _,_,_,i,k,v=min(opts,key=lambda z:z[:5]);original=eq.pop(k)
        numerator=v*g[i]-original
        assert original==g[i]*v-numerator
        for fac,e in v.factor()[1]:
            fac=fac/fac.leading_coefficient()
            if primepoly is not None:
                assert fac.gcd(primepoly).is_constant(),(fac,primepoly)
            if fac not in known:
                guards.append(fac);known.append(fac)
        print('solve',k,'for',names[i],'pivot',v,'numerator monomials',len(numerator),flush=True)
        new={}
        for key,f in eq.items():
            deg=f.degrees()[i]
            if deg<1:h=f
            else:
                groups=defaultdict(dict)
                for e,q in f.terms():
                    ex=list(e);pw=ex[i];ex[i]=0;groups[pw][tuple(ex)]=q
                h=sum((m.ring.from_dict(dct)*numerator**power*v**(deg-power) for power,dct in groups.items()),m.zero)
            h=reduce(h)
            if h:new[key]=h
        eq=new
    print('other excluded pivot factors',list(map(str,guards)),flush=True)
    for k,f in eq.items():
        single=all(i==a or d<=0 for i,d in enumerate(f.degrees()))
        print('remaining',k,len(f),'univariate',f.factor() if single else False,flush=True)
    return eq,guards

def rows():
    m=Jets(None,2,1,{})
    gens=m.ring.gens();b=m.g['b'];amp=m.g['amp'];names=m.ring.names()
    # At order zero b does not occur. At order one every monomial has
    # degree one in b and the three first jets. Since b is a unit, use
    # the first jets divided by b as the three new variables.
    indices=[names.index(k) for k in ('b','l1_0','z1_0','x1_0')]
    syms=list(s.symbols(names))
    data=OrderedDict()
    for n in ('slope',*ROWS):
        arr=m.slope() if n=='slope' else m.evalrow(n)
        for j,f in enumerate(arr):
            for e,c in f.terms():
                assert sum(e[i] for i in indices)==j,(n,j,e)
            if not f:continue
            env=[s.Integer(1) if k=='b' else v for k,v in zip(names,syms)]
            data[n,j]=sum(s.Rational(int(q.numerator),int(q.denominator))*s.prod(v**power for power,v in zip(e,env) if power) for e,q in f.terms())
    return data,s.Symbol('amp')



if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--case',type=int,choices=(0,1,2,3),default=0);parser.add_argument("--log-rank",action="store_true")
    args=parser.parse_args();run(args.case,args.log_rank)
