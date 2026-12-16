"""X151 on the unspecialized conic rows. Run from the checkout root with
swarm/sw run X254 lean-pressure/gen/quartic_pivots.py

For each family generate the unforced row polynomials, all 15 successive
pivots, the two leading-coefficient tests and the final scalar tests.
Every implication between the raw coefficients and the final tests is
an integer combination checked by Lean. The raw pressure identities are
separate obligations. Variables are specified by Raw.base and Raw.point.
"""
from fractions import Fraction as F
from math import lcm
from hashlib import sha256

from quartic_rigidity import Family, inputs, QS
from quartic_fixed import mon, b
from quartic_circle import define

SLOTS = {'A': 0, 'om': 1, 'I2': 2, 'Ai': 3, 'omi': 4, 'I6': 7, 'pp4': 8,
         'I4': 13, 'j2': 14, 'j4': 15, 'pp': 16, 'pp2': 17}


def slot(n):
    if n in SLOTS:
        return SLOTS[n]
    assert n[0] in 'bceg' and n[1:].isdigit()
    return 20+6*int(n[1])+int(n[2])


def Z(p):
    assert all(x.denominator == 1 for x in p.values())
    return {k: int(x) for k,x in p.items()}


def den(p):
    return lcm(*(x.denominator for x in p.values()))


def mul(p, q):
    return b.pmul(p, q)


def scale(p, c):
    return b.pscale(p, c)


def add(p, q):
    return b.padd(p, q)


def minus(p, q):
    return b.padd(p, q, -1)


def divmod_rules(p, rules):
    qs = []
    for label, key, r in rules:
        q = {}
        supp = b.variables({key: 1})
        while True:
            step = {m-key: F(c, r[key]) for m, c in p.items()
                    if all(b.digit(m, i) >= b.digit(key, i) for i in supp)}
            if not step:
                break
            p = minus(p, mul(step, r))
            q = add(q, step)
        if q:
            qs.append((label, scale(q, -1)))
    assert not p, (len(p), list(p.items())[:3])
    return qs


guards = [('unitK', mon(5), {mon(5): 1, 0: -1}),
          ('unitEta', mon(6), {mon(6): 1, 0: -1}),
          ('inverseA', mon(0,3), {mon(0,3): 1, 0: -1}),
          ('inverseW', mon(1,4), {mon(1,4): 1, 0: -1})]


