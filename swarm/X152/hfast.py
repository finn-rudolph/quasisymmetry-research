from matfast import *
from qslib import singular as sg
def go():
    a,eq,iv=rows()
    print('norm A',norm(a,a.A))
    eq,t=change(a,eq)
    rest,den=eliminate(a,eq,'M3','F')
    mm=multiple(a,rest)
    for label,p in mm.items():
        q=a.red(p*a.sub(den,g=-a.g0-a.coeff(a.poly,g=1)//a.coeff(a.poly,g=2)))
        f,r=divmod(q,norm(a,den))
        if not r:
            assert a.red(f*den)==p
            mm[label]=f
    print('den',norm(a,den))
    N=10
    mat=sum((columns(a,p,N) for p in mm.values()),[])
    h=None
    for idx in range(3):
        p=calc(mat,N,idx)
        assert p
        h=p if h is None else h.gcd(p)
        print('gcd',h.degree(),flush=True)
    print('projection',h.factor())
    assert h==fmpz_poly([-18323,-6320,1560])**2*fmpz_poly([6428719931,3801289070,63844605])**7
    q,r=divmod(norm(a,den),63844605*a.g['D']**2+3801289070*a.g['D']+6428719931)
    assert q and q.is_constant() and not r
    names=['F','W','T','D','g']
    for v in eq.values():
        assert all(not d or k in names for k,d in zip(a.names,v.degrees()))
    for b in ['1560*D^2-6320*D-18323','63844605*D^2+3801289070*D+6428719931']:
        cmd=sg.ring(0,names)+'option(redSB);\n'
        cmd+='ideal I='+str(a.poly)+','+b+','+','.join(str(u) for u in eq.values())+';\n'
        cmd+='ideal R=std(I);\n'+sg.emit('basis','R')
        res=sg.run(cmd,timeout=120,max_rss_gb=1.5)
        if not res.ok:
            print(res.summary(),res.output[-300:])
            raise SystemExit(3)
        print('Singular',res.version,'sha256',res.script_sha256)
        print('basis',res.value('basis')[:200],flush=True)
        assert res.value('basis')=='1'
if __name__=='__main__':
    try:go()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)


