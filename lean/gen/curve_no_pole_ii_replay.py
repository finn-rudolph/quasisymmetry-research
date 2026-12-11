"""Replay the finite M152 restricted alternative as individually checked ideal identities.

Run with swarm/sw run X136 lean/gen/curve_no_pole_ii_replay.py. The inputs are
the polynomial numerators of the accepted Laurent windows. Each transition has
an explicit cofactor for every premise, including the eliminated pivot itself.
"""
import ast
from dataclasses import dataclass
from functools import reduce
import hashlib
import json
import math
from pathlib import Path
import re

from flint import fmpq

import certfmt
from stored_closings import reader

LEAN = Path(__file__).resolve().parents[1]
ROOT = LEAN.parent
DATA = LEAN / "QS/Data"
PROOFS = LEAN / "QS/Proofs"
SOURCE = ROOT / "swarm/M152/cert/curve_ii_alt2.json"
SERIES = "M152CurveIiAlt2Series"
GEN = "lean/gen/curve_no_pole_ii_replay.py"
TERM = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")
PIN = {
    "swarm/M152/cert/curve_ii_alt2.json": "a481e622acef5c0a7d6ab152fdb40b608433b83902c9316f1882c0d285fc6821",
    "swarm/M152/check.py": "54e9d46d546f8056e4b7c3598640ebfd0ad8382e06b19dba28233274deb21016",
    "lean/QS/Data/M152CurveIiAlt2SeriesDa.lean": "f4bffad75f684dace45622fbe819c1c636194d173451a6b9274bd1a11a3974f5",
    "lean/QS/Data/M152CurveIiAlt2SeriesDv.lean": "e37279bb10d1e72b34370ca2e94c91158954c9a1cae774f5292c5e37bcd8a790",
    "lean/QS/Data/M152CurveIiAlt2SeriesDe.lean": "ebd43ae5d19888fafffa641795b8ee5c48cd0f400fd049d85e47e2744ad98c8c",
    "lean/QS/Data/M152CurveIiAlt2SeriesR0Xi.lean": "072f4b6b1770e0d7fc30337ea6954e3b4c4088ec93d883a12b11e84f3b7ba3c8",
    "lean/QS/Data/M152CurveIiAlt2SeriesR1W12.lean": "49cb551a29c52082124d2fb1b186fbb1ff857b5de42132a201d1612a8e81c9fe",
    "lean/QS/Data/M152CurveIiAlt2SeriesR2W21.lean": "fa13ea5cbc8611ea535e020a4a562ea43f7e6fd51a3cab8e03aa1abf89d1c528",
    "lean/QS/Data/M152CurveIiAlt2SeriesR5H22.lean": "50c1a094ff535bb82281b58660664f05b2946d5a72ec3d2d0a89469f1f7a0f03",
    "lean/QS/Data/M152CurveIiAlt2SeriesR7H40.lean": "646b1dc37b7d24114215c013f8d18ccd7492ec0cdd4b99f77c8fc3be7d13c27f",
}
RESULTANT_SHA = {
    "r0": "243ff19fb34ca9adf8a019ebbef036564e67670da88475a5a02bfda33b114435",
    "r1": "d6f44beabdcceea2a6172b19341702e7be9b453f2695ccb32827a292a8ea6ff2",
    "Y45": "6a4cb3d1c052134efa9e15115b92db5b56baf410489e81eb193014a7d263c95b",
    "RVY3P": "55662e15a332649aeed22727ae5beedae014d05394f8f30efb06d515efc9b8c4",
    "RVY34": "5978c7315408ebc439b5aa0d1a3f7ec328b21f75962d69a8ae699abe82872f86",
    "RVY45": "03ce52e2621e57f40440f919f46f0fbfa4be4f114d21017fa3ed3e0f8157beb8",
    "RVzY3P": "b6af76389e15b19a58a5f623f206cddea01210cd330dbc26ec72a6dbba2fc9a9",
    "RVzY34": "f8fa60ab420cf09c22943710855501ddf29a6176e77ae64d52a303e93aa90016",
    "RVzY45": "5ce3b3ada63c2bcce987533774133f52f9c850bcba0476f66173d1d0cd661164",
    "RUzY3P": "e3c7e57baa2316001825e4ff7fecbc6fbcae9ad369eba8afcc5204434f7e2682",
    "RUzY34": "ffbf5d31905dda2731c655807fbeabf94cd6634bf963d61175975aab0c61ce0b",
    "RUzY45": "ace44583b9eb6df3d394bf80886aa65f54261c98f7522bcedd2767f6fce588d7",
    "RUY3PY34": "7f6007b11dd572d6b67c3651263eb6d9c1620c120e1a0ad2492b420a2082dd00",
    "RUY3PY45": "49dee1408ef1f6e32d3c40b70f8226deede9446b731e9e574762f59ba13c4c2c",
}
NAMES = {"Da":"da", "Dv":"dv", "De":"de", "R0_Xi":"r0","R1_W12":"r1",
         "R2_W21":"r2","R5_H22":"r5","R7_H40":"r7"}


