"""Compute the entire equilibrium fibre at fixed delta and constants, and test its first seven Lie gradients."""
import argparse
import subprocess
import tempfile
from pathlib import Path
from flint import nmod_mpoly_ctx
from r4_mod import Model,ROOT


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--prime',type=int,default=65537)
    parser.add_argument('--seed',type=int,default=64)
    parser.add_argument('--killing',action='store_true')
    args = parser.parse_args()
    model = Model(args.prime,args.seed,args.killing)
    p,delta,h = model.p,model.delta,model.params['hF']
    biring = nmod_mpoly_ctx.get(('a','t'),modulus=p)
    a,t=biring.gens()
    C = h-a*a
    D = (a+delta*t)**2-h
    cn = C*pow(2*delta,-1,p)
    dn = D*pow(2*delta,-1,p)
    un = 2*(a*t-2*cn)
    vals=[t,a,cn,dn,un,-un,biring.constant(0)]
    powers = {}
    def pullback(poly, denominator):
        # t^denominator times substitution (t,a,cn/t,dn/t,un/t,-un/t,0).
        tot=biring.constant(0)
        for e,coeff in poly.terms():
            if e[6]:
                continue
            shift=denominator-sum(e[2:6])
            assert shift>=0
            exp=(e[0]+shift,*e[1:])
            term=biring.constant(int(coeff))
            for idx,ex in enumerate(exp):
                if ex:
                    if (idx,ex) not in powers:
                        powers[idx,ex] = vals[idx]**ex
                    term *= powers[idx,ex]
            tot.iadd(term)
        return tot
    def common_denom(polys):
        return max((sum(e[2:6]) for f in polys for e,_ in f.terms() if not e[6]),default=0)
    def remove_units(f):
        for unit in (t,C,D):
            while f:
                q,r=divmod(f,unit)
                if r:
                    break
                f=q
        return f
    field=model.field
    n=common_denom(field)
    rhs=[pullback(f,n) for f in field]
    assert all(not f for f in rhs[:4]) and rhs[4]==rhs[5]
    eq1,eq2 = remove_units(rhs[4]),remove_units(rhs[6])
    # dXi, multiplied by den0*t*c*d. The extra product makes every entry polynomial.
    gen=model.ctx.gens()
    mult=gen[0]*gen[2]*gen[3]
    gradient=[model.num0.derivative(j)*mult -
              (model.den0[j]*model.num0*(mult//gen[j]) if model.den0[j] else 0) for j in range(7)]
    jac=[f.derivative(j) for f in field for j in range(7)]
    ngal,njac=common_denom(gradient),common_denom(jac)
    gradient=[pullback(f,ngal) for f in gradient]
    jac=[pullback(f,njac) for f in jac]
    guard=t*C*D
    print('p,i,params,delta',p,model.i,model.params,delta)
    print('equilibrium equations: degree/terms',[(f.total_degree(),len(f)) for f in (eq1,eq2)])
    script=[
        f'ring R={p},(a,t,z),dp;',
        'ideal E='+','.join(str(f) for f in (eq1,eq2))+', z*('+str(guard)+')-1;',
        'option(redSB); ideal G=std(E);',
        'print("EQ_DIM="+string(dim(G))); print("EQ_LENGTH="+string(vdim(G)));',
        'matrix A[7][7]='+','.join(str(f) for f in jac)+';',
        'matrix row[1][7]='+','.join(str(f) for f in gradient)+';',
        'A=reduce(A,G); row=reduce(row,G); matrix B[7][7]; int i,j;',
        'for(i=1;i<=7;i++){row=reduce(row*A,G);for(j=1;j<=7;j++){B[i,j]=row[1,j];}}',
        # Compute the determinant in the finite algebra, reducing between
        # operations; the Leibniz expansion by row subsets avoids division.
        'list minors=1;',
        'int mask,r,bit,bits,co,prev,sgn; poly acc;',
        'for(mask=1;mask<128;mask++){bits=mask;r=0;'
        'while(bits>0){r=r+(bits%2);bits=bits div 2;}'
        'bits=mask;bit=1;co=1;sgn=(-1)^(r+1);acc=0;'
        'while(bits>0){if(bits%2){prev=mask-bit;acc=acc+sgn*minors[prev+1]*B[r,co];sgn=-sgn;}'
        'bits=bits div 2;bit=2*bit;co=co+1;}minors[mask+1]=reduce(acc,G);}',
        'ideal S=G,minors[128]; ideal H=std(S);',
        'print("SING_DIM="+string(dim(H))); print("SING_LENGTH="+string(vdim(H)));',
        'quit;']
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        src=Path(tmp)/'equilibrium.sing'
        src.write_text('\n'.join(script)+'\n')
        run=subprocess.run(['/usr/bin/Singular','-q',str(src)],capture_output=True,text=True,timeout=90)
        print(run.stdout,run.stderr,sep='')
        assert run.returncode==0 and '?' not in run.stdout and 'SING_DIM=' in run.stdout
        if (p,args.seed,args.killing)==(65537,64,False):
            assert all(s in run.stdout.splitlines() for s in (
                'EQ_DIM=0','EQ_LENGTH=12','SING_DIM=-1','SING_LENGTH=0'))


if __name__=='__main__':
    main()
