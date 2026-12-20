"""Numerical check (mpmath, 40 digits) of the named lemma `shear_pointwise` of
QS/Proofs/IsodynamicJoinShearClaimD.lean, with the Lean definitions transcribed literally:
shearAngle = P/2 (angleRe e1 + angleRv v1) + shearBoundaryD at several theta, and of
HasDerivAt shearBoundary (shearBoundaryD) by a finite difference."""
import mpmath as mp
mp.mp.dps = 40
def setup(m, e, v):
    X = e**2 + v + v**2/4
    L = 1/mp.sqrt(X)
    K = L*(1 - v/2); P = 2*L/m; A2 = m*L**2*v*(1 - e**2); A = mp.sqrt(A2)
    S = mp.sqrt(4*e**2 + v**2 + 4*v)
    e1 = 2*e*(v + 2)*S/(m*(v - 2*e)*(v + 2*e))
    m1 = -2*v*S/((v - 2*e)*(v + 2*e))
    v1 = 2*S*(4*e**2 + v**3 + v**2)/(m*(v - 2*e)*(v + 2*e)*(v + 2))
    mu = m1/m
    P1 = mp.mpf(3)/2*P**2
    a1 = (2*P*P1*m**3*v*(1 - e**2) + 3*P**2*m**2*(mu*m)*v*(1 - e**2) + P**2*m**3*v1*(1 - e**2)
          - 2*P**2*m**3*v*e*e1)/4
    A1 = a1/(2*A)
    x0 = -m*v
    return dict(K=K, P=P, A=A, A1=A1, x0=x0, e1=e1, v1=v1, mu=mu, m1=m1, P1=P1)
def shearNumerator(F0, Phi1, K, P, A, A1, x):
    return (A1*F0 - Phi1*A/2)*(x*F0 - A**2) + A*(A**2*P - 2*F0*K)
def shearCos(K, P, A, A1, x0, m, e, y):
    x = m*(1 + e*y)
    return shearNumerator(1, 0, K, P, A, A1, x)/((x*1 - A**2)**2*mp.sqrt(x - x0))
def angleU(e, th): return (1 - e**2)/(1 - e*mp.cos(th))
def angleUe(e, th): return (-2*e*(1 - e*mp.cos(th)) + (1 - e**2)*mp.cos(th))/(1 - e*mp.cos(th))**2
def angleRe(e, v, th):
    U = angleU(e, th); return -(mp.sqrt(v)/2)*angleUe(e, th)/((v + U)*mp.sqrt(v + U))
def angleRv(e, v, th):
    U = angleU(e, th); return U/(2*mp.sqrt(v)*((v + U)*mp.sqrt(v + U)))
def shearAngle(K, P, A, A1, x0, m, e, th):
    c = mp.cos(th)
    return shearCos(K, P, A, A1, x0, m, e, (c - e)/(1 - e*c))*(mp.sqrt(1 - e**2)/(1 - e*c))
def alpha(P, m, e, v): return P**2*m**2*v*(1 - e**2)/4
def shearBoundary(P, m, e, v, e1, th):
    U = angleU(e, th); W = mp.sqrt(v + U); al = alpha(P, m, e, v)
    return e1*(-(P**3*m**2*v**2/8)*mp.sin(th)/(mp.sqrt(v)*(U - al)*W)
               + P/(2*(e**2 - 1))*mp.sqrt(v)*mp.sin(th)/W)
def angleUd(e, th): return -((1 - e**2)*(e*mp.sin(th)))/(1 - e*mp.cos(th))**2
def shearBoundaryD(P, m, e, v, e1, th):
    U = angleU(e, th); Ud = angleUd(e, th); W = mp.sqrt(v + U); al = alpha(P, m, e, v)
    s, c = mp.sin(th), mp.cos(th)
    f1 = c/((U - al)*W) - s*Ud/((U - al)**2*W) - s*Ud/(2*(U - al)*W**3)
    f2 = c/W - s*Ud/(2*W**3)
    return e1*(-(P**3*m**2*v**2/8)/mp.sqrt(v)*f1 + P/(2*(e**2 - 1))*mp.sqrt(v)*f2)
worst = 0; ok = True
for (m, e, v) in [(mp.mpf('1.3'), mp.mpf('0.5'), mp.mpf('0.25')), (mp.mpf('0.9'), mp.mpf('0.8'), mp.mpf('0.5')),
                  (mp.mpf('2.0'), mp.mpf('0.3'), mp.mpf('0.1'))]:
    d = setup(m, e, v)
    assert v < 2*e
    for th in [mp.mpf(k)/7*mp.pi for k in range(0, 8)] + [mp.mpf('0.123')]:
        lhs = shearAngle(d['K'], d['P'], d['A'], d['A1'], d['x0'], m, e, th)
        rhs = d['P']/2*(angleRe(e, v, th)*d['e1'] + angleRv(e, v, th)*d['v1']) + \
              shearBoundaryD(d['P'], m, e, v, d['e1'], th)
        fd = mp.diff(lambda t: shearBoundary(d['P'], m, e, v, d['e1'], t), th)
        r1 = abs(lhs - rhs); r2 = abs(fd - shearBoundaryD(d['P'], m, e, v, d['e1'], th))
        worst = max(worst, r1, r2)
        # relations used as hypotheses of the lemma
    rel = [4*d['K'] - d['P']*m*(2 - v), d['P']**2*m**2*(v**2 + 4*v + 4*e**2) - 16,
           4*d['A']**2 - d['P']**2*m**3*v*(1 - e**2),
           d['P']*m**2*(v**2 - 4*e**2)*d['e1'] - 8*e*(v + 2),
           # hypotheses of `shear_pointwise` literally (m1 = deriv m 0, P1 = 3/2 P^2)
           m*v*d['e1'] + e*(2 + v)*d['m1'],
           m*d['v1']*(2 + v) + d['m1']*v*(1 + v) - 2*m*e*d['e1'] - 2*e**2*d['m1'],
           4*(2*d['A']*d['A1']) - (2*d['P']*d['P1']*m**3*v*(1 - e**2) + 3*d['P']**2*m**2*d['m1']*v*(1 - e**2)
             + d['P']**2*m**3*d['v1']*(1 - e**2) - 2*d['P']**2*m**3*v*e*d['e1']),
           d['x0'] + m*v]
    assert d['A']**2 < m*(1 - e) and v < 2*e
    print('m e v', m, e, v, 'max |relation|', mp.nstr(max(abs(x) for x in rel), 5))
    worst = max([worst] + [abs(x) for x in rel])
print('worst residual', mp.nstr(worst, 5))
print('ALL OK' if worst < mp.mpf(10)**-25 else 'FAIL')
