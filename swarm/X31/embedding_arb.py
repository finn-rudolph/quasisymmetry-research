"""Rigorous embeddedness check for X31's certified closed Bishop curves.
Taylor-enclosed cell centers + unit-speed balls; neighboring cells use tangent monotonicity.
"""
import json,time
from flint import arb,ctx
from closure_arb import trig_coeff
ctx.dps=80
ZERO=arb(0)

def step(y,a,b,rho,t,h,order=64):
    assert h<arb('1/25')
    cm,sm=trig_coeff(rho-1,t,order);cp,sp=trig_coeff(rho+1,t,order)
    k1=[((a+b)*cm[n]+(a-b)*cp[n])/2 for n in range(order)]
    k2=[((a+b)*sm[n]+(a-b)*sp[n])/2 for n in range(order)]
    coeff=[y]
    for n in range(order):
        nxt=[coeff[n][j+3]/(n+1) for j in range(3)]+[ZERO]*9
        for j in range(3):
            nxt[j+3]=sum((k1[l]*coeff[n-l][j+6]+k2[l]*coeff[n-l][j+9] for l in range(n+1)),ZERO)/(n+1)
            nxt[j+6]=-sum((k1[l]*coeff[n-l][j+3] for l in range(n+1)),ZERO)/(n+1)
            nxt[j+9]=-sum((k2[l]*coeff[n-l][j+3] for l in range(n+1)),ZERO)/(n+1)
        coeff.append(nxt)
    B=arb(1)
    while not all(abs(z)<B for z in y):B*=2
    tail=B*arb(12).exp()*arb('2/25')**(order+1)/arb('23/25')
    out=[]
    for j in range(12):
        z=coeff[-1][j]
        for c in coeff[-2::-1]:z=z*h+c[j]
        out.append(z+arb(0,tail))
    return out

def main():
    rows=[]
    for ex in json.load(open('swarm/X31/runs/closure_mp.json')):
        M=512 if ex['rho']=='0.4' else 256;h=3*arb.pi()/M
        a=arb(ex['a'],'1e-35');b=arb(ex['b'],'1e-35');rho=arb(ex['rho'])
        assert 0<b and b<a and a<3 and abs(rho)<arb('1/2')
        y=[arb(z) for z in [0,0,0,0,0,1,1,0,0,0,1,0]]
        y=step(y,a,b,rho,arb(0),h/2);centers=[y[:3]]
        for i in range(1,M):
            y=step(y,a,b,rho,(arb(i)-arb('1/2'))*h,h)
            centers.append(y[:3])
        failed=[];minratio=arb(10000);checked=0
        for i in range(M):
            for j in range(i+1,M):
                delta=min(j-i,M-(j-i))
                if delta<2:continue
                ds=sum(((centers[i][k]-centers[j][k])**2 for k in range(3)),arb(0))
                checked+=1
                if not ds>h*h:failed.append([i,j,str(ds)])
                ratio=ds/(h*h)
                if ratio<minratio:minratio=ratio
        assert not failed,failed[:10]
        # For same/neighbor cells, cyclic arclength separation<2h and |T'|<3.
        assert 6*h<1
        row=dict(rho=ex['rho'],cells=M,cell_width=str(h),pairs_checked=checked,diagnostic_min_distance_squared_over_h_squared=str(minratio),tangent_monotonicity_lower=str(1-(6*h)**2/2),certified_embedded=True)
        rows.append(row);print(json.dumps(row),flush=True)
        json.dump(rows,open('swarm/X31/runs/embedding_arb.json','w'),indent=2)
    print('CERTIFIED_THREE_EMBEDDED_CLOSED_AXES',flush=True)
if __name__=='__main__':main()
