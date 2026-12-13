"""Numerical checks on saved outputs only. Compare to a direct Frenet integration."""
from pathlib import Path
import re
import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp
from brief.branches import A, r, x, F, D0, D1, PP, VN

brief = Path(__file__).resolve().parents[1]/'brief'


def frenet(a, rho, s):
    assert a > 1 and s > 0 and np.isfinite([a,rho,s]).all()
    def rhs(t, state):
        T,N,B,Y = state.reshape(4,3)
        K = a+np.sqrt(a*a-1)*np.cos(2*t)
        k, tau = np.sqrt(K/s), rho-1/K
        return np.hstack((k*N, -k*T+tau*B, -tau*N, T))
    sol = solve_ivp(rhs, [0,np.pi/2], np.r_[np.eye(3).ravel(), np.zeros(3)],
                    method='DOP853', rtol=5.e-14, atol=5.e-15)
    assert sol.success and sol.t[-1]==np.pi/2
    _,N,_,Y = sol.y[:,-1].reshape(4,3)
    cross = np.cross([0,1,0],N)
    return Y@cross, np.arctan2(np.linalg.norm(cross),N[1])/np.pi


for a,i,n in [(1.5694991569,.3608938253,.7200682861),(2.8830015231,.2740596437,.4409837858)]:
    z,angle = frenet(a,i/n,n*n)
    print(f'M23 rounded A={a}, z={z:.3g}, supplement/pi={1-angle:.10f}')

for j,log in enumerate(['scan.txt','scan2.txt']):
    print('Gamma',j)
    f = sp.lambdify([A,r,x], [F,(D0,D1)[j],PP,VN], 'numpy')
    checks=[]
    for idx,line in enumerate((brief/log).read_text().splitlines(),1):
        if '** coplanar:' not in line:
            continue
        a,rho,s,theta = map(float,re.findall(r'(?:A|r|x|theta/pi)=(-?\d+\.\d+)',line))
        z,angle = frenet(a,rho,s)
        p,d,pp,v = f(a,rho,s)
        assert pp and (not j or v)
        checks.append([abs(p),abs(d),abs(z),abs(angle-theta)])
        print(f'  line {idx:2d} A={a:.7f} z={z:.2g} angle/pi={angle:.12f} pp={pp:.6g} V/n={v:.6g}')
    print(len(checks),'rows. Max absolute F,D,z,angle/pi difference from reported angle')
    print(np.max(checks,axis=0))
