"""Independent action differences and mirror events for the synthetic QA example.
Also check reported design ratios by reducing the saved pitch data.
"""
import math, json, time, hashlib, re
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import solve_ivp
start=time.monotonic()
root=Path(__file__).resolve().parents[1]
read=lambda f:json.loads((root/f).read_text())
def inputs():
    other=root.parent/'M182'
    for p,log,pattern in [(other/'scratch/public',other/'INBOX.md',r'^([0-9a-f]{64})  (\S+.nc) '),
                         (root/'scratch',root/'redesign_steps_fine.txt',r'^scratch (\S+.npz) sha256 ([0-9a-f]{64})')]:
        hashes=re.findall(pattern,log.read_text(),re.M)
        assert len(hashes)==(11 if p.name=='public' else 2)
        for a,b in hashes:
            h,name=(a,b) if len(a)==64 else (b,a)
            assert hashlib.sha256((p/name).read_bytes()).hexdigest()==h
        print(len(hashes),'hashes match',log.name)

d=read('annulus.json')
assert d['N']==0 and d['b_ref']==1
s0,eta,n=d['s0'],d['eta'],d['turns']
rows=d['surfaces']
m,l=np.array(rows[0]['modes']).T[:2]
assert set(l)=={0,2,-2}
T=np.array([[1,np.sqrt(r['s']),r['s']] for r in rows])
wcoef=np.linalg.solve(T,[r['iota'] for r in rows])
bc=np.linalg.solve(T,[np.array(r['modes'])[:,2:].ravel() for r in rows])
def w(s):
    return np.array([1,math.sqrt(s),s])@wcoef
def F(s):
    return s*(np.array([1,2*math.sqrt(s)/3,s/2])@wcoef)
def coeff(s,eps):
    a,b=(np.array([1,math.sqrt(s),s])@bc).reshape(-1,2).T
    return np.where(l,eps*a,a),np.where(l,eps*b,b)
def strength(t,s=s0,eps=0,u=0):
    C,S=coeff(s,eps)
    x=np.asarray(t)[...,None]*m-(u+np.asarray(t)[...,None]/w(s))*l
    return np.cos(x)@C+np.sin(x)@S
lo=minimize_scalar(strength,bounds=(-1,1),method='bounded',options={'xatol':1e-13}).fun
hi=-minimize_scalar(lambda x:-strength(x),bounds=(2,4),method='bounded',options={'xatol':1e-13}).fun
def solve(y,s,eps,u,left=True):
    return brentq(lambda t:strength(t,s,eps,u)-y,*((-3.,0.) if left else (0.,3.)),xtol=2e-14)
x,wt=np.polynomial.legendre.leggauss(112)
def half(y,s,eps,u):
    a,b=[solve(y,s,eps,u,flag) for flag in (True,False)]
    t=(a+b)/2+(b-a)/2*np.sin(x*np.pi/2)
    B=strength(t,s,eps,u)
    return np.dot(wt,np.sqrt(1-B/y)/B*np.cos(x*np.pi/2))*np.pi*(b-a)/(4*w(s))
def diff(f,h): return (f(h)-f(-h))/(2*h)
phases=np.arange(16)*np.pi/8
def add(kicks,delta):
    # Real initial phases, stepping the two signed shifts in order.
    loss=0.
    r=np.zeros_like(phases)
    for i in range(n):
        v=2*(phases+i*delta)
        a,b=(np.array([np.cos(v),np.sin(v)]).T@kicks).T
        loss+=np.mean((r+a)**2+(r+b)**2)
        r+=b
    return loss/(2*n)
def local(y,h):
    js=diff(lambda t:half(y,s0+t,0,0),h*1.e-5)
    c,b=[diff(lambda eps:half(y,s0,eps,u),h*.01) for u in (0,np.pi/4)]
    full=4*eta/w(s0)*np.array([-b,c])
    return add(np.stack([full/2,full],axis=1),2*eta*js/w(s0))

