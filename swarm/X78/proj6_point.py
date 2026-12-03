"""Independent dual-number verification and all recovered level-six directional derivatives."""
import itertools
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(ROOT/'swarm/X73'))
sys.path.insert(0,str(HERE/'brief'))
import fiber_rank as fr
import level6_consistency as l6
rt = l6.rt


def evaluate_many(polys,env,T):
    """Ordinary Taylor coefficients with dual state variables. Common product lengths are vectorized."""
    words = []
    needed = {(), *((key,) for key in env)}
    for poly in polys:
        row = []
        for coef,mono in poly:
            word = tuple(v for v,e in mono for _ in range(e))
            row.append((coef,word))
            for n in range(1,len(word)+1):
                needed.add(word[:n])
        words.append(row)
    layers = {}
    slots = {}
    for i,word in enumerate(sorted(needed,key=lambda w:(len(w),w))):
        slots[word] = i
        layers.setdefault(len(word),[]).append(word)
    vals = np.zeros((len(slots),T+1,rt.DIM),dtype=np.int64)
    vals[slots[()],0,0]=1
    for name,val in env.items():
        vals[slots[(name,)],:]=val[:T+1]
    for key,group in layers.items():
        if key<2:
            continue
        first = slots[group[0]]
        A=vals[[slots[w[:-1]] for w in group]]
        B=vals[[slots[w[-1:]] for w in group]]
        C=vals[first:first+len(group)]
        for n in range(T+1):
            for j in range(n+1):
                C[:,n,:]+=A[:,j,0:1]*B[:,n-j,:]
                C[:,n,1:]+=A[:,j,1:]*B[:,n-j,0:1]
        C[:]=C%rt.p
    out=[]
    for row in words:
        if row:
            coeff = np.array([c for c,w in row],dtype=np.int64)
            terms = vals[[slots[w] for c,w in row]]
            out.append(np.tensordot(coeff,terms,axes=1)%rt.p)
        else:
            out.append(np.zeros((T+1,rt.DIM),dtype=np.int64))
    return out


def dual_solve(A,b):
    base=[[int(v[0]) for v in row] for row in A]
    assert rt.rank_mod(base)==len(A)
    values=rt.solve_mod(base,[v[0] for v in b])
    out=np.zeros((len(A),rt.DIM),dtype=np.int64)
    out[:,0]=values
    for j in range(1,rt.DIM):
        rhs=[(int(rhs[j])-sum(int(a[j])*v for a,v in zip(row,values)))%rt.p for row,rhs in zip(A,b)]
        out[:,j]=rt.solve_mod(base,rhs)
    return out


def chart_gradient(r,x):
    # Coordinates (Kb,g,Q,Qb,Q1,Qb1,J). On K=1, gb=g*Kb+delta.
    return [int((r[2]+x[2]*r[4])%rt.p),int((r[3]+x[1]*r[4])%rt.p),*map(int,r[5:])]


def first_minor(mat,n):
    for cols in itertools.combinations(range(len(mat[0])),n):
        value=fr.signed_det([[row[j] for j in cols] for row in mat])
        if value:
            return list(cols),value
    return [],0


def chart_state(point,p):
    t,c,d,a,u,v,j=point
    k=pow(t,-1,p)
    return [z%p for z in [1,k,a,a*k+1,t*c,d*k,t*c*u,d*k*v,j]]


