"""Cross-check full rows in jet.py against the M23 recurrence, internally."""
from m23_local import HomogeneousEngine
from jet import export

def main():
    r,fs=export(free=True,mmax=4)
    eng=HomogeneousEngine({},pmax=10)
    eng.setB()
    eng.first_order()
    g=r.g
    env=dict(g)
    env.update(L=g["ki"],nui=g["ni"],k0=g["k"],k1=r.D(g["k"]),P0=g["p"])
    for i in range(1,10):
        for s in ('T','P'):
            env[f"{s}{i}"]=r.D(env[f"{s}{i-1}"])
    def check(name,f):
        assert all(d<=0 or s in env for d,s in zip(f.degrees(),eng.names))
        a=r.red(f.compose(*[env.get(s,r.zero) for s in eng.names],ctx=r.ctx))
        print(name,len(f),"M23 terms,",len(a),"after change of jets, difference",len(a-fs[name]),flush=True)
        assert a==fs[name]
    for m in (2,3,4):
        cs,q=eng.level(m)
        check(f"Q{m}",q)
        for j in range(2,m):check(f"C{m}{j}",cs[j])
    print("M23_M141_X87_FULL_ROWS_PASS")
if __name__=="__main__":main()