def powers(j, u):
    assert (j-u)%2 == 0 and u in (0,1) and j-u >= -20
    return int(10+(j-u)//2), int(u)


def pick(key):
    name,j,u = key
    a,b = powers(j,u)
    return f'bare p{name} {a} {b}'


def fraction(p):
    return F(int(p.p), int(p.q))


class Rows(Family):
    def __init__(self, mult):
        super().__init__(mult)
        self.steps = []
        self.label = 'Full' if mult==1 else 'Half'

    def convert(self, f):
        return {sum(int(t)*256**slot(n) for t,n in zip(k,self.names) if t): fraction(v)
                for k,v in f.to_dict().items()}

    def pivot(self, key, n):
        y = self.eqs[key]
        t = self.invert(y.derivative(self.idx[n]))
        super().pivot(key, n)
        r = self.convert(self.g[n]-self.sub[n])
        self.steps.append((key,n,self.convert(t),r))

    def prepare(self):
        self.build4()
        self.add(5)
        self.polys, self.terms = {}, {}
        for key,y in self.raw.items():
            name,j,u = key
            if self.mult==2 and name in ('Q5','C53','C54'):
                continue
            e,b = powers(j,u)
            q = mul(self.convert(y),{e*mon(5)+b*(mon(6)+mon(1)):(-1)**b})
            self.polys[name] = add(self.polys.get(name,{}),q)
            self.terms[pick(key)] = mul(self.convert(y),{b*mon(1):(-1)**b})
        self.D = lcm(*(den(p) for p in self.polys.values()))
        self.polys = {n:Z(scale(p,self.D)) for n,p in self.polys.items()}
        self.terms = {n:Z(scale(p,self.D)) for n,p in self.terms.items()}
        self.rules = []
        self.certs = []
        self.lower = []
        for key,n,t,r in self.steps:
            u = int(key[2])
            d = den(r)
            rr = Z(scale(r,d))
            keyname = 'solve'+n
            coef = mul(t,{mon(4)*u:F(-d*(-1)**u,self.D)})
            self.prove(keyname, rr, pick(key), coef)
            self.rules.append((keyname,mon(slot(n)),rr))
            self.lower.append(key)
        self.lhs = {}
        if self.mult==1:
            for key in [('C52',4,0), ('C52',3,1)]:
                target = pick(key)
                self.prove('top'+str(key[2]),self.terms[target])
            parts = [(('C52',0,0),0,-1), (('C53',1,1),mon(0),1),
                     (('C54',0,0),0,2), (('C54',2,0),mon(0),4)]
            for k,m,c in parts:
                self.lhs = add(self.lhs,mul(self.terms[pick(k)],{m:c}))
            self.terms['left'] = self.lhs
        targets = inputs(self.mult==2)
        if self.mult==1:
            info = [('Q4a', ('Q4',-4,0), 5, 2, mon(0,4)),
                    ('Q4b', ('Q4',-2,0), 10, 1, mon(0,4)),
                    ('C42', ('C42',0,0), 15, 1, mon(0)),
                    ('Q5', ('Q5',-4,0), 45, 1, mon(0,4)),
                    ('Left', 'left', 360, 1, mon(0,1))]
        else:
            info = [('Q3', ('Q3',0,0), 1, 1, mon(4)),
                    ('C42', ('C42',0,0), 30, 1, 0),
                    ('Q4', ('Q4',-2,0), 5, 2, mon(4,4)),
                    ('C52', ('C52',4,0), 3, 2, mon(4,4,4))]
        self.final = []
        for label,key,c,d,m in info:
            poly = {mon(0)*i+mon(1)*j+mon(2)*k:z for (i,j,k),z in targets[label].items()}
            if key != 'left' and key[0] not in ('Q5','C52'):
                self.lower.append(key)
            target = 'test'+label
            self.prove(target,poly,key if key=='left' else pick(key),{m:F(-c,d*self.D)})
            self.final.append(label)

    def prove(self, name, target, source=None, coef=None):
        p = target
        qs = []
        if source is not None:
            qs.append((source,coef))
            p = add(p,mul(coef,self.terms[source]))
        qs.extend(divmod_rules(p, self.rules+guards[2:]))
        d = lcm(*(den(x) for _,x in qs))
        qs = [(k,Z(scale(q,d))) for k,q in qs]
        print(name,'terms',len(target),sum(len(q) for _,q in qs),'scale',d,flush=True)
        self.certs.append((name,target,d,qs))


def short(name):
    return name.replace('bare p','').replace(' ','_')


def pressure(n):
    if n[0]=='Q':
        return f'Pressure.Q d {n[1]}'
    return f'Pressure.C d {n[1]} {n[2]}'


def emit(r, suffix, dep, out, imports=''):
    label = r.label
    dest = 'Proofs' if suffix == 'Summary' else 'Data'
    src = 'Proofs' if dep == 'Raw' else 'Data'
    path = QS / dest / f'QuarticRigidity{label}{suffix}.lean'
    s='\n'.join(out)
    path.write_text(f'''module

public import QS.{src}.QuarticRigidity{dep}
{imports}

/-! Generated by gen/quartic_pivots.py. X151 Q and R, n = {r.mult}ω.
Entries use K¹⁰, η = -k Dk / ω and a common denominator {r.D}.
Each pivot identity is checked on the original coefficient. -/

@[expose] public section

namespace QS.Quartic.Raw{label}

open QS.Cert Raw

noncomputable section

{s.strip()}

end

end QS.Quartic.Raw{label}
''')
    print(path.name, path.stat().st_size, sha256(path.read_bytes()).hexdigest(),flush=True)
    assert path.stat().st_size < 2000000


def header(r):
    out = [f'def den : ℕ := {r.D}\n']
    names = list(r.polys)
    for name,p in r.polys.items():
        out.append(define('p'+name,p))
        out.append(f'theorem lin{name} : linear p{name} = true := by decide +kernel\n')
    for group, part in [('Lower', names[:6]), ('Last', names[6:])]:
        out.append(f'structure {group} (d : PressureData) (J : Set ℝ) (A ω : ℝ) : Prop where')
        for name in part:
            out.append(f'  {name.lower()} : Formula d J A ω den p{name} ({pressure(name)})')
        out.append('')
    r.last = (['bare pC52 12 0','bare pC52 11 1', 'bare pQ5 8 0',
               'bare pC52 10 0', 'bare pC53 10 1', 'bare pC54 10 0','bare pC54 11 0']
              if r.mult==1 else ['bare pC52 12 0'])
    for term in list(map(pick,r.lower))+r.last:
        out.append(f"theorem ok{short(term)} : {term.replace('bare','clean')} = true := by decide +kernel\n")
    if r.mult==2:
        out.append('''theorem high_even : pick pC52 14 0 = [] := by decide +kernel
theorem high_odd : pick pC52 13 1 = [] := by decide +kernel''')
    else:
        out.append(define('left',r.lhs))
        out.append('''theorem left_check : checkSum [
    ([(1, 0)], left),
    ([(1, 0)], bare pC52 10 0),
    ([(-1, 256 ^ 0)], bare pC53 10 1),
    ([(-2, 0)], bare pC54 10 0),
    ([(-4, 256 ^ 0)], bare pC54 11 0)] = true := by decide +kernel''')
    emit(r,'Raw','Raw',out)


def cert(out,name,target,d,qs):
    if name.startswith('top'):
        expr = 'bare pC52 12 0' if name=='top0' else 'bare pC52 11 1'
    else:
        expr = name
        out.append(define(name,target))
    pairs=[f'([({d}, 0)], {expr})']
    args=[]
    for i,(src,q) in enumerate(qs):
        m = f'{name}_m{i}'
        out.append(define(m,q))
        pairs.append(f'({m}, {src})')
        args.append(f'    (h{i} : eval v ({src}) = 0)')
    out.append(f'theorem {name}_check : checkSum [\n    '+',\n    '.join(pairs)+'] = true := by\n  decide +kernel\n')
    out.append(f'theorem {name}_zero {{v : ℕ → ℝ}}\n'+'\n'.join(args)+
               f' :\n    eval v ({expr}) = 0 := by\n  apply consequence (by decide) {name}_check\n  intro t ht')
    out.append('  simp only [List.mem_cons, List.not_mem_nil, or_false] at ht')
    out.append('  rcases ht with '+' | '.join(['rfl']*len(qs)))
    out.append(''.join(f'  · exact h{i}\n' for i in range(len(qs))))


def certified(r):
    out = []
    for c in r.certs[:15]:
        cert(out,*c)
    emit(r,'Pivots',r.label+'Raw',out)
    out = []
    for c in r.certs[15:]:
        cert(out,*c)
    emit(r,'Tests',r.label+'Pivots',out)


row_zero = {'Q2':'(h.p5.1.2 l hl).1', 'Q3':'(h.p5.1.2 l hl).2.2', 'C32':'(h.p5.1.2 l hl).2.1',
            'C42':'(h.p5.2 l hl).1', 'C43':'(h.p5.2 l hl).2.1', 'Q4':'(h.p5.2 l hl).2.2'}


def summarize(r):
    early = [t for t in r.certs if not any(s in ('bare pQ5 8 0','left','bare pC52 12 0') for s,_ in t[3])]
    late = r.certs[len(early):]
    assert r.certs == early+late
    targets = {k:'bare pC52 12 0' if k=='top0' else 'bare pC52 11 1' if k=='top1' else k for k,_,_,_ in r.certs}
    needed = sorted({n for t in late for n,_ in t[3] if n.startswith('solve')})
    results = [n for n in targets if n.startswith('top') or n.startswith('test') and n in {t[0] for t in early}]
    fields = needed+results
    out = ['structure Results (v : ℕ → ℝ) : Prop where']
    for n in fields:
        out.append(f'  h{n} : eval v ({targets[n]}) = 0')
    out.append(f'''
variable {{d : PressureData}} {{J : Set ℝ}} {{A ω l₀ : ℝ}}

theorem lower_results (h : ConicInput d J {r.mult} A ω l₀) (u : Lower d J A ω) :
    Results (base d A ω) := by
  obtain ⟨hinverseA, hinverseW, _, _⟩ := guards h''')
    for k in r.lower:
        n=k[0]
        e,bb=powers(*k[1:])
        s = short(pick(k))
        out.append(f'''  have h{s} := coeff_zero h u.{n.lower()} lin{n} (fun l hl => {row_zero[n]}) {e} {bb} (by decide)
  rw [extract ok{s}] at h{s}''')
    for n,_,_,qs in early:
        out.append(f'  have h{n} := {n}_zero\n    '+' '.join('h'+short(s) for s,_ in qs))
    out.append('  exact ⟨'+', '.join('h'+n for n in fields)+'⟩\n')
    out.append(f'theorem finish (h : ConicInput d J {r.mult} A ω l₀) (hr : Results (base d A ω))')
    args = ['bare pQ5 8 0','left'] if r.mult==1 else ['bare pC52 12 0']
    for arg in args:
        out.append(f'    (h{short(arg)} : eval (base d A ω) ({arg}) = 0)')
    out[-1] += ' : False := by'
    if any(s.startswith('inverse') for _,_,_,qs in late for s,_ in qs):
        out.append('  obtain ⟨hinverseA, hinverseW, _, _⟩ := guards h')
    for n,_,_,qs in late:
        out.append(f'  have h{n} := {n}_zero\n    '+' '.join(('hr.' if s in fields else '')+'h'+short(s) for s,_ in qs))
    out.append(f'  apply {r.label}.exclude A ω d.profiles.I₂ h.conic.2.1 h.conic.2.2.1')
    for n in r.final:
        src = ('hr.' if 'test'+n in fields else '')+'htest'+n
        out.append(f'''  · exact (three (v := base d A ω) (w := {r.label}.point A ω d.profiles.I₂)
      (p := test{n}) rfl rfl rfl (by decide +kernel)).symm.trans {src}''')
    emit(r,'Summary',r.label+'Tests',out, f'public import QS.Data.QuarticRigidity{r.label}Cert')


if __name__ == '__main__':
    for i in [1,2]:
        r = Rows(i)
        r.prepare()
        header(r)
        certified(r)
        summarize(r)