def evaluate(point,constants,p):
    """Return G, Psi and D Phi6 on G=0. All state gradients use independent raw Bishop coordinates."""
    rt.set_prime(p)
    x=chart_state(point,p)
    cs=dict(zip(rt.CONSTS4,constants))
    T=2
    # Through s^2 of Q^(7) at level 6 and through s^2 of the first-order flow coordinates.
    Y=rt.orbit(x,cs,9)
    env={name:rt.trunc(Y[name],T) for name in rt.STATE}
    for inv,name in [('u0','K0'),('ub0','Kb0'),('q0','Q0'),('qb0','Qb0')]:
        env[inv]=rt.sinv(env[name],T)
    xi=evaluate_many([rt.parse(rt.DATA['Xi'],cs)],env,T)[0]
    for base in ('Q','Qb'):
        for j in range(8):
            env[base+str(j)]=rt.deriv_series(Y[base+'0'],j,T)

    def frozen(v):
        field=np.zeros((T+1,rt.DIM),dtype=np.int64)
        field[0]=v
        return field

    env['hFFF']=frozen(xi[0])
    def rows(table,names,unknowns):
        parts=[]
        cols=[None]+list(unknowns)
        for name in names:
            pol=rt.parse(table[name],cs)
            split=rt.split_linear(pol,unknowns)
            parts.extend(split[k] for k in cols)
        data=iter(evaluate_many(parts,env,T))
        return [{k:next(data) for k in cols} for _ in names]

    def recover(rows,sel,unknown):
        A=[[rows[r][key][n] for key in unknown] for r,n in sel]
        b=[-rows[r][None][n]%p for r,n in sel]
        sol=dual_solve(A,b)
        return sol,A

    def resid(row,n,unknown,sol):
        val=row[None][n].copy()
        for key,v in zip(unknown,sol):
            val=(val+rt.rmul(row[key][n],v))%p
        return val

    def scalar(row,key,us,sol):
        return -rt.rmul(resid(row,0,us,sol),rt.rinv(row[key][0]))%p

    W5=rows(rt.RES,['L5_W12','L5_W21'],rt.NEW_W)
    H5=rows(rt.RES,['L5_H22'],rt.NEW)[0]
    m,A5=recover(W5,[(0,0),(1,0),(0,1),(1,1)],rt.NEW_W)
    h4=scalar(H5,'hFFFF',rt.NEW_W,m)
    upper=[xi[0],*m,h4]
    G=[xi[1]]+[resid(row,2,rt.NEW_W,m) for row in W5]+[
        resid(H5,1,rt.NEW,[h4,*m])]
    for key,val in zip(['hFFF',*rt.NEW_W,'hFFFF'],upper):
        env[key]=frozen(val)
    U=l6.NEW6N
    Ws=rows(l6.RES6,['L6_W13','L6_W22','L6_W31'],U)
    H=rows(l6.RES6,['L6_H23'],['hFFFFF',*U])[0]
    sel=[(0,0),(1,0),(2,0),(0,1),(2,1)]
    quartic,A6=recover(Ws,sel,U)
    h5=scalar(H,'hFFFFF',U,quartic)
    psi=resid(Ws[1],1,U,quartic)
    # Evaluate the tensor formula independently without using any recovered N.
    K,Kb,gg,gb=x[:4]
    a0=gg*pow(K,-1,p)%p;b0=gb*pow(Kb,-1,p)%p
    da=(int(Y['g0'][1,0])-a0*int(Y['K0'][1,0]))*pow(K,-1,p)%p
    db=(int(Y['gb0'][1,0])-b0*int(Y['Kb0'][1,0]))*pow(Kb,-1,p)%p
    delta_inv=pow((b0-a0)%p,-1,p)
    w0=2*rt.IU*(K*gb-Kb*gg)%p
    scales=[w0*pow(K,4-i,p)*pow(Kb,i,p)*pow(math.factorial(i)*math.factorial(4-i),-1,p)%p for i in (1,2,3)]
    P1,P2,P3=[int(w[None][0,0])*pow(co,-1,p)%p for w,co in zip(Ws,scales)]
    dlog=2*(int(Y['K0'][1,0])*pow(K,-1,p)+int(Y['Kb0'][1,0])*pow(Kb,-1,p))
    DP2=(int(Ws[1][None][1,0])*pow(scales[1],-1,p)-dlog*P2)%p
    tensor_psi=scales[1]*(DP2-2*delta_inv*(da*(P3-P2)+db*(P2-P1)))%p
    assert tensor_psi==int(psi[0]),(tensor_psi,int(psi[0]))
    outer=[resid(Ws[k],2,U,quartic) for k in (0,2)]
    dh_frozen=resid(H,1,['hFFFFF',*U],[h5,*quartic])
    newrows=[psi,*outer,dh_frozen]
    # At a G-zero, differentiating the recovery system gives actual D N and D h5.
    # The three value rows have zero, Psi, zero directional residuals.
    denA=[[int(v[0]) for v in row] for row in A6]
    DN=rt.solve_mod(denA,[0,-int(psi[0]),0,-2*int(outer[0][0]),-2*int(outer[1][0])])
    Dh5=-(int(dh_frozen[0])+sum(int(H[k][0,0])*v for k,v in zip(U,DN)))*pow(int(H['hFFFFF'][0,0]),-1,p)%p
    # Check every undifferentiated exported constraint, including the H rows
    # outside the recovery. These value-only tests make no structural assumption.
    for key,val in zip([*U,'hFFFFF'],[*quartic,h5]):
        env[key]=frozen(val)
    for base in ('Q','Qb'):
        for j in (8,9):
            env[base+str(j)]=rt.deriv_series(Y[base+'0'],j,0)
    five_keys=[k for k in rt.RES if k.startswith('L5')]
    six_keys=list(l6.RES6)
    raw=evaluate_many([rt.parse(rt.RES[k],cs) for k in five_keys]+[
        rt.parse(l6.RES6[k],cs) for k in six_keys],env,0)
    raw5=[int(z[0,0]) for z in raw[:len(five_keys)]]
    raw6=[int(z[0,0]) for z in raw[len(five_keys):]]
    return x,upper,G,quartic,h5,newrows,[*DN,Dh5],raw5,raw6


