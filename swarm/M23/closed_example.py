"""Data of closed axes of the class G = 0 that pass third order (MHS), for cross-checks with other near-axis codes.
Units: B0 = 1, psi = r^2/2, eta = 1, arclength s (g = 1).  Writes runs/closed_examples.json."""
import json, numpy as np
from scipy.integrate import solve_ivp

def constants(nu, A, I2):
    b02 = -(2*A**2*I2**2*nu**2 + 2*A*I2**2 - A*nu**2 - 2*I2**2*nu**2 + 4*I2*nu - 1)/4
    c12 = (8*A**3*I2**4*nu + 6*A**3*I2**2*nu**3 - 8*A**2*I2**3*nu**2 - 8*A**2*I2**2*nu - 3*A**2*nu**3 - 8*A*I2**4*nu
           - 6*A*I2**2*nu**3 + 12*A*I2*nu**2 + 2*A*nu + 8*I2**3*nu**2 - 8*I2**2*nu + 8*I2 + 2*nu**3)/(16*A*nu)
    pp = nu*(2*A**2*I2**2*nu - A*nu - 2*I2**2*nu + 4*I2)/2
    j2 = -nu*(2*A*I2**2 - 1)/4
    I4 = (4*A**3*I2**4*nu - 2*A**2*I2**3*nu**2 - 4*A**2*I2**2*nu - 4*A*I2**4*nu - 4*A*I2**3 + A*I2*nu**2 + A*nu
          + 2*I2**3*nu**2 - 4*I2**2*nu + 6*I2)/8
    return dict(eta=1.0, b20=b02 + 0.5, b11=0.0, b02=b02, c30=c12 + 1/6, c21=0.0, c12=c12, c03=0.0, iota2=j2, I2=I2, I4=I4,
                p_psi0=pp, G2=-pp/2 - nu*I2)

def curve(nu, A, I2, q, npts=240):
    al = np.sqrt(A + np.sqrt(A*A - 1))
    def f(s, y):
        t, e1, e2 = y[3:6], y[6:9], y[9:12]
        K = np.exp(1j*I2*s)*(al*np.cos(nu*s) - 1j/al*np.sin(nu*s))
        return np.concatenate([t, K.real*e1 + K.imag*e2, -K.real*t, -K.imag*t])
    L = q*np.pi/nu
    s = np.linspace(0, L, npts + 1)
    y0 = np.concatenate([np.zeros(3), [0, 0, 1], [1, 0, 0], [0, 1, 0]])
    sol = solve_ivp(f, [0, L], y0, rtol=1e-12, atol=1e-14, method='DOP853', t_eval=s)
    x = sol.y[0:3].T
    return L, x, np.linalg.norm(x[-1] - x[0]), np.linalg.norm(sol.y[3:6, -1] - sol.y[3:6, 0])

out = []
for (q, A, nu, I2) in ((3, 1.9707331745, 0.8218172004, 0.0), (3, 1.9790451859, 0.8087790679, 0.1617558136),
                       (3, 1.9547889908, 0.8118502531, 0.3247401013)):
    L, x, dx, dt = curve(nu, A, I2, q)
    c = constants(nu, A, I2)
    kap2 = lambda s: A + np.sqrt(A*A - 1)*np.cos(2*nu*s)
    out.append(dict(q=q, A=A, nu=nu, I2=I2, length=L, closure_dx=dx, closure_dt=dt, constants=c,
                    kappa_range=[float(np.sqrt(A - np.sqrt(A*A - 1))), float(np.sqrt(A + np.sqrt(A*A - 1)))],
                    helical_transform_per_turn=q/2, axis_xyz=[[round(float(v), 9) for v in p] for p in x[::8]]))
    print('q=%d A=%.10f nu=%.10f I2=%.10f L=%.6f closure %.1e %.1e pp=%.6f b20=%.6f b02=%.6f c30=%.6f c12=%.6f iota2=%.6f I4=%.6f' % (
        q, A, nu, I2, L, dx, dt, c['p_psi0'], c['b20'], c['b02'], c['c30'], c['c12'], c['iota2'], c['I4']))
json.dump(dict(note='kappa^2 = A + sqrt(A^2-1) cos(2 nu s), tau = I2 - nu/kappa^2, sigma = kappa\'/(nu kappa); B = 1 + r cos th '
               '+ r^2 (b20 cos^2 + b02 sin^2) + r^3 (c30 cos^3 + c12 cos sin^2) + ...; iota = nu*L/(2 pi) + N + iota2 r^2; '
               'I = I2 r^2 + I4 r^4; p_psi = p_psi0 + ...; G = 1 + G2 r^2 + ... (per unit arclength: multiply by L/2pi for '
               'the 2pi-periodic Boozer angle); axis_xyz: every 8th of 240 points from the Bishop-frame ODE', examples=out),
          open('swarm/M23/runs/closed_examples.json', 'w'), indent=1)
