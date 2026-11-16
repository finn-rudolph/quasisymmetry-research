"""Validated Bishop closure and interval-Newton existence certificate.
Run only via swarm/sw run X31. See closure_proof.md for analytic tail bound.
Arb encloses both the ODE and its a,b sensitivities with an explicit Cauchy tail.
"""
import json,time
from pathlib import Path
from flint import arb,ctx
ctx.dps=100
OUT=Path('swarm/X31/runs')

def trig_coeff(w,t,N):
    c=[(w*t).cos()];s=[(w*t).sin()]
    for n in range(N):
        c.append(-w*s[-1]/(n+1));s.append(w*c[-2]/(n+1))
    return c,s

def integrate(a,b,rho,steps=16,order=120):
    assert abs(a)<3 and abs(b)<1 and abs(rho)<arb('1/2')
    zero=arb(0);one=arb(1)
    y=[arb(z) for z in [0,0,0,0,0,1,1,0,0,0,1,0]]+[zero]*24
    h=arb.pi()/(2*steps)
    assert h<arb('1/10')
    max_tail=zero
    for step in range(steps):
        cm,sm=trig_coeff(rho-1,step*h,order)
        cp,sp=trig_coeff(rho+1,step*h,order)
        ka1=[(cm[n]+cp[n])/2 for n in range(order)]
        kb1=[(cm[n]-cp[n])/2 for n in range(order)]
        ka2=[(sm[n]+sp[n])/2 for n in range(order)]
        kb2=[(sm[n]-sp[n])/2 for n in range(order)]
        k1=[a*ka1[n]+b*kb1[n] for n in range(order)]
        k2=[a*ka2[n]+b*kb2[n] for n in range(order)]
        coeff=[y]
        for n in range(order):
            nxt=[zero]*36
            for group in range(3):
                off=12*group
                for j in range(3):
                    nxt[off+j]=coeff[n][off+j+3]/(n+1)
                    t=sum((k1[l]*coeff[n-l][off+j+6]+k2[l]*coeff[n-l][off+j+9] for l in range(n+1)),zero)
                    e1=-sum((k1[l]*coeff[n-l][off+j+3] for l in range(n+1)),zero)
                    e2=-sum((k2[l]*coeff[n-l][off+j+3] for l in range(n+1)),zero)
                    if group:
                        dk1,dk2=(ka1,ka2) if group==1 else (kb1,kb2)
                        t+=sum((dk1[l]*coeff[n-l][j+6]+dk2[l]*coeff[n-l][j+9] for l in range(n+1)),zero)
                        e1-=sum((dk1[l]*coeff[n-l][j+3] for l in range(n+1)),zero)
                        e2-=sum((dk2[l]*coeff[n-l][j+3] for l in range(n+1)),zero)
                    nxt[off+j+3]=t/(n+1);nxt[off+j+6]=e1/(n+1);nxt[off+j+9]=e2/(n+1)
            coeff.append(nxt)
        B=arb(1)
        while not all(abs(z)<B for z in y):B*=2
        # Matrix row norm <=24 in complex disk radius1/2, ratio h/R<1/5.
        tail=B*arb(12).exp()*arb('1/5')**(order+1)/arb('4/5')
        max_tail+=tail
        y=[]
        for j in range(36):
            z=coeff[-1][j]
            for c in reversed(coeff[:-1]):z=z*h+c[j]
            y.append(z+arb(0,tail))
    return y,max_tail

def closure(a,b,rho):
    y,tail=integrate(a,b,rho)
    c=rho*arb.pi()/2;sn,cs=c.sin(),c.cos()
    d=[-sn*y[6+j]+cs*y[9+j] for j in range(3)]
    f=[-y[1]*d[2]+y[2]*d[1],d[0]-arb('1/2')]
    J=[]
    for k in range(2):
        off=12*(k+1)
        dd=[-sn*y[off+6+j]+cs*y[off+9+j] for j in range(3)]
        J.append([-y[off+1]*d[2]-y[1]*dd[2]+y[off+2]*d[1]+y[2]*dd[1],dd[0]])
    return f,[[J[j][i] for j in range(2)] for i in range(2)],tail

def main():
    radius=arb('1e-35');data=json.load(open(OUT/'closure_mp.json'));rows=[]
    for ex in data:
        rho=arb(ex['rho']);a=arb(ex['a']);b=arb(ex['b'])
        f,J0,tail0=closure(a,b,rho)
        _,J,tail=closure(a+arb(0,radius),b+arb(0,radius),rho)
        # Approximate inverse uses exact decimal rationals from the independent MP run.
        j=[[arb(z) for z in row] for row in ex['jacobian']]
        det=j[0][0]*j[1][1]-j[0][1]*j[1][0]
        Y=[[j[1][1]/det,-j[0][1]/det],[-j[1][0]/det,j[0][0]/det]]
        Y=[[z.mid() for z in row] for row in Y]
        image=[];rowsums=[]
        for i in range(2):
            move=abs(sum((Y[i][k]*f[k] for k in range(2)),arb(0)))
            err=sum((abs(arb(int(i==j))-sum((Y[i][k]*J[k][j] for k in range(2)),arb(0))) for j in range(2)),arb(0))
            image.append(move+radius*err);rowsums.append(err)
        assert all(z<radius for z in image)
        assert all(z<1 for z in rowsums)
        row=dict(rho=ex['rho'],radius=str(radius),center_a=ex['a'],center_b=ex['b'],center_residual=[str(z) for z in f],interval_jacobian=[[str(z) for z in r] for r in J],newton_image_bounds=[str(z) for z in image],contraction_bounds=[str(z) for z in rowsums],tail_sum=str(tail),certified=True)
        rows.append(row);print(json.dumps(row),flush=True)
        (OUT/'closure_arb.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('CERTIFIED_THREE_CLOSED_AXES',flush=True)
if __name__=='__main__':main()
