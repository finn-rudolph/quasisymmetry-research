"""Five-dimensional sections with t and cd fixed, both position coordinates retained."""
import argparse
from hashlib import sha256
from collections import defaultdict
from math import comb
from itertools import combinations
from random import Random
from unittest.mock import patch
import sys
from flint import nmod_mpoly_ctx
from line_ideal import make,HERE
from qslib import msolve
sys.path.insert(0,str(HERE.parent/'X64'/'lane'))
import r4_mod
from torus_r4 import make_system


def balance(f,ctx,p,S):
    # Use the invertible monomial c^(-s) that minimizes ordinary degree.
    up=max(sum(e[:4])+e[4] for e,_ in f.terms())
    down=max(sum(e[:4])-e[4] for e,_ in f.terms())
    shift=(up-down)//2
    result={}
    for (a,u,v,j,y),v0 in f.terms():
        n=y-shift
        key=(a,max(n,0),max(-n,0),u,v,j)
        assert key not in result
        result[key]=int(v0)*pow(S,min(n,0),p)%p
    return ctx.from_dict(result),shift


def coordinate_tower(model,t,c0,top,i,ctx):
    # X64 differentiates in all nine Bishop coordinates before either position is fixed.
    p=model.p
    mono=nmod_mpoly_ctx.get(('a','u','v','e','y'),modulus=p)
    num,den=model.num0,model.den0
    for k in range(1,top+1):
        num,den=model.prolong(num,den)
        collected=defaultdict(int)
        for (K,Kb,a,b,q,qb,u,v,j),co in num.terms():
            # Q0=t*c0, Qb0=y/t, J=c0*y*e/i and gb0=(a+t)/t.
            factor=int(co)*pow(t,q+u-qb-v-Kb-b,p)*pow(c0,q+u+j,p)*pow(i,-j,p)%p
            for h in range(b+1):
                collected[a+b-h,u,v,j,qb+v+j]+=factor*comb(b,h)*pow(t,h,p)
        core=mono.from_dict({ex:z%p for ex,z in collected.items() if z%p})
        f,shift=balance(core,ctx,p,1)
        print('coordinate tower',k,'degree',f.total_degree(),'terms',len(f),'shift',shift,flush=True)
        yield f


def proportional(f,g,S,p):
    # Compare as explicit Laurent polynomials modulo c*d=S, up to a Laurent unit.
    def normalized(row):
        dic=defaultdict(int)
        for (a,i,j,u,v,e),co in row.terms():
            dic[a,u,v,e,i-j]+=int(co)*pow(S,j,p)
        dic={k:v%p for k,v in dic.items() if v%p}
        shift=min(k[-1] for k in dic)
        value=pow(dic[min(dic)],-1,p)
        return {(*k[:4],k[-1]-shift):v*value%p for k,v in dic.items()}
    assert normalized(f)==normalized(g)
    print('independent D Xi polynomial identity verified up to a nonzero Laurent unit',flush=True)