def track(y,u,eps):
    # Canonical coordinates s,t,p,phi. Use constant-energy mirror events p+F=0.
    a=solve(y,s0,eps,u)
    mask=np.where(l,eps,1)
    def rhs(_,state):
        s,t,p,phi=state
        C,S=coeff(s,eps)
        Cs,Ss=(bc[1]/(2*math.sqrt(s))+bc[2]).reshape(-1,2).T*mask
        x=t*m-phi*l
        c,b=np.cos(x),np.sin(x)
        B=C@c+S@b
        Bt,Bp=(S*c-C*b)@m,-(S*c-C*b)@l
        Bs=Cs@c+Ss@b
        q=(p+F(s))/eta
        U=eta*(q*q*B+.5/y)
        return [-U*Bt,w(s)*q*B*B+U*Bs,-U*Bp,q*B*B]
    def cross(_,state): return state[2]+F(state[0])
    cross.terminal=3
    r=solve_ivp(rhs,(0,550),[s0,a,-F(s0),u+a/w(s0)],method='DOP853',
                rtol=4.e-13,atol=1.e-14,events=cross)
    assert r.status==1 and r.t_events[0][0]==0
    events=r.y_events[0]
    return events[1:,0]-s0,events[-1,3]-events[0,3]
def wide(y,h):
    delta=track(y,0,0)[1]
    kicks=np.array([diff(lambda eps:track(y,u,eps)[0],h*.01) for u in (0,np.pi/4)])
    return add(kicks,delta)
def check(f,nq,h,name,key):
    pts,W=np.polynomial.legendre.leggauss(nq)
    a,b=d['band']
    ys=lo+(hi-lo)*(a+(b-a)*(1+pts)/2)
    value=math.sqrt(W@[f(y,h) for y in ys]/2)
    target=read(name)[key]
    print(key,nq,h,value,'reference',target,'relative difference',value/target-1)
    assert abs(value/target-1)<3e-6
def cases(*files):
    out={}
    for f in files:
        count=0
        for field in read(f+'_fine.json'):
            family=field['key']
            for item in field['rows']:
                score=item['score']
                for track in item['tracks']:
                    assert track['count']==track['nline']*track['npitch']
                    count+=track['count']
                    for z in track['results']:
                        a=out.setdefault(family,{}).setdefault((track['start_s'],track['eta']/field['eta'],z['k']),{})
                        assert score not in a
                        a[score]=np.array([z['all_tip'],z['tip']])
                        for j,t in enumerate(['all_by_q','by_q']):
                            if t in z:
                                assert len(z[t])==track['npitch']
                                rms=np.linalg.norm(z[t])/math.sqrt(track['npitch'])
                                assert abs(rms/a[score][j]-1)<1.e-13
        print(f,count,'launches')
    return out
def compare():
    for family,records in cases('orbit','phase_orbit').items():
        for k in (1,32):
            a=records[(.5,1.,k)]
            print(family,k,'RMS ratios all, max', {key:(v/a['joint']).round(7).tolist() for key,v in a.items()})
    for family,records in cases('stress','phase_stress').items():
        V=np.array([[a[f]/a['joint'] for f in ('range','local_range')] for (s,width,k),a in records.items() if k in (8,32)])
        assert V.shape==(8,2,2)
        print(family,'range then local, columns all and max','geom',np.exp(np.log(V).mean(axis=0)),'worst',V.max(axis=0),'max diff',abs(V[:,1]/V[:,0]-1).max(axis=0))
if __name__=='__main__':
    inputs()
    compare()
    for h in (1,.5):
        for f,nq,name,key in [(local,48,'advance_example.txt','D_advance'),(wide,24,'annulus.txt','D_tip')]:
            check(f,round(nq/h),h,name,key)
    print('PASS seconds',round(time.monotonic()-start,3))
