"""Lift a quadratic-null symmetry-breaking direction to higher epsilon order.

At order r>=3, allow changing the preceding coefficient by ANY full linearized
kernel vector; its order-r effect is the polarized Hessian with the first-order
direction. All corrections are solved exactly mod p and then re-evaluated.
"""
import sys,time,json
import numpy as np
from mhs_tangent import (OUT,P,S3,Jet,base,MHS,Cols,Rows,jacobian,monos,mdot,
                         curl,cross,dot,div,grad,inv_mod)
from second_order import quadratic
from finite_linalg import solve_many,solve_affine,rank

def formal_coefficient(pairs,amps,R,rows,op):
    N=pairs[0].N;zero=S3.const(0,N)
    zz=Jet(N)
    pairs=list(pairs)+[zz]*(R+1-len(pairs))
    amps=list(amps)+[zero]*(R+1-len(amps))
    ea=zero;eb=[zero for _ in range(3)];ed=[zero for _ in range(3)]
    for i in range(R+1):
        U=pairs[i].u;nn=pairs[R-i].n
        ea=ea+dot(pairs[i].n,nn)
        for c in range(3):
            eb[c]=eb[c]+sum(((U[c].d(j)+U[j].d(c))*nn[j] for j in range(3)),zero)*inv_mod(2)
            ed[c]=ed[c]+dot(U,grad(nn[c]))-dot(nn,grad(U[c]))
    if R==0:ea=ea-1
    f=rows.extract(ea,eb,div(pairs[R].u),ed)
    B=[];J=[];F=[]
    for k in range(R+1):
        b=[sum((amps[i]*pairs[k-i].n[c] for i in range(k+1)),zero) for c in range(3)]
        B.append(b);J.append(curl(b))
        force=[zero for _ in range(3)]
        for i in range(k+1):
            force=[a+b for a,b in zip(force,cross(J[i],B[k-i]))]
        F.append(force)
    ub=sum((dot(pairs[i].u,grad(amps[R-i])) for i in range(R+1)),zero)
    uf=sum((dot(pairs[i].u,F[R-i]) for i in range(R+1)),zero)
    g=op.extract(div(B[R]),ub,curl(F[R]),uf)
    return f,g

def main():
    M=int(sys.argv[1]);maxR=int(sys.argv[2]);mode=sys.argv[3] if len(sys.argv)>3 else 'cone0'
    N=M+3;t0=time.monotonic()
    pair,beta,B,J,p=base(N)
    rows=Rows(range(M+1));cols=Cols([-1]+list(range(M+1)))
    op=MHS(M,pair,beta,B,J,p);bm=monos(M)
    initial=np.load(OUT/f'second_M{M}_p{P}_{mode}.npz')
    K=np.load(OUT/f'f1_kernel_M{M}_p{P}.npz')['K']
    data=np.load(OUT/f'mhs_kernel_M{M}_p{P}.npz');Q=data['Q'];H=data['H']
    Vpair=mdot(K,Q[:K.shape[1]]);Vbeta=Q[K.shape[1]:]
    def unpack(v,b):
        jp=Jet(N);cols.write(jp,v);jb=S3.const(0,N)
        for m,c in zip(bm,b):jb.a[m]=c
        return jp,jb
    first,firstb=unpack(initial['v_pair'],initial['v_beta'])
    second,secondb=unpack(initial['w_pair'],initial['w_beta'])
    pairs=[pair,first,second];amps=[beta,firstb,secondb]
    for R in [1,2]:
        f,g=formal_coefficient(pairs,amps,R,rows,op)
        assert not np.any(f) and not np.any(g)
    print('initial orders 0..2 pass; prime',P,'M',M,'mode',mode,flush=True)
    # Bilinear forcing caused by changing any preceding correction by a kernel vector.
    qv=quadratic(pair,beta,first,firstb,op,rows)
    CF=[];CG=[]
    for j in range(Q.shape[1]):
        jp,jb=unpack(Vpair[:,j],Vbeta[:,j]);qk=quadratic(pair,beta,jp,jb,op,rows)
        sm=Jet(N)
        sm.u=[a+b for a,b in zip(first.u,jp.u)]
        sm.n=[a+b for a,b in zip(first.n,jp.n)]
        qs=quadratic(pair,beta,sm,firstb+jb,op,rows)
        CF.append((qs[0]-qv[0]-qk[0])%P)
        CG.append((qs[1]-qv[1]-qk[1])%P)
    CF=np.array(CF).T;CG=np.array(CG).T
    Jm=jacobian(pair,rows,cols)
    print('polarized Hessian built, columns',CF.shape[1],'elapsed',round(time.monotonic()-t0,1),flush=True)
    results=[]
    for R in range(3,maxR+1):
        f,g=formal_coefficient(pairs,amps,R,rows,op)
        XX,RF,rf=solve_many(Jm,np.column_stack([(-f)%P,(-CF)%P]))
        effects=[]
        for j in range(XX.shape[1]):
            jp,jb=unpack(XX[:,j],np.zeros(len(bm),dtype=np.int64))
            effects.append(op.linear(jp,jb)[0])
        effects=np.array(effects).T
        lhs=np.block([[np.zeros((RF.shape[0],H.shape[1]),dtype=np.int64),RF[:,1:]],
                      [H,(effects[:,1:]+CG)%P]])
        rhs=np.concatenate([(-RF[:,0])%P,(-g-effects[:,0])%P])
        keep=np.any(lhs,axis=1)|(rhs!=0)
        sol,rk,nf=solve_affine(lhs[keep],rhs[keep],np.random.default_rng(0),particular_only=True)
        good=sol is not None
        print('order',R,'solvable',good,'matrix',lhs[keep].shape,'rank',rk,
              'elapsed',round(time.monotonic()-t0,1),flush=True)
        results.append(dict(order=R,solvable=good,rank=rk))
        if not good:break
        coef=sol[H.shape[1]:]
        old_pair=(cols.read(pairs[-1])+mdot(Vpair,coef))%P
        old_beta=np.array([amps[-1].a[m] for m in bm],dtype=np.int64)
        old_beta=(old_beta+mdot(Vbeta,coef))%P
        pairs[-1],amps[-1]=unpack(old_pair,old_beta)
        new_pair=(XX[:,0]+mdot(XX[:,1:],coef)+mdot(K,sol[:K.shape[1]]))%P
        new_beta=sol[K.shape[1]:H.shape[1]]
        jp,jb=unpack(new_pair,new_beta);pairs.append(jp);amps.append(jb)
        for rcheck in [R-1,R]:
            ff,gg=formal_coefficient(pairs,amps,rcheck,rows,op)
            assert not np.any(ff) and not np.any(gg),(R,rcheck,np.count_nonzero(ff),np.count_nonzero(gg))
        print('orders',R-1,R,'re-evaluated: identically zero mod p',flush=True)
        np.savez_compressed(OUT/f'higher_M{M}_p{P}_{mode}.npz',
                            pairs=np.array([cols.read(jp) for jp in pairs[1:]]),
                            amplitudes=np.array([[b.a[m] for m in bm] for b in amps[1:]]))
    ans=dict(prime=P,M=M,mode=mode,results=results,elapsed=time.monotonic()-t0)
    (OUT/f'higher_M{M}_p{P}_{mode}.json').write_text(json.dumps(ans,indent=2)+'\n')
    print(json.dumps(ans),flush=True)

if __name__=='__main__':main()
