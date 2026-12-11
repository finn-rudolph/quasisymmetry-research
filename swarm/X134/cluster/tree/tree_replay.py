"""Produce exact intermediate states of the frozen branch certificate interpreter."""
import ast
import re
import sys
from dataclasses import dataclass
from pathlib import Path
import shutil

repo = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(repo / 'lean/gen'))
from series_replay import DATA, TERM, Writer


@dataclass(frozen=True)
class State:
    arity: int
    eqs: tuple
    hyps: tuple


class BranchTree:
    def __init__(self, base):
        self.mod=base+'Tree'
        self.base=base
        self.names={}; self.values={}; self.generated={}; self.nodestates={}; self.nodes={}; self.steps={}; self.children={}
        parts=sorted(DATA.glob(self.mod+'Part*.lean'),key=lambda p:int(p.stem.split('Part')[-1]))
        root=(DATA/(self.mod+'.lean')).read_text();ns='QS.Cert.Data.'+self.mod+'.'
        texts=[p.read_text() for p in parts]+[root]
        for text in texts:
            self.load_polys(text,ns)
            self.nodes.update({int(i):s for i,s in re.findall(r'^def node(\d+) : Branch.Tree := (.+)$',text,re.M)})
        c=root[root.index('def cert : Branch.Certificate where'):]; eqs=[]
        for mod in re.findall(r'\(QS.Cert.Data.(\w+).cert.expected.map Place.Poly.num\)',c):
            s=(DATA/(mod+'.lean')).read_text(); modns='QS.Cert.Data.'+mod+'.'; self.load_polys(s,modns)
            line=re.search(r'^def cert : SeriesCert := (.+)$',s,re.M)[1]
            for v in re.findall(r'coeff\d+',line):eqs.append(self.values[modns+v+'Num'])
        self.root=int(re.search(r'^  tree := node(\d+)',c,re.M)[1]);arity=int(re.search(r'arity := (\d+)',c)[1]); hyps=re.search(r'nonzero := \[([^\]]*)\]',c)[1]
        start=State(arity+len(re.findall(r'p\d+',hyps)),tuple(eqs),tuple((self.p(v),arity+i) for i,v in enumerate(re.findall(r'p\d+',hyps))))
        self.walk(self.root,start)
        assert len(self.nodes)==len(self.nodestates)

    def load_polys(self,text,ns):
        for m in re.finditer(r'^def (\w+) : CPoly :=\s*(.*?)(?=^def |^end\b|\Z)',text,re.M|re.S):
            name,rhs=m.groups()
            ts=tuple((int(c) if t=='ofNat' else -1-int(c),int(k)) for t,c,k in TERM.findall(rhs))
            if not ts and 'flatten' in rhs:
                ts=tuple(t for n in re.findall(r'\b\w+\b',rhs) if ns+n in self.values for t in self.values[ns+n])
            self.values[ns+name]=ts
            if re.fullmatch(r'(p\d+|coeff\d+Num)',name):self.names.setdefault(ts,ns+name)

    def p(self,name):return self.values['QS.Cert.Data.'+self.mod+'.'+name]

    def ref(self,value):
        if value not in self.names:
            name='extra'+str(len(self.generated)); self.generated[name]=value;self.names[value]=name
        return self.names[value]

    def mul(self,p,q):
        v={}
        for a,m in p:
            for b,n in q:v[m+n]=v.get(m+n,0)+a*b
        return tuple((c,m) for m,c in sorted(v.items()) if c)

    def pivot(self,j,D,b,poly):
        u=256**j;d=max((m//u%256 for _,m in poly),default=0)
        if not d:return poly
        bp=[((1,0),)];dp=bp.copy()
        for _ in range(d):bp.append(self.mul(bp[-1],b));dp.append(self.mul(dp[-1],D))
        fs=[self.mul(bp[k],dp[d-k]) for k in range(d+1)]; acc={}
        for c,m in poly:
            k=m//u%256; rest=m-k*u
            for a,n in fs[k]:acc[rest+n]=acc.get(rest+n,0)+a*c
        return tuple((v,n) for n,v in sorted(acc.items()) if v)

    def unit(self,st,coef,ps):
        D=((int(coef),0),)
        for i,e in ast.literal_eval(ps):
            for _ in range(e):D=self.mul(D,st.hyps[i][0])
        return D

    def walk(self,n,st):
        assert n not in self.nodestates;self.nodestates[n]=st
        for v in st.eqs:self.ref(v)
        for v,_ in st.hyps:self.ref(v)
        src=self.nodes[n]; children=[]
        def descend(child,s):
            children.append(child);self.walk(child,s)
        if src.startswith('.step '):
            op,args,child=re.fullmatch(r'\.step \(\.(\w+) (.*)\) node(\d+)',src).groups()
            es=list(st.eqs);hs=list(st.hyps);arity=st.arity
            if op=='keep':es=[es[i] for i in ast.literal_eval(args)]
            elif op=='divide':
                i,_,_,_,q=re.fullmatch(r'(\d+) (\d+) ⟨(-?\d+), (\[.*\])⟩ (p\d+)',args).groups();es[int(i)]=self.p(q)
            elif op=='reduce':
                i,j,s,q,r=args.split();es[int(i)]=self.p(r)
            elif op=='lincomb':es.append(self.p(args.split()[1]))
            elif op=='pivot':
                i,j,s,d,ps,b=re.fullmatch(r'(\d+) (\d+) (\d+) ⟨(-?\d+), (\[.*\])⟩ (p\d+)',args).groups()
                j=int(j);D=self.unit(st,d,ps);b=self.p(b);es.pop(int(i));es=[self.pivot(j,D,b,p) for p in es]
                nh=[]
                for h,inv in hs:
                    changed=any((m>>(8*j))%256 for _,m in h)
                    nh.append((self.pivot(j,D,b,h),arity if changed else inv));arity+=int(changed)
                hs=nh
            else: raise ValueError(op)
            self.steps[n]=(op,args);descend(int(child),State(arity,tuple(es),tuple(hs)))
        elif src.startswith('.zeroNonzero '):
            _,p,l,r=src.split();h=self.p(p)
            descend(int(l[4:]),State(st.arity,st.eqs+(h,),st.hyps));descend(int(r[4:]),State(st.arity+1,st.eqs,st.hyps+((h,st.arity),)))
        elif src.startswith('.factors '):
            fs,others=re.search(r'\[(.*?)\] \[(.*?)\]$',src).groups()
            for p,other in zip(re.findall(r'p\d+',fs),re.findall(r'node(\d+)',others),strict=True):descend(int(other),State(st.arity,st.eqs+(self.p(p),),st.hyps))
        else:assert src.startswith(('.unit ','.target ')),src
        self.children[n]=children

def packed_poly(poly):
    sys.set_int_max_str_digits(0)
    blocks=[]
    for i in range(0,len(poly),16):
        ts=poly[i:i+16]
        pairs=[(2*c if c>=0 else -2*c-1,m) for c,m in ts]
        w=max(1,max(c.bit_length() for c,_ in pairs)); k=max(1,max(m.bit_length() for _,m in pairs))
        n=0
        for c,m in reversed(pairs):n=(((n<<k)|m)<<w)|c
        salted=(n<<64)|(n%18446744073709551557)|1
        blocks.append(f'({len(ts)}, {k}, {w}, nat_lit {salted})')
    return '(['+', '.join(blocks)+'] : List QS.Cert.Place.SeriesWitness.Block).flatMap QS.Cert.Place.SeriesWideWitness.unpackBlock'


def ls(xs):return '['+', '.join(xs)+']'


def forall2(proofs):
    s='List.Forall₂.nil'
    for p in reversed(list(proofs)):s='(List.Forall₂.cons '+p+' '+s+')'
    return s


def emit(tree,w):
    root=tree.mod+'Replay'; ns='QS.Cert.Data.'+root; pn='QS.Cert.'+root
    frozen='QS.Cert.Data.'+tree.mod
    opens='QS.Cert QS.Cert.Branch QS.Cert.Branch.Replay '+frozen+' '+ns
    simpleopens='QS.Cert QS.Cert.Branch'
    extra=[]; pivots={}
    for n,(op,args) in tree.steps.items():
        if op=='pivot':
            st=tree.nodestates[n];i,j,m,d,ps,b=re.fullmatch(r'(\d+) (\d+) (\d+) ⟨(-?\d+), (\[.*\])⟩ (p\d+)',args).groups()
            D=tree.unit(st,d,ps);tree.ref(D);pivots[n]=(int(i),int(j),m,'⟨'+d+', '+ps+'⟩',b,D)
    buf=[];size=0
    def flush():
        if not buf:return
        mod=root+'Polys'+str(len(extra));extra.append(mod)
        w.write('Data',mod,['QS.Lib.CertSeriesWideWitness'],buf,ns=ns,opens=simpleopens)
    for name,value in tree.generated.items():
        s='def '+name+' : CPoly := '+packed_poly(value)
        if size+len(s)>240000:flush();buf=[];size=0
        buf.append(s);size+=len(s)
    flush()
    def ref(v):return tree.names[v]
    states={};sm=[];num=32
    for n,st in sorted(tree.nodestates.items()):
        states[n]=f's{n}'
        sm.append(f'def s{n} : State := ⟨{st.arity}, '+ls(ref(v) for v in st.eqs)+', '+ls('('+ref(v)+', '+str(i)+')' for v,i in st.hyps)+', none⟩')
        if len(sm)==num or n==tree.root:
            w.write('Data',root+'States'+str(n//num),['QS.Lib.CertBranchReplay','QS.Data.'+tree.mod,*['QS.Data.'+m for m in extra]],sm,ns=ns,opens=simpleopens);sm=[]
    mods=[];assembly=['noncomputable section','set_option maxRecDepth 32000','set_option Elab.async false'];group=8
    for lo in range(0,len(states),group):
        mod=root+'Links'+str(len(mods));mods.append(mod);smdeps=set();decls=['noncomputable section','set_option maxRecDepth 32000','set_option Elab.async false'];
        for n in range(lo,min(len(states),lo+group)):
            s=states[n]; src=tree.nodes[n];kids=tree.children[n]
            smdeps.update(x//num for x in [n,*kids]); name='link'+str(n)
            if n in tree.steps:
                op,args=tree.steps[n]; child=kids[0];t=states[child];expr='(.'+op+' '+args+')'
                goal=f'theorem {name} : applyStep {s} {expr} = some {t} :=\n  '
                if op=='pivot':
                    i,j,m,d,b,D=pivots[n];st=tree.nodestates[n];end=tree.nodestates[child];f=ref(st.eqs[i]);dr=ref(D); cells=[]
                    before=st.eqs[:i]+st.eqs[i+1:]
                    assert len(before)==len(end.eqs)
                    for e,(a,z) in enumerate(zip(before,end.eqs)):
                        p=f'p{n}e{e}';cells.append(p)
                        typ=f'private theorem {p} : pivotForm {j} {dr} {b} {ref(a)} = some {ref(z)} :=\n  '
                        if all((k>>(8*j))%256==0 for _,k in a):
                            assert a==z
                            value='unchanged _ _ _ _ (by decide +kernel)'
                        else:
                            value='beq_iff_eq.mp (by decide +kernel)'
                        if value.startswith('beq_iff_eq'):
                            typ='-- Bound the kernel replay of this individual substituted polynomial.\nset_option maxHeartbeats 3200000 in\n'+typ
                        decls.append(typ+value)
                    doc=(f'pivot {s} {i} {j} {m} {d} {b} {f} {dr} {t}.eqs {t}.hyps {t}.arity\n'
                         f'    rfl (by decide +kernel) (by decide +kernel)\n'
                         f'    (collectEq _ _ _ '+forall2(cells)+') (by decide +kernel) rfl')
                elif op in ('divide','reduce','lincomb'):
                    doc=f'QS.Cert.Branch.Replay.{op} {s} {args} (by decide +kernel)'
                else:
                    assert op == 'keep'
                    doc='rfl'
                decls.append('-- Each transition checks its exact sparse product in isolation.\nset_option maxHeartbeats 3200000 in\n'+goal+doc)
                proof=f'step {s} {t} {expr} node{child} {name} q{child}'
            elif src.startswith('.zeroNonzero '):
                _,p,l,r=src.split();a,b=kids
                decls.append(f'theorem {name} : (inScope {s}.arity {p} && !isNil {p}) = true := by decide +kernel')
                proof=f'zeroNonzero {s} {p} {l} {r} {name} q{a} q{b}'
            elif src.startswith('.factors '):
                i,m,c,fs=re.match(r'\.factors (\d+) (\d+) (\(?-?\d+\)?) (\[.*?\]) ',src).groups()
                decls.append(f'theorem {name} : checkFactors {s} {i} {m} {c} {fs} = true := by decide +kernel')
                proof=f'factors {s} {i} {m} {c} {fs} '+ls('node'+str(i) for i in kids)+' '+name+' '+forall2('q'+str(i) for i in kids)
            else:
                decls.append(f'-- The terminal cofactor identity is checked in its explicit state.\nset_option maxHeartbeats 3200000 in\ntheorem {name} : checkTree node{n} {s} = true := by decide +kernel')
                proof=name
            assembly.append(f'private theorem q{n} : checkTree node{n} {s} = true :=\n  '+proof)
        w.write('Proofs',mod,['QS.Data.'+root+'States'+str(i) for i in sorted(smdeps)],decls+['end'],ns=pn,opens=opens)
    assembly+= [f'theorem accepted : check {frozen}.cert = true :=\n  accept {frozen}.cert s{tree.root} (by decide +kernel) rfl q{tree.root}','end']
    w.write('Proofs',root,['QS.Proofs.'+m for m in mods],assembly,ns=pn,opens=opens)

if __name__ == '__main__':
    # Run only in an independent cluster worktree for this experiment. The
    # original public proof wrappers remain available to the direct-timing job.
    library = Path(__file__).with_name('CertBranchReplay.lean')
    shutil.copyfile(library, repo / 'lean/QS/Lib' / library.name)
    w = Writer('tree_replay')
    for base in sys.argv[1:] or ['M155Alt1R43SqrtFinite', 'M155Alt3Finite']:
        assert base in ('M155Alt1R43SqrtFinite', 'M155Alt3Finite')
        tree = BranchTree(base)
        emit(tree, w)
        print(f'{base}: {len(tree.nodes)} states; {len(tree.generated)} proposed polynomials', flush=True)