def verify(p,constants,point,expected):
    x,upper,G,N,h5,newrows,D6,raw5,raw6=evaluate(point,constants,p)
    assert [int(u[0]) for u in upper]==expected, ([int(u[0]) for u in upper],expected)
    assert all(v[0]==0 for v in G),[int(v[0]) for v in G]
    # Independent implementation of the actual inferred level-5 derivative, using X73.
    t,c,d,a,u,v,j=point
    cs=dict(zip(rt.CONSTS4,constants))
    outputs=fr.jets_of_outputs(x,cs,1)
    level5=[outputs[k][1] for k in ['Xi',*rt.NEW_W,'h4']]
    assert not any(q[0] for q in level5),[int(z[0]) for z in level5]
    # Test ranks of the actual G as well as its alternative residual coordinates.
    def contraction(pos):
        return sum(math.comb(3,i)*pow(pos,i,p)*z for i,z in enumerate(level5[1:5]))%p
    trueG=[level5[0],contraction(a),contraction((a+t)%p),level5[-1]]
    gradG=[chart_gradient(row,x) for row in G]
    gradtrue=[chart_gradient(row,x) for row in trueG]
    assert rt.rank_mod(gradtrue+gradG)==rt.rank_mod(gradG)==rt.rank_mod(gradtrue)
    gradall=gradG+[chart_gradient(z,x) for z in newrows]
    print('witness',p,point,'fixed named profile',constants,'upper',expected,'actual G',[int(z[0]) for z in trueG],flush=True)
    assert not any(raw5)
    r3=int(newrows[0][0])*pow(6*rt.IU*x[0],-1,p)%p
    r4=x[1]*r3*pow(2*x[0],-1,p)%p
    r5=x[1]*r4*pow(5*x[0],-1,p)%p
    assert raw6==[0,0,0,0,0,0,r3,r4,r5],raw6
    print('all undifferentiated level-five rows',raw5,'level-six W13 W22 W31 H05 H14 H23 H32 H41 H50',raw6)
    print('quartic',[int(z[0]) for z in N],'h5',int(h5[0]),'Psi, W13[2], W31[2], H23[1]',[int(z[0]) for z in newrows],'DN,Dh5',D6)
    print('fixed-delta G Jacobian',gradG,'minor',first_minor(gradG,4),'actual G minor',first_minor(gradtrue,4))
    velcols=(1,4,5,6)
    print('fixed-position G minor on g,Q1,Qb1,J',fr.signed_det([[row[i] for i in velcols] for row in gradG]))
    print('Psi gradient',gradall[4],'rank(G,Psi)',rt.rank_mod(gradall[:5]),'minor',first_minor(gradall[:5],5),'rank all',rt.rank_mod(gradall))
    combine = lambda co: [sum(c*r[i] for c,r in zip(co,gradall[5:]))%p for i in range(7)]
    combinations=[(1,-3,1),(2,4,5)]
    combination_values=[sum(c*int(z[0]) for c,z in zip(co,newrows[1:]))%p for co in combinations]
    det=fr.signed_det(gradall[:5]+[combine(co) for co in combinations])
    print('Y-3Z+H,2Y+4Z+5H',combination_values,'seven-row minor',det)
    print('prefix minors r=6,7',[first_minor(gradall[:r],r) for r in (6,7)],flush=True)
    return [int(z[0]) for z in newrows]