def signed(tag, c):
    return int(c) if tag == "ofNat" else -int(c)-1


def denominators(*polys):
    return math.lcm(*(int(c.q) for p in polys for _,c in p.terms()))


def primitive(f):
    if not f:
        return f, fmpq(1)
    d = denominators(f)
    g = math.gcd(*(abs(int((c*d).p)) for _,c in f.terms()))
    value = fmpq(g,d)
    return f/value, value


def packed(f):
    out=[]
    for e,c in f.terms():
        assert int(c.q)==1 and max(e)<256
        out.append((int(c.p),sum(int(a)<<(8*i) for i,a in enumerate(e))))
    return sorted(out,key=lambda t:t[1])


@dataclass(eq=False)
class Node:
    idx: int
    raw: object
    poly: object
    scale: object
    kind: str
    witness: object
    label: str


class Replay:
    def __init__(self):
        self.ck = reader(SOURCE)(SOURCE)
        self.ck.make_ring()
        self.ctx = self.ck.ctx
        self.gen = self.ck.gen
        self.vars = self.ck.vars
        self.steps = self.ck.cert["steps"]
        self.weights = next(st["weights"] for st in self.steps if st["op"]=="normalize")
        self.ws = [self.weights.get(n,0) for n in self.vars[:37]]
        self.nodes = []
        self.results = {}
        self.leaves = {}
        self.label = "root"

    def make(self,f,kind,witness):
        p,c = primitive(f)
        a = Node(len(self.nodes),f,p,c,kind,witness,self.label)
        self.nodes.append(a)
        return a

    def relation(self,out,factor,terms):
        # factor*out + sum cofactor*old = 0 over Q. The verifier checks
        # the exact Z identity on primitive integer representatives.
        node=self.make(out,'relation',None)
        q=[factor*node.scale]+[b*h.scale for b,h in terms]
        assert not (q[0]*node.poly + sum((b*h.poly for b,(_,h) in zip(q[1:],terms)),self.ctx.constant(0)))
        d=denominators(*q)
        g=math.gcd(*(abs(int((z*d).p)) for f in q for _,z in f.terms()))
        q=[f*fmpq(d,g) for f in q]
        node.witness=(q[0],[(b,h) for b,(_,h) in zip(q[1:],terms) if b])
        return node

    def root(self):
        eqs={}
        names=set(re.findall(r'"((?:R\d_[A-Za-z0-9]+|Da|De|Dv)\[-?\d+\])"',json.dumps(self.steps)))
        names -= {"R6_H31[-6]","R6_H31[-7]","R1_W12[-4]"}
        for r in self.ck.cert['residuals']:
            n=r['name']
            if n not in NAMES: continue
            mod=SERIES+n.replace("_","")
            s=(DATA/(mod+".lean")).read_text()
            for j,order in enumerate(range(r['orders'][0],r['orders'][1]+1)):
                nm=f"{n}[{order}]"
                if nm not in names:continue
                parts=re.findall(rf"def coeff{j}Num_\d+ : CPoly :=\n  \[(.*?)\]",s,re.S)
                d=int(re.search(rf"def coeff{j} : Poly := ⟨coeff{j}Num, (\d+)⟩",s)[1])
                es={tuple((int(m)>>(8*i))%256 for i in range(len(self.vars))):signed(tag,c)
                    for part in parts for tag,c,m in TERM.findall(part)}
                degrees={sum(k*e for k,e in zip(self.ws,ex)) for ex in es}
                assert len(degrees)<=1
                f=self.ck.substitute(self.ctx.from_dict(es),'x0',self.ctx.constant(1))
                eqs[nm]=self.make(f/d,'root',(mod,j,NAMES[n],next(iter(degrees),0),d))
        return eqs

    def pivot(self,eqs,st,units):
        """Write the cleared specialization as a multiple of the old equation plus
        a multiple of the pivot. Any factor stripped from the output is a unit."""
        v=st['var']; i=self.vars.index(v); pivot=eqs.pop(st['eq'])
        m=self.ck.poly(st.get('unit','1')); slope=pivot.raw.derivative(v)
        assert slope and (slope/m).is_constant()
        roc=(pivot.raw-slope*self.gen[v])/(slope/m)
        for name,old in list(eqs.items()):
            f=old.raw; d=f.degrees()[i]
            intermediate=self.ck.transform(f,i,roc,m)
            target=self.ck.strip(intermediate,units) if st.get('strip_units') else intermediate
            if target == f:continue
            if not target:
                eqs.pop(name);continue
            power=m**max(int(d),0)
            Q,rem=divmod(power*f-intermediate,pivot.raw)
            assert not rem
            eqs[name]=self.relation(target,intermediate/target,[(-power,old),(Q,pivot)])

    def run(self,eqs,steps,label,units):
        self.label=label
        for st in steps:
            op=st['op']
            if op in ('expect','normalize','nonzero_divisor'):continue
            if op=='define':
                n=st['var'];f=self.ck.poly(st.get('unit','1'))*self.gen[n]-self.ck.poly(st['expr'])
                eqs['def:'+n]=self.make(f,'define',n)
            elif op=='pivot':self.pivot(eqs,st,units)
            elif op=='lincomb':
                ts=[(self.ck.poly(t),eqs[n]) for n,t in st['terms']]
                f=sum((a*h.raw for a,h in ts),self.ctx.constant(0))
                eqs[st['name']]=self.relation(f,self.ctx.constant(1),[(-b,h) for b,h in ts])
            elif op=='reduce':
                h=eqs[st['mod']]
                for n,s in st['remainders'].items():
                    old=eqs[n];r=self.ck.poly(s)
                    q,rem=divmod(old.raw-r,h.raw)
                    assert not rem
                    eqs[n]=self.relation(r,self.ctx.constant(1),[(self.ctx.constant(-1),old),(q,h)])
            elif op=='divide':
                old=eqs[st['eq']]
                if old is None:continue
                d=self.ck.poly(st['by']) if 'by' in st else reduce(lambda a,b:a*b,
                    (self.ck.poly(n)**e for n,e in st['by_nonzero']),self.ctx.constant(1))
                new,rem=divmod(old.raw,d);assert not rem
                eqs[st['eq']]=self.relation(new,d,[(self.ctx.constant(-1),old)])
            elif op=='keep':
                eqs={n:eqs[n] for n in st['eqs']}
            elif op=='split':
                assert st['kind']=='zero_nonzero'
                w=st['poly']; short='W' if w=='W0' else 'Q'
                for key in ['zero','nonzero']:
                    child=dict(eqs); lab=label+short+('Z' if key=='zero' else 'N')
                    self.label=lab
                    if key=='zero':child['['+w+'=0]']=self.make(self.ck.poly(w),'split',short)
                    self.run(child,st[key],lab,units|({w} if key=='nonzero' else set()))
                return
            elif op=='resultant':
                a,b=eqs[st['a']],eqs[st['b']]
                tag=st['name']; var=st['var']
                self.results[tag]=(a,b,var)
                if tag in ('r0','r1','RUzY34','RUzY3P','RUzY45','RUY3PY34','RUY3PY45'):
                    # These lead directly to the stored univariate gcds.
                    eqs[tag]=None
                else:
                    value=a.raw.resultant(b.raw,var)
                    eqs[tag]=self.make(value,'elim',tag)
            elif op=='gcd':
                self.leaves[label]=list(st['eqs']);return
            else:raise ValueError(op)

    def algebra(self):
        """Take the canonical first coefficients before the original M152 pivots."""
        eqs=self.root();eqs['v1 given']=self.make(self.gen['v1'],'given','v1')
        eqs['hF given']=self.make(self.gen['hF']-2,'given','hF')
        early=[dict(op='pivot',eq=n,var=v) for n,v in [('v1 given','v1'),('hF given','hF'),
               ('Da[0]','x1'),('Dv[0]','hFF'),('De[-1]','w1')]]
        skip={'R6_H31[-6]','Da[0]','Dv[0]','R6_H31[-7]','De[-1]'}
        self.run(eqs,early+[s for s in self.steps if s.get('eq') not in skip],'root',{'dl'})

    def used(self):
        """Retain the ancestors of the first coprime pair in each terminal branch."""
        visited=set()
        def visit(h):
            if h is None or h in visited:return
            visited.add(h)
            if h.kind=='relation':
                for _,parent in h.witness[1]:visit(parent)
            if h.kind=='elim':
                a,b,_=self.results[h.witness]
                visit(a)
                visit(b)
        self.required_results=set()
        for leaves in self.leaves.values():
            for tag in leaves[:2]:
                a,b,_=self.results[tag]
                self.required_results.add(tag)
                visit(a)
                visit(b)
        self.required_results.update(n.witness for n in visited if n.kind=='elim')
        return sorted(visited,key=lambda x:x.idx)


