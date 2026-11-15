"""Exact specialization and Fourier/parity checks of the eta generator.

All reads are local; outputs only stdout. Run via swarm/sw run X30.
"""
import gzip,json,pickle,sys,time
import sympy as s
e=int(sys.argv[1]) if len(sys.argv)>1 else 1
n=int(sys.argv[2]) if len(sys.argv)>2 else 4
mode=int(sys.argv[3]) if len(sys.argv)>3 else 2
p='swarm/X30/runs/eta_mode%d_etaNuP_e%d_n%d'%(mode,e,n)
d=pickle.load(gzip.open(p+'.pkl.gz','rb'))
j=json.load(gzip.open(p+'.json.gz','rt'))
eta=s.Symbol('eta'); start=time.time(); count=0
assert len(d['constraints'])==len(j['constraints'])
for (order,rs),jj in zip(d['constraints'],j['constraints']):
    assert order==jj['order']
    assert {tuple(r['key']):r['coefficient'] for r in jj['rows']}=={k:str(c) for k,c in sorted(rs.items())}
    for (i,l,m,ep),c in rs.items():
        assert i+l==order-1
        assert abs(m)<=ep and (ep-m)%2==0
        assert s.conjugate(c).subs({s.conjugate(x):x for x in c.free_symbols}) == rs.get((i,l,-m,ep),0)
        # Stellarator parity: real cosine if v-degree even, imaginary sine if odd.
        assert (c.has(s.I))==(l%2==1)
        count+=1
print('JSON matches expression cache; degree, Fourier, reality, stellarator parity PASS',count,flush=True)
if mode==2:
    old=json.load(open('swarm/X28/runs/circular_parametric_nuP_e%d_n%d.json'%(e,n)))
    expected={r['order']:{tuple(c['key']):s.sympify(c['coefficient']) for c in r['rows']} for r in old['constraints']}
    for order,rs in d['constraints']:
        got={k:s.cancel(c.subs(eta,-1)) for k,c in rs.items()}
        got={k:c for k,c in got.items() if c!=0}
        assert got.keys()==expected[order].keys(),(order,set(got)^set(expected[order]))
        for k,c in got.items():assert s.cancel(c-expected[order][k])==0,(order,k)
    print('eta=-1 specialization exactly matches every X28 raw coefficient PASS',flush=True)
print('COMPLETE seconds',time.time()-start,flush=True)
