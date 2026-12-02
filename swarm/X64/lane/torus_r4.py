"""Slice by t=1/(K Kb) and S=Q Qb after differentiating; use c*d=S for the angle."""
import argparse
from collections import defaultdict
from pathlib import Path
import random
import subprocess
import tempfile
import time
from flint import nmod_mpoly_ctx
from r4_mod import Model, ROOT
from slice_r4 import resident_kib


def make_system(model,t,S,kmax,logarithmic,fixed_delta,include_w_guard,order):
    # Section K=1, Kb=1/t; Q=t*c, Qb=d/t, Q1=u*(t*c)^m, Qb1=v*(d/t)^m, J=S*j.
    # Independent dimension 5 or 6; cd=S is an equation for the redundant angle variable.
    p=model.p
    names = list('acduvj' if fixed_delta else 'abcduvj')
    if include_w_guard and not fixed_delta:
        names.append('z')
    if order:
        assert set(names)==set(order)
        names=list(order)
    ctx=nmod_mpoly_ctx.get(tuple(names),modulus=p)
    g=dict(zip(names,ctx.gens()))
    polys=[g['c']*g['d']-S]
    if include_w_guard and not fixed_delta:
        polys.append((g['b']-g['a'])*g['z']-1)
    num,den=model.num0,model.den0
    for k in range(1,kmax+1):
        num,den=model.prolong(num,den)
        assert den[4]==den[5]
        terms=defaultdict(int)
        for (K,Kb,a,b,c,d,u,v,j),coeff in num.terms():
            c += logarithmic*u
            d += logarithmic*v
            scale = pow(t,c-d-Kb-b,p)
            lo=min(c,d)
            scale=scale*pow(S,lo+j,p)%p
            c-=lo
            d-=lo
            # Write both formal conjugates in the actual section, optionally fixing b-a=delta*t.
            base={'a':a,'b':b,'c':c,'d':d,'u':u,'v':v,'j':j,'z':0}
            coeff=int(coeff)*scale%p
            if fixed_delta:
                from math import comb
                for n in range(b+1):
                    base['a']=a+b-n
                    terms[tuple(base[name] for name in names)]+=coeff*comb(b,n)*pow(model.delta*t,n,p)
            else:
                terms[tuple(base[name] for name in names)]+=coeff
        f=ctx.from_dict({e:x%p for e,x in terms.items() if x%p})
        print('k',k,'terms',len(f),'degree',f.total_degree(),'multidegree',f.degrees(),flush=True)
        polys.append(f)
    return names,polys


def solve(names,ps,p,threads,seconds,mib,la=2,algorithm='f4'):
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        tmp=Path(tmp)
        src,out,progress=(tmp/f for f in ('input','output','progress'))
        if algorithm=='f4':
            src.write_text(','.join(names)+'\n'+str(p)+'\n'+',\n'.join(str(f).replace(' ','') for f in ps)+'\n')
            cmd=['stdbuf','-oL','/usr/bin/msolve','-f',str(src),'-o',str(out),'-g','1','-r','0',
                 '-v','2','-l',str(la),'-t',str(threads)]
        else:
            lines=['ring R=%d,(%s),dp;'%(p,','.join(names))]+['poly f%d='%i+str(f).replace(' + ','\n+')+';' for i,f in enumerate(ps)]
            lines+=['ideal H='+','.join('f%d'%i for i in range(len(ps)))+';',
                    'print("INPUT_READY");','ideal G=slimgb(H);','dim(G);','vdim(G);','quit;']
            src.write_text('\n'.join(lines))
            cmd=['/usr/bin/Singular','-q',str(src)]
        with progress.open('w') as log:
            start=time.monotonic()
            proc=subprocess.Popen(cmd,stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,cwd=tmp)
            peak=0
            limit=None
            while proc.poll() is None:
                rss=resident_kib(proc.pid)
                peak=max(peak,rss)
                if rss>mib*1024:
                    limit='RSS cutoff'
                elif time.monotonic()-start>seconds:
                    limit='timeout'
                if limit:
                    proc.kill()
                    proc.wait()
                    break
                time.sleep(.04)
        print('status',proc.returncode,limit,'wall',round(time.monotonic()-start,2),'sampled peak KiB',peak)
        print('progress tail',progress.read_text(errors='replace')[-3100:])
        if out.exists() and not limit:
            result=out.read_text()
            print('output',result[:1500])
            return proc.returncode==0 and result.rstrip().endswith('[1]:')
        return False


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--seed',type=int,default=64)
    ap.add_argument('--slice-seed',type=int,default=401)
    ap.add_argument('--k',type=int,default=7)
    ap.add_argument('--fixed-delta',action='store_true')
    ap.add_argument('--w-guard',action='store_true')
    ap.add_argument('--log-power',type=int,default=1)
    ap.add_argument('--order')
    ap.add_argument('--threads',type=int,default=1)
    ap.add_argument('--mib',type=int,default=1150)
    ap.add_argument('--seconds',type=int,default=180)
    ap.add_argument('--la',type=int,default=2)
    ap.add_argument('--algorithm',choices=('f4','singular','build'),default='f4')
    ap.add_argument('--killing',action='store_true')
    ap.add_argument('--require-unit',action='store_true')
    args=ap.parse_args()
    m=Model(args.prime,args.seed,args.killing,mode='raw')
    rng=random.Random(args.slice_seed)
    t,S=([1,pow(20,-1,m.p)] if args.killing else [rng.randrange(1,m.p) for _ in range(2)])
    print('p,params,t,S,delta(if fixed)',m.p,m.params,t,S,m.delta,flush=True)
    names,ps=make_system(m,t,S,args.k,args.log_power,args.fixed_delta,args.w_guard,args.order)
    if args.killing:
        pt=m.killing_point()
        pos={'a':pt[2],'b':pt[3],'c':pt[4],'d':pt[5],'u':pt[6]*pow(pt[4],-args.log_power,m.p)%m.p,
             'v':pt[7]*pow(pt[5],-args.log_power,m.p)%m.p,'j':0,'z':pow(pt[3]-pt[2],-1,m.p)}
        assert all(f(*[pos[s] for s in names])==0 for f in ps)
    if args.algorithm!='build':
        unit=solve(names,ps,m.p,args.threads,args.seconds,args.mib,args.la,args.algorithm)
        if args.require_unit:
            assert unit


if __name__=='__main__':
    main()