def calculate(p,mode,top,seconds,mem,with_guard,threads,section,fix_a,exact,weight,balanced_guard=False):
    rng=Random(78361)
    lower=tuple(rng.randrange(1,65000) for _ in range(7))
    lower=(lower[0],lower[1],lower[2],0,lower[4],0,lower[6])  # referee: stellarator-symmetric constants omega_G=l_FG=0
    anchor=tuple(rng.randrange(1,65000) for _ in range(3))
    t,c0,d0=anchor
    S=c0*d0%p if section=='product' else 1
    print('prime',p,'lower',lower,'anchor',anchor,'t',t%p,'S',S,'delta 1',flush=True)
    mode6=mode in ('six','full','hybrid','five')
    names=('a','c','d','u','v','e') if section=='product' else ('a','y','iy','u','v','e')
    ctx=nmod_mpoly_ctx.get(names,modulus=p);a,c,d,u,v,e=ctx.gens()
    eq={'cd':c*d-S}
    if mode6:
        _,rows,guard,_=make(p,section,79231,mode!='five',mode!='five',lower,anchor,need_h5=mode=='full')
        six=('X','U','V','L')+(('Psi','Nu','Nv') if mode!='five' else ())+(('Dh5',) if mode=='full' else ())
        for k in six:
            eq[k],shift=balance(rows[k],ctx,p,S)
            # Pointwise replay of the homogeneous chart conversion.
            for cc in (3,17):
                vals=(37,cc,S*pow(cc,-1,p)%p,43,47,53)
                assert int(eq[k](*vals))*pow(cc,shift,p)%p==int(rows[k](37,43,47,53,cc))
            print('row',k,'terms',len(eq[k]),'degree',eq[k].total_degree(),'shift',shift,flush=True)
    if top:
        i=r4_mod.settings(p,64,False)[0]
        params=dict(zip(r4_mod.PARAM,lower))
        # Supply the same rational lower tuple and delta to both independent generators.
        with patch.object(r4_mod,'settings',return_value=(i,params,1)):
            model=r4_mod.Model(p,mode='raw')
        orig,polys=make_system(model,t,S,top,1,True,False,'acduvj') if section=='product' else (list('acduvj'),[])
        assert orig==list('acduvj')
        # X64 uses j=J/(cd). X78 uses e=iJ/(cd).
        tower=(ctx.from_dict({ex:int(co)*pow(i,-ex[-1],p)%p for ex,co in f.terms()}) for f in polys[1:]) if section=='product' else coordinate_tower(model,t,c0,top,i,ctx)
        for k,ff in enumerate(tower,1):
            if k==1 and mode6:proportional(ff,eq['X'],S,p)
            else:eq['Xi'+str(k)]=ff
    ga=lower[0]-a**2-2*t*(c if section=='product' else c0)
    gb=lower[0]-(a+t)**2+2*t*(d if section=='product' else c)
    guard=ga*gb
    label=''
    if fix_a:
        a0=rng.randrange(1,65000)
        names=names[1:]
        small=nmod_mpoly_ctx.get(names,modulus=p)
        env=[small.constant(a0),*small.gens()]
        eq={k:f.compose(*env,ctx=small) for k,f in eq.items()}
        guard=guard.compose(*env,ctx=small)
        label=f'_a{a0}'
        print('four-dimensional mixed section, fixed a=',a0,flush=True)
    if balanced_guard:
        from torus_guard import balanced
        assert not fix_a and with_guard
        newctx,eq=balanced(eq,guard,S,weight)
        names=newctx.names();label+='_balanced'
    guard_label=str(int(with_guard))+(f'w{weight}' if with_guard and weight!=1 else '')
    path=HERE/'scratch'/f'torus_sym_{section}_{p}_{mode}{top}{label}_guard{guard_label}.in'
    msolve.write_input(path,list(eq.values()),p,variables=names,guards=[guard] if with_guard and not balanced_guard else [],guard_weight=weight)
    print('input',path.name,sha256(path.read_bytes()).hexdigest(),flush=True)
    if seconds:
        dest=path.with_suffix('.exact.out' if exact else '.out')
        res=msolve.run_msolve(path,dest,timeout=seconds,max_rss_gb=mem,threads=threads,mode='g1',linalg=2 if exact else 44,verbose=2,log_path=path.with_suffix('.log'))
        print(res.summary(),flush=True)
        if not res.answer.ok:
            print('no finished basis',flush=True)
            return 'crash' if 'SIGSEGV' in res.summary() else 'unfinished'
        if res.answer.is_unit:
            print('sampled section empty; dimension -1',flush=True)
            return 'unit'
        elif exact:
            variables=res.answer.variables
            support=[{i for i,k in enumerate(next(iter(msolve.parse_polynomial(lm,variables)))) if k} for lm in res.answer.leading_monomials()]
            height=next(j for j in range(len(variables)+1) if any(all(set(v)&w for w in support) for v in combinations(range(len(variables)),j)))
            dim=len(variables)-height
            length='infinite'
            if dim==0:
                length=res.answer.vdim()
                if with_guard:
                    assert length%weight==0
                    length//=weight
            print('section dimension',dim,'vector-space length',length,flush=True)
            return 'exact'
        else:
            print('nonunit indicated; exact rerun required before interpreting its dimension',flush=True)
            return 'nonunit'

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('prime',type=int)
    ap.add_argument('mode',choices=('tower','six','full','five','hybrid'));ap.add_argument('--top',type=int,default=0)
    ap.add_argument('--seconds',type=int,default=105);ap.add_argument('--memory',type=float,default=2)
    ap.add_argument('--guard',action='store_true');ap.add_argument('--threads',type=int,default=4)
    ap.add_argument('--section',choices=['product','coordinate'],default='product')
    ap.add_argument('--fix-a',action='store_true');ap.add_argument('--exact',action='store_true')
    ap.add_argument('--weight',type=int,default=1)
    ap.add_argument('--balanced-guard',action='store_true')
    args=ap.parse_args();calculate(args.prime,args.mode,args.top,args.seconds,args.memory,args.guard,args.threads,args.section,args.fix_a,args.exact,args.weight,args.balanced_guard)
