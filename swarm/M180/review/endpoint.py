"""Pressure example, endpoint check. Integrate total magnetic pressure from the actual start."""
import math
from scipy.integrate import solve_ivp

def mu(r):
    return 1 + (1-r)**2

def rhs(r, state):
    pp = r*(0.02*math.exp(-((r-1)/0.25)**2)
            -1.863748697283*math.exp(-((r-0.5)/0.12)**2))
    return [-pp - 2*r*mu(r)**2*state[0]/(1 + (r*mu(r))**2)]

r0 = 0.001
for step in [0.01, 0.001]:
    sol = solve_ivp(rhs, (r0, 1), [0.5*(1+(r0*mu(r0))**2)], t_eval=[0.97,0.985,1],
                    max_step=step, rtol=1e-12, atol=1e-14)
    assert sol.success and sol.t[-1] == 1
    for r,h in zip(sol.t,sol.y[0]):
        z2=2*h/(1+(r*mu(r))**2)
        print(f"step {step}, r={r:.3f}, Bz^2={z2:.10f}, Bz={math.sqrt(z2):.10f}")
