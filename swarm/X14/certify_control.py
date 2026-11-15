"""Contraction certificate for a saved planar finite tower zero.

Every asserted bound uses outward mpmath intervals or decimal rounding bounds.
The center and the computed preconditioner are exact finite decimal rationals.
No claim about an infinite formal series follows from a PASS.
"""
import sys,json,time,os
sys.path.insert(0,"swarm/X1")
from decimal import Decimal,getcontext,localcontext,ROUND_CEILING
import numpy as np
import mpmath as mp
from decimal_tower import DecimalTower
from interval_tower import IntervalTower
from operator_jacobian import operator_jacobian,differential_orders
from decimal_linear import solve

source=sys.argv[1];digits=int(sys.argv[2]);radius=Decimal(sys.argv[3]);data=json.load(open(source))
N,K=data['N'],data['K'];infl=data.get('infl',False);assert data['planar'] and N in (4,5)
getcontext().prec=digits;mp.mp.dps=digits
t=time.monotonic();tw=DecimalTower(N,K,True,infl,digits=digits)
x=np.array([Decimal(v) for v in data['xf']],dtype=object)

def full_jacobian(tower,center):
    if not infl:return operator_jacobian(tower,center,orders=differential_orders(tower))
    if N==4 and os.environ.get('X1_INFL_OPERATOR','0')=='1':
        from inflection_jacobian import inflection_jacobian
        return inflection_jacobian(tower,center,int(os.environ.get('X1_JAC_CHUNK','64')))
    # Keep interval tangent storage within the lane's memory allocation.
    chunk=int(os.environ.get('X1_JAC_CHUNK','48'));blocks=[]
    for start in range(0,len(tower.ifree),chunk):
        selected=tower.ifree[start:start+chunk]
        directions=np.zeros((tower.nfull,len(selected)),dtype=int)
        directions[selected,np.arange(len(selected))]=1
        residual,block=tower.residual(center,directions);blocks.append(block)
    return residual,np.concatenate(blocks,axis=1)

def retained_rows(tower):
    # Proved reflection identities, never a numerical rank-based row omission.
    return np.array([i for i,(tag,h,k) in enumerate(tower.labels)
        if not (infl and tag in ('pt_a2','pt_a3','pt_a4') and h%2==1)])

if os.environ.get('X1_ARB_POINT','0')=='1':
    from arb_tower import ArbTower
    pt=ArbTower(N,K,True,infl,digits=digits)
    r,J=full_jacobian(pt,x);keep=retained_rows(pt)
    J=np.array([[Decimal(v.mid().str(digits+5,radius=False,more=True)) if hasattr(v,'mid') else Decimal(str(v)) for v in row] for row in J],dtype=object)
else:
    r,J=full_jacobian(tw,x);keep=retained_rows(tw)
J=J[keep]
norm_slots={('sig2' if infl else 'sig1'):tw.sl['sig'].start+(2 if infl else 1),
    'kap0':tw.sl['kap'].start,'j1':tw.sl['j1'].start,'P1':tw.sl['P1'].start}
