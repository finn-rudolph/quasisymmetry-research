"""Test a coordinate slice after exact differentiation. All Singular processes are bounded."""
import argparse
import os
import random
import re
import resource
import subprocess
import tempfile
import time
from pathlib import Path
from flint import nmod_mpoly_ctx
from r4_mod import Model, QUOT, ROOT


def build_slice(model, free, point, orders):
    p = model.p
    fixed = {n: point[i] for i,n in enumerate(model.names) if n not in free}
    inverted = ('t','c','d') if model.names == QUOT else ('K0','Kb0','Q0','Qb0')
    assert all(fixed.get(s,1) != 0 for s in inverted)
    ring = nmod_mpoly_ctx.get(tuple(free),modulus=p)
    guard = ring.constant(1)
    for n in inverted:
        if n in free:
            guard *= ring.gen(free.index(n))
    equations = {}
    num,den = model.num0,model.den0
    for k in range(1,max(orders)+1):
        num,den = model.prolong(num,den)
        if k not in orders:
            continue
        f = num.subs(fixed).project_to_context(ring)
        if f:
            monomial = f.term_content()
            exps = monomial.degrees()
            # Strip only factors invertible in the chosen localization.
            removable = tuple(e if s in inverted else 0 for s,e in zip(free,exps))
            f = f // ring.term(exp_vec=removable)
        equations[k] = f
    return fixed,guard,equations


def singular_run(p, free, guard, polys, algorithm, seconds, mib, protocol=False):
    names = list(free)
    if not guard.is_one():
        names.append('z')
    lines = ['ring R=%d,(%s),dp;'%(p,','.join(names)),'option(redTail);']
    if protocol:
        lines.append('option(prot);')
    # Keep the long inputs out of the Singular line reader.
    for k,f in enumerate(polys,1):
        lines.append(f'poly f{k}=\n' + str(f).replace(' + ', '\n+')+';')
    labels = [f'f{i+1}' for i in range(len(polys))]
    if not guard.is_one():
        labels.append('z*('+str(guard)+')-1')
    lines += ['ideal H='+','.join(labels)+';', 'print("INPUT_READY");',
              'ideal G='+algorithm+'(H);','print("DIM="+string(dim(G)));',
              'print("VDIM="+string(vdim(G)));','quit;']
    start = time.monotonic()
    with tempfile.TemporaryDirectory(dir=ROOT) as work:
        source = Path(work)/'test.sing'
        source.write_text('\n'.join(lines)+'\n')
        with (Path(work)/'stdout').open('w+') as output:
            proc = subprocess.Popen(['/usr/bin/Singular','-q',str(source)],stdout=output,
                                    stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
            answer = None
            peak = 0
            # Singular reserves a large virtual arena at startup. Bound resident
            # memory, the resource specified in the brief.
            while proc.poll() is None:
                rss = resident_kib(proc.pid)
                peak = max(peak,rss)
                if rss > mib*1024:
                    answer = 'RSS cutoff'
                elif time.monotonic()-start > seconds:
                    answer = 'timeout'
                if answer:
                    proc.kill()
                    proc.wait()
                    break
                time.sleep(0.04)
            output.seek(0)
            out = output.read()
            if answer is None:
                d = re.search(r'^DIM=(-?\d+)$',out,re.M)
                v = re.search(r'^VDIM=(-?\d+)$',out,re.M)
                if proc.returncode == 0 and d and v and '?' not in out:
                    answer = f'dim={d[1]} vdim={v[1]}'
                else:
                    answer = f'failed rc={proc.returncode} '+out[-1000:].strip()
    return dict(answer=answer,parsed='INPUT_READY' in out,
                wall=round(time.monotonic()-start,3),sampled_KiB=peak,
                children_peak_KiB=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)


def resident_kib(pid):
    try:
        with open(f'/proc/{pid}/statm') as f:
            return int(f.read().split()[1])*(os.sysconf('SC_PAGE_SIZE')//1024)
    except FileNotFoundError:
        return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prime', type=int,default=65537)
    ap.add_argument('--seed', type=int,default=64)
    ap.add_argument('--slice-seed',type=int,default=401)
    ap.add_argument('--free', default='acduvj')
    ap.add_argument('--killing',action='store_true')
    ap.add_argument('--k', type=int,default=7)
    ap.add_argument('--control',action='store_true',help='also use one fewer equation')
    ap.add_argument('--lengths',help='expected quotient lengths in run order, with 0 for the unit ideal')
    ap.add_argument('--algorithm',choices=('std','slimgb'),default='slimgb')
    ap.add_argument('--seconds',type=int,default=180)
    ap.add_argument('--mib',type=int,default=950)
    args = ap.parse_args()
    m = Model(args.prime,args.seed,args.killing)
    rng = random.Random(args.slice_seed)
    pt = m.killing_point() if args.killing else [rng.randrange(1,m.p) for _ in QUOT]
    free = list(args.free)
    assert free and len(set(free))==len(free) and set(free)<=set(QUOT)
    idx = [QUOT.index(v) for v in free]
    fixed,guard,eqs = build_slice(m,free,pt,range(1,args.k+1))
    print('p,i,params,delta',m.p,m.i,m.params,m.delta,'free',free,'fixed',fixed,'guard',guard,flush=True)
    for k,f in eqs.items():
        if args.killing:
            assert f(*[pt[i] for i in idx])==0 and guard(*[pt[i] for i in idx])!=0
        print('k',k,'terms',len(f),'deg',f.total_degree(),'multideg',f.degrees(),flush=True)
    verdicts=[]
    for k in ([args.k-1,args.k] if args.control else [args.k]):
        print('running',args.algorithm,'k',k,'seconds',args.seconds,'MiB',args.mib,flush=True)
        result=singular_run(m.p,free,guard,list(eqs.values())[:k],args.algorithm,args.seconds,args.mib)
        print(result,flush=True)
        verdicts.append(result['answer'])
    if args.lengths:
        lengths=[int(s) for s in args.lengths.split(',')]
        assert verdicts==[f'dim=0 vdim={n}' if n else 'dim=-1 vdim=0' for n in lengths]


if __name__ == '__main__':
    main()
