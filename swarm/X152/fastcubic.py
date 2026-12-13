"""Two extra coefficient comparisons extending X153/verify_fast.py."""
from clockP import unused
from fast_space import PolyLog,build

def run():
    r=PolyLog(3,2,build()).basic()
    S,n,t,R,H,W=[r.g[k] for k in 'S nu t R H W'.split()]
    top={}
    for i in range(4,10):
        chosen=['Ric','Q','C']+list({7:'N',8:'NM',9:'M'}.get(i,''))
        if i==4:f=r.next(i,chosen,False)
        else:f=r.higher(i,chosen,False)
        replay=r.evaluate(i,chosen)
        assert all(not r.red(replay[k]-v) for k,v in f.items())
        assert all(not f[k] for k in ['Ric','Q','C'])
        print('degree',i,'replay PASS',flush=True)
        for k in chosen[3:]:
            v=f[k].subs(dict(W=0))
            assert all(not v.derivative(r.idx[a]) for a in 'X V U A P Z W Y J'.split())
            u=v.subs(dict(R=0,H=0))
            quad=r.red(v-u-sum(v.derivative(r.idx[a]).subs(dict(R=0,H=0))*r.g[a] for a in 'RH'))
            assert all(sum(e[r.idx[a]] for a in 'RH')==2 for e in quad.to_dict())
            top[k+str(i)]=quad
            print(k,i,quad,flush=True)
    assert top['M8']==36*S*n*R**2-12*R*H
    evaluate=lambda v:r.map(v,H=3*S*n*R)
    a=evaluate(top['N7'])
    b=evaluate(top['N8']-88*top['M9']/25)
    assert a==-32*S*n*R**2/5
    assert b==4303*n**2*R**2/175
    print('N7 and N8-(88/25)M9 at H=3SnR:',a,b,flush=True)
    assert 2*4303**2>9*1120**2
    print('Fast point with transported N passed.')
if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