def codes(ts):
    return certfmt.or_all(ts)


class Emit:
    def __init__(self,r):
        self.r=r
        self.nodes=r.used()
        self.index={}
        self.polys=[]
        self.mods={}
        self.register={}
        self.proof_modules=set()
        self.check_mod={}
        self.refs={}
        self.relations={}
        for n in self.nodes:
            self.refs[n]=self.intern(n.poly)
            if n.kind=='relation':
                front,parents=n.witness
                pair=[(self.intern(front),self.refs[n])]
                pair.extend((self.intern(q),self.refs[h]) for q,h in parents)
                assert all(certfmt.no_carry(codes(self.polys[a]),codes(self.polys[b])) for a,b in pair)
                self.relations[n]=pair

    def intern(self,f):
        ts=tuple(packed(f))
        if ts not in self.index:
            self.index[ts]=len(self.polys)
            self.polys.append(ts)
        return self.index[ts]

    def data_file(self,mod,body,imports=None):
        src=''.join(f'-- sha256 {p} {sha}\n' for p,sha in PIN.items())
        s=(f'module\n\n-- Generated by {GEN}.\n'+src+'\n'+
           ''.join(f'public import {m}\n' for m in imports or ['QS.Defs.CertCheck'])+
           '\n@[expose] public section\nnamespace QS.CurveNoPoleIIProof.Replay\nopen QS.Cert\nnoncomputable section\n\n'+
           body+'\n\nend\nend QS.CurveNoPoleIIProof.Replay\n')
        assert len(s.encode()) < 2_000_000
        (DATA/f'{mod}.lean').write_text(s)
        self.register[mod]=hashlib.sha256(s.encode()).hexdigest()

    def proof_file(self,mod,body,imports):
        s=('module\n\n'+f'-- Certificate replay assembled by {GEN}.\n'+
           ''.join(f'public import {m}\n' for m in dict.fromkeys(imports))+
           '\npublic section\nnamespace QS.CurveNoPoleIIProof.Replay\nopen QS.Cert\nnoncomputable section\n\n'+
           body+'\nend\nend QS.CurveNoPoleIIProof.Replay\n')
        (PROOFS/f'{mod}.lean').write_text(s)
        self.proof_modules.add(mod)

    def write_data(self):
        batch=[];used_bytes=0;group=0
        def write():
            name=f'CurveNoPoleIIReplayData{group}'
            self.data_file(name,'\n\n'.join(t for _,t in batch))
            for i,t in batch:self.mods[i]='QS.Data.'+name
        for i,t in enumerate(self.polys):
            b=certfmt.lean_poly('p'+str(i),t)
            if batch and used_bytes+len(b)>550000:
                write();batch=[];used_bytes=0;group+=1
            batch.append((i,b));used_bytes+=len(b)
        if batch:write()
        self.data_file('CurveNoPoleIIDilation', 'def weights : List ℤ := ['+
                       ', '.join(map(str,self.r.ws))+']')

    def write_checks(self):
        chunks=[];curr=[];size=0
        for n,pairs in self.relations.items():
            work=sum(len(self.polys[a])*len(self.polys[b]) for a,b in pairs)
            if curr and (size+work>15000 or len(curr)>=15):
                chunks.append(curr);curr=[];size=0
            curr.append(n);size+=work
        if curr:chunks.append(curr)
        for i,group in enumerate(chunks):
            mod=f'CurveNoPoleIIReplayCheck{i}'
            imports=['QS.Lib.CurveNoPoleIIAlgebra'];statements=[]
            for n in group:
                pairs=self.relations[n]
                (a,b),*terms=pairs
                imports.extend(self.mods[j] for pp in pairs for j in pp)
                args=', '.join(f'(p{u},p{v})' for u,v in terms)
                statements.append(f'theorem relation{n.idx} : relation p{a} p{b} [{args}] = true := by decide +kernel')
                self.check_mod[n]='QS.Proofs.'+mod
            self.proof_file(mod,
                '-- Each cofactor identity multiplies sparse, packed polynomials over the integers.\n'+
                'set_option maxHeartbeats 8000000\n\n'+'\n\n'.join(statements)+'\n',imports)
        for prefix in NAMES.values():
            nodes=[n for n in self.nodes if n.kind=='root' and n.witness[2]==prefix]
            if not nodes:continue
            mod=f'CurveNoPoleIIReplaySeed{prefix.capitalize()}'
            imports=['QS.Proofs.CurveNoPoleIIFinitePoint','QS.Data.CurveNoPoleIIDilation'];out=[]
            for n in nodes:
                fam,j,field,w,d=n.witness
                imports.extend(['QS.Data.'+fam,self.mods[self.refs[n]]])
                cn=f'Data.{fam}.coeff{j}';mult=n.scale*d
                assert int(mult.q)==1 and mult>0
                g=f'p{self.refs[n]}'
                out.append(f'''private theorem seedCheck{n.idx} :
    Branch.inScope 37 {cn}.num = true ∧ Branch.hasWeight weights ({w}) {cn}.num = true ∧
    isNil (addP (Branch.atOne 15 {cn}.num) (negP (shiftP {int(mult.p)} 0 {g}))) = true := by decide +kernel

theorem seed{n.idx} {{x : ℕ → ℂ}} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) {g} = 0 :=
  normalized_root h {cn}
    (h.{field} _ (List.mem_of_getElem? (i := {j}) rfl)) (by decide +kernel)
    seedCheck{n.idx}.1 seedCheck{n.idx}.2.1 hc _ _ (by decide +kernel) seedCheck{n.idx}.2.2
''')
                self.check_mod[n]='QS.Proofs.'+mod
            self.proof_file(mod,'-- Check each selected coefficient in its original alphabet, then at x0 = 1.\n'+
                'set_option maxHeartbeats 8000000\n\n'+'\n'.join(out),imports)

    def write_elim(self):
        self.elim_mod={}
        used_elims={n.witness:n for n in self.nodes if n.kind=='elim'}
        for tag,(a,b,v) in self.r.results.items():
            if tag not in self.r.required_results:continue
            mod='CurveNoPoleIIResult'+tag[0].upper()+tag[1:]
            cert='M152Elim'+tag
            content=(DATA/(cert+'.lean')).read_bytes()
            assert hashlib.sha256(content).hexdigest()==RESULTANT_SHA[tag]
            text=content.decode()
            names=ast.literal_eval(re.search(r"remaining variables (\[.*?\]);",text)[1])
            slots=[self.r.vars.index(name) for name in names]
            j=self.r.vars.index(v)
            pr='Data.'+cert+'.cert'
            inputs=[('f',a),('g',b)]
            imports=['QS.Proofs.CurveNoPoleIIElimination','QS.Lib.CurveNoPoleIICompact',
                     'QS.Proofs.'+cert+'Accept']
            out=['-- Reindex the compact operands into the 56-letter M152 alphabet.', 'set_option maxHeartbeats 8000000\n']
            for key,h in inputs:
                s=re.search(rf'  {key} := (.*)\n',text)[1]
                val=ast.literal_eval(TERM.sub(lambda m:f"({signed(m[1],m[2])},{m[3]})",s))
                lifted=sorted((c,(i<<(8*j))+sum(((m>>(8*u))%256)<<(8*slot)
                              for u,slot in enumerate(slots))) for i,poly in enumerate(val) for c,m in poly)
                assert lifted==sorted(packed(h.poly)),(tag,key)
                p=self.refs[h];imports.append(self.mods[p])
                out.append(f'private theorem input{key.upper()} : convertInput {slots} {j} {pr}.{key} = some p{p} := by decide +kernel\n')
            h=used_elims.get(tag)
            if h is not None:
                p=self.refs[h];imports.append(self.mods[p])
                raw=text.split('def band0 : Elim :=')[1].split('def cert :')[0]
                es=re.findall(r'\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), (\[[0-9, ]*\])\)',raw)
                lifted=sorted((signed(t,c),sum(a<<(8*s) for a,s in zip(ast.literal_eval(exp),slots))) for t,c,exp in es)
                assert lifted==sorted(packed(h.poly)),tag
                out.append(f'private theorem output : convertElim {slots} {pr}.elim = some p{p} := by decide +kernel\n')
            result=f'eval y p{self.refs[h]}' if h is not None else f'elimEval (projectPoint y {slots}) {pr}.elim'
            out.append(f'''theorem result{tag} (y : ℕ → ℂ) (ha : eval y p{self.refs[a]} = 0)
    (hb : eval y p{self.refs[b]} = 0) : {result} = 0 := by
  have hz := elim_zero {pr} {cert}Accept.proof (by decide +kernel) (by decide +kernel)
    (projectPoint y {slots}) (y {j}) ((convertInput_eval y _ _ inputF).symm.trans ha)
    ((convertInput_eval y _ _ inputG).symm.trans hb)''')
            out.append('  exact (convertElim_eval y _ output).trans hz\n' if h is not None else '  exact hz\n')
            self.proof_file(mod,'\n'.join(out),imports)
            self.elim_mod[tag]='QS.Proofs.'+mod

    def write_terminal(self):
        self.terminal_mod={}
        for k,(label,tags,j,shifts) in enumerate([
                ('rootWZ',['r0','r1'],28,[0,0]),
                ('rootWNQZ',['RUzY3P','RUzY34'],48,[0,0]),
                ('rootWNQN',['RUY3PY34','RUY3PY45'],48,[5,7])]):
            mod='CurveNoPoleIIEnd'+str(k)
            gcd='M152ElimgStep'+str(k)
            p=f'Data.{gcd}.cert0'
            imports=['QS.Proofs.CurveNoPoleIIUnivariate','QS.Proofs.'+gcd+'Accept']
            imports.extend(self.elim_mod[t] for t in tags)
            out=['-- Align the stored descending eliminant with the ascending gcd operand.', 'set_option maxHeartbeats 8000000\n']
            for i,(t,s) in enumerate(zip(tags,shifts),1):
                e=f'Data.M152Elim{t}.cert.elim'
                out.append(f'private theorem align{i} : {e}.reverse = shifted {s} {p}.P{i} := by decide +kernel\n')
            nz=' (hw : y 48 ≠ 0)' if k==2 else ''
            out.append(f'theorem end{k} (y : ℕ → ℂ){nz}')
            for i,t in enumerate(tags,1):
                out.append(f'    (h{i} : elimEval (projectPoint y [{j}]) Data.M152Elim{t}.cert.elim = 0)')
            out[-1]+=' : False := by'
            ac=gcd+'Accept.proof'+('.1' if k==1 else '')
            out.append(f'  apply no_common_root {p} {ac} rfl rfl (y {j})')
            for i,(t,s) in enumerate(zip(tags,shifts),1):
                nzproof='(by simp)' if s==0 else '(pow_ne_zero _ hw)'
                out.append(f'  · exact terminal_root y {j} {s} _ _ align{i} (by decide +kernel) {nzproof} h{i}')
            self.proof_file(mod,'\n'.join(out)+'\n',imports)
            self.terminal_mod[label]='QS.Proofs.'+mod

    def small(self,poly):
        ss=[];vs=[];ats=[]
        for c,m in self.polys[poly]:
            s=f'(ChartCalc.Expr.rat ({c}))'; w=f'(({c} : ℚ) : ℂ)'; u=w
            replacements={42:'(a 30 + 2*a 31 + a 32)',43:'(-22*a 30 - 42*a 31 - 20*a 32)',
                45:'(a 28 + a 29 + 2*(a 7 / a 23))',46:'(a 29 - 2*(a 7 / a 23))',
                48:'(a 7 / a 23)',50:'(a 9 / a 23)',51:'(a 10 / a 23)'}
            for j in range(56):
                for _ in range((m>>(8*j))%256):
                    s=f'({s}.mul (.var {j}))';w=f'({w} * y {j})';u=f'({u} * {replacements.get(j,"(a "+str(j)+")")})'
            ss.append(s);vs.append(w);ats.append(u)
        src=reduce(lambda a,b:f'({a}.add {b})',ss)
        return src,' + '.join(vs),' + '.join(ats)

    def write_small(self):
        imports=['QS.Proofs.CurveNoPoleIIFinitePoint','QS.Proofs.CurveNoPoleIIRowSound',
                 'QS.Data.CurveNoPoleIIDilation']
        out=[]
        for n in self.nodes:
            if n.kind not in ('given','define'):continue
            p=self.refs[n];imports.append(self.mods[p])
            expr,val,aux=self.small(p)
            out.append(f'''private theorem expr{n.idx} : numeratorCheck {expr} p{p} = true := by decide +kernel

theorem auxiliary{n.idx} {{x : ℕ → ℂ}} (h : Initial x) : eval (normalized weights x) p{p} = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr{n.idx}]''')
            if n.kind=='given':
                out.append(f'  change {val} = 0\n  norm_num [y,h0,h24]\n')
            else:
                out.append(f'  change {aux} = 0\n  have hdl : a 23 ≠ 0 := hd\n  push_cast\n  field_simp [hdl] <;> ring\n')
            self.check_mod[n]='QS.Proofs.CurveNoPoleIIAuxiliary'
        self.proof_file('CurveNoPoleIIAuxiliary','\n'.join(out),imports)

    def unit_proof(self,front,scope):
        ts=self.polys[front]
        if len(ts)==1:
            a,m=ts[0]
            if not m:return f'(unitTerm y ({a}) (by decide +kernel))'
            (j,e),=[(i,(m>>(8*i))%256) for i in range(56) if (m>>(8*i))%256]
            h={23:'hdl',48:'hw'}[j]
            return f'(unitPower y ({a}) (by decide +kernel) {e} {j} (by decide +kernel) {h})'
        q,= [n for n in self.nodes if n.kind=='split' and n.witness=='Q']
        for e in (1,2):
            f=self.r.ctx.from_dict({tuple((m>>(8*i))%256 for i in range(56)):a for a,m in ts})
            z,rem=divmod(f,q.poly**e)
            if not rem and z.is_constant():
                a=int(z.leading_coefficient())
                return f'(unitPolynomialPower y ({a}) (by decide +kernel) (p := p{self.refs[q]}) (e := {e}) (by decide +kernel) hq)'
        raise ValueError(ts)

    def write_assembly(self):
        q,= [n for n in self.nodes if n.kind=='split' and n.witness=='Q']
        imports=['QS.Proofs.CurveNoPoleIIFinitePoint','QS.Data.CurveNoPoleIIDilation']
        imports+=list(self.check_mod.values())+list(self.elim_mod.values())+list(self.terminal_mod.values())
        out=['-- The flattened replay retains the previously verified equations used on each branch.',
             'set_option maxRecDepth 8000 in','-- Assemble the certified implications on the three branches.','set_option maxHeartbeats 8000000 in',
             'theorem finite {x : ℕ → ℂ} (h : Initial x) : False := by',
             '  let y := normalized weights x','  obtain ⟨_,hc,_,hdl⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)']
        def branch(label,indent):
            rows=[]
            for n in self.nodes:
                if n.label!=label:continue
                p=self.refs[n]
                if n.kind=='root':code=f'seed{n.idx} h hc'
                if n.kind in ('define','given'):code=f'auxiliary{n.idx} h'
                if n.kind=='split':
                    code='hq' if n.witness=='Q' else 'by change eval y (Branch.coord 48) = 0; simpa using hw'
                if n.kind=='relation':
                    pairs=self.relations[n];parents=[h for _,h in n.witness[1]]
                    code=(f'consequence{len(parents)} y relation{n.idx} '+self.unit_proof(pairs[0][0],label)+
                          ''.join(f' z{h.idx}' for h in parents))
                if n.kind=='elim':
                    a,b,_=self.r.results[n.witness];code=f'result{n.witness} y z{a.idx} z{b.idx}'
                rows.append(f'have z{n.idx} : eval y p{p} = 0 := {code}')
            out.extend(' '*indent+l for l in rows)
            if label=='root' or label=='rootWN':
                cond=('hw : y 48 = 0' if label=='root' else f'hq : eval y p{self.refs[q]} = 0')
                out.append(' '*indent+'by_cases '+cond)
                for suf in (('WZ','WN') if label=='root' else ('QZ','QN')):
                    out.append(' '*indent+'·')
                    branch(label+suf,indent+2)
            else:
                k={'rootWZ':0,'rootWNQZ':1,'rootWNQN':2}[label]
                ts=self.r.leaves[label][:2];args=[]
                for tag in ts:
                    a,b,_=self.r.results[tag];args.append(f'(result{tag} y z{a.idx} z{b.idx})')
                out.append(' '*indent+f'exact end{k} y '+('hw ' if k==2 else '')+' '.join(args))
        branch('root',2)
        self.proof_file('CurveNoPoleIIFinite','\n'.join(out)+'\n',imports)

    def record(self):
        # Drop obsolete outputs when a redundant resultant or coefficient is pruned.
        for folder, names, marker in [(DATA,self.register,f"-- Generated by {GEN}."),
                (PROOFS,self.proof_modules,f"-- Certificate replay assembled by {GEN}.")]:
            for p in folder.glob("CurveNoPoleII*.lean"):
                if p.stem not in names and marker in p.read_text()[:160]:
                    p.unlink()
        f=LEAN/'STATEMENTS.md';lines=f.read_text().splitlines()
        pre='| `QS/Data/CurveNoPoleII'
        lines=[l for l in lines if not (l.startswith(pre+'ReplayData') or l.startswith(pre+'Dilation.lean'))]
        for mod,sha in self.register.items():
            lines.append(f'| `QS/Data/{mod}.lean` | M152 normalized polynomial replay witnesses | '+
                         f'`swarm/sw run X136 {GEN}` (output sha256 {sha}) | light (brief X136) | draft X136 | — |')
        f.write_text('\n'.join(lines)+'\n')


def main():
    for file,sha in PIN.items():assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest()==sha
    r=Replay();r.algebra();writer=Emit(r)
    writer.write_data();writer.write_checks();writer.write_elim();writer.write_terminal()
    writer.write_small();writer.write_assembly();writer.record()
    print(len(writer.nodes),'retained equations;',len(writer.relations),'cofactor identities;',
          len(writer.polys),'distinct polynomials;',len(writer.register),'data modules',flush=True)


if __name__=='__main__':main()