fixed_names=os.environ.get('X1_CERT_FIX',','.join(norm_slots)).split(',')
fixed={norm_slots[name] for name in fixed_names if name}
allowed=np.array([j for j,i in enumerate(tw.ifree) if i not in fixed])
cs=np.array([max(Decimal(1),abs(x[i])) for i in tw.ifree[allowed]],dtype=object)
A=J[:,allowed]*cs[None,:]
rs=np.array([Decimal(10)**(-max(abs(v) for v in row).adjusted()) for row in A],dtype=object)
A=A*rs[:,None]
_,rank,piv=solve(A,np.full(len(A),Decimal(0),dtype=object),True,threshold=Decimal(10)**(-digits//2))
print('POINT JACOBIAN',dict(K=K,rank=rank,rows=len(A),seconds=round(time.monotonic()-t,2)),flush=True)
assert rank==len(A),'cannot select a regular square subsystem at this precision'
cols=tw.ifree[allowed[piv]];cs=cs[piv];A=A[:,piv];n=len(A)
if os.environ.get('X1_ARB','0')=='1':
    from flint import arb,arb_mat,ctx as arbctx
    arbctx.dps=digits
    inv=arb_mat([[arb(str(v)) for v in row] for row in A]).inv()
    C=np.array([[Decimal(inv[i,j].mid().str(digits+5,radius=False,more=True)) for j in range(n)] for i in range(n)],dtype=object)
else:
    mm=mp.matrix([[str(v) for v in row] for row in A]);inv=mm**-1
    C=np.array([[Decimal(str(inv[i,j])) for j in range(n)] for i in range(n)],dtype=object)
P=C@A
with localcontext() as ctx:
    ctx.prec=digits;ctx.rounding=ROUND_CEILING
    def ninf(M):return max(sum(abs(v) for v in row) for row in M)
    cn=ninf(C);an=ninf(A)
    # Rounding in the decimal product and subtraction is bounded separately.
    err=ninf(np.eye(n,dtype=int)-P)
    u=Decimal(10)**(1-digits);gamma=(2*n+4)*u/(1-(2*n+4)*u)
    eta=2*(err+gamma*cn*an+u)
print('PRECONDITIONER',dict(norm=str(cn),point_defect_bound=str(eta),seconds=round(time.monotonic()-t,2)),flush=True)
if os.environ.get('X1_ARB','0')=='1':
    from arb_tower import ArbTower
    itw=ArbTower(N,K,True,infl,digits=digits)
elif os.environ.get('X1_DIRECTED','0')=='1':
    from directed_interval import DirectedTower
    itw=DirectedTower(N,K,True,infl,digits=digits)
else:itw=IntervalTower(N,K,True,infl,digits=digits)
iv=mp.iv;bscalar=itw.r.scalar
xi=np.array([bscalar(str(v)) for v in x],dtype=object)
fi,_=itw.residual(xi);fi=fi[keep]

def upper_abs(v):
    """Exact binary endpoints -> nonnegative upward-rounded decimal bound."""
    if hasattr(v,'abs_upper'):
        man,exp=v.abs_upper().man_exp();man=int(man);exp=int(exp)
        with localcontext() as ctx:
            ctx.prec=digits;ctx.rounding=ROUND_CEILING
            return Decimal(man)*(Decimal(2)**exp)
    if hasattr(v,'lo'):return max(v.lo.copy_abs(),v.hi.copy_abs())
    ans=[]
    for sign,man,exp,bc in v._mpi_:
        if bc<0:raise ArithmeticError('nonfinite interval endpoint')
        with localcontext() as ctx:
            ctx.prec=digits;ctx.rounding=ROUND_CEILING
            ans.append(Decimal(man)*(Decimal(2)**exp))
    return max(ans)

fmax=max(upper_abs(v*bscalar(str(s))) for v,s in zip(fi,rs))
box=xi.copy();ball=bscalar([str(-radius),str(radius)])
for i,sc in zip(cols,cs):box[i]+=bscalar(str(sc))*ball
for name,i in norm_slots.items():assert 0 not in box[i],('unit box includes zero',name)
_,Ji=full_jacobian(itw,box);Ji=Ji[keep]
lookup={int(i):j for j,i in enumerate(itw.ifree)}
with localcontext() as ctx:
    ctx.prec=digits;ctx.rounding=ROUND_CEILING
    emax=Decimal(0)
    for i in range(n):
        total=Decimal(0)
        for j,c in enumerate(cols):
            dij=Ji[i,lookup[int(c)]]*bscalar(str(rs[i]))*bscalar(str(cs[j]))-bscalar(str(A[i,j]))
            total+=upper_abs(dij)
        emax=max(emax,total)
    q=eta+cn*emax;beta=cn*fmax;selfmap=beta+q*radius
passed=q<Decimal('0.5') and selfmap<radius
record=dict(source=source,N=N,K=K,infl=infl,digits=digits,fixed_names=fixed_names,backend='arb' if os.environ.get('X1_ARB','0')=='1' else 'directed_decimal' if os.environ.get('X1_DIRECTED','0')=='1' else 'mpmath_iv',rows=n,omitted_reflection_rows=5 if infl else 0,radius=str(radius),scaled_residual_bound=str(fmax),
    preconditioner_norm_bound=str(cn),point_defect_bound=str(eta),jacobian_box_difference_bound=str(emax),
    contraction_bound=str(q),newton_displacement_bound=str(beta),selfmap_bound=str(selfmap),
    selected_full_columns=[int(v) for v in cols],passed=passed,seconds=round(time.monotonic()-t,2))
out=f'swarm/X14/runs/certificate_control'+(f'_N{N}' if N!=4 else '')+f'_K{K}'+('_infl' if infl else '')+'.json'
with open(out,'w') as f:json.dump(record,f,indent=2)
print('CERTIFICATE',json.dumps(record),flush=True)
assert passed,'enclosure too broad: no nonexistence conclusion'
