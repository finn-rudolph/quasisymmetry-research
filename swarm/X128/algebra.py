"""Small proof rules for the leading-coefficient equations in a cell."""
from fractions import Fraction
import sympy as sp
from geometry import EX, SY, m,b,q,X,L,P,R,hF,dl, poly, encode, vector

def same(a,b):
    return (a-b).expand()==0

def check_factor(f,rule,state):
    tag=rule['by']
    if tag=='known':
        idx=rule['index']
        assert type(idx) is int and 0<=idx<len(state.known)
        known=state.known[idx]
        # f divides a nonzero element of the residue field.
        assert known!=0 and same(known,f*poly(rule['quotient']))
    elif tag=='affine':
        sign=rule['sign']
        assert sign in (-1,1)
        state.cell.verify(state.cell.vec(sign*f),rule['weights'],True)
    elif tag=='positive':
        # f, up to sign, has nonnegative coefficients in strictly positive
        # translated rational exponents, with at least one positive coefficient.
        sign=rule['sign']
        assert sign in (-1,1) and f.free_symbols<=set(EX)
        shift={}
        for name,offset,weights in rule['shifts']:
            z=SY[name]
            assert z in EX and z not in shift
            a=Fraction(offset)
            state.cell.verify(state.cell.vec(z-a),weights,True)
            shift[z]=z+a
        assert set(shift)==f.free_symbols
        coeff=sp.Poly((sign*f).xreplace(shift),*sorted(shift,key=str)).coeffs()
        assert coeff and all(c>0 for c in coeff)
    else:
        raise ValueError(tag)

def nonzero(f,proof,state):
    scalar=sp.Rational(proof['scalar'])
    assert scalar
    product=scalar
    for s,k,rule in proof['factors']:
        factor=poly(s)
        assert type(k) is int and k>0
        check_factor(factor,rule,state)
        product *= factor**k
    assert same(product,f)

def targets(kind):
    return {
        'exclude':[],
        'bounded':[X**2-hF,(L-X)*(L-2*X)**2],
        'wall':[X**2-hF,(L-2*X)*(3*L-4*X),(L-2*X)*(P**2-4)],
        'iiX':[X-2*hF*L],
        'iiiBound':[L+2*X,(9*X**2+1)*(583*X**2-5)],
        'iiiWall':[L+2*X,57904*X**2+3711,14476*P**2+119795],
        'transfer':[m*L+2*X,P**2-(2*X-L)**2]
    }[kind]

def goal_domain(kind):
    return {
        'bounded':('regular',[q],[]),
        'wall':('regular',[q-1],[]),
        'iiX':('iiX',[m+1],[]),
        'iiiBound':('polar',[m-1,q],[]),
        'iiiWall':('polar',[m-1,q-1],[]),
        'transfer':('polar',[q-m],[m-1]),
    }[kind]

class State:
    def __init__(self,cell,faces,kind,strict):
        self.cell=cell
        self.eq=dict(faces)
        self.known=[dl,hF]
        mode=cell.mode
        if mode.startswith('ii'):
            self.eq['II']=L**2+1
        if mode in ('C','D'):
            self.eq['cross']=cell.on(m*L+2*X)
        if mode in ('iiX','iiSpin','C','D','fast'):
            self.known.append(L)
        if mode in ('fast','polar','C','D'):
            self.known.append(X)
        if mode in ('iiSpin','C','D'):
            self.known.append(P)
        for name,weights in strict.items():
            if name=='X':
                assert mode=='iiX'
                cell.verify(cell.vec(m+1),weights,True)
                self.known.append(X)
            elif name=='P':
                assert mode in ('regular','polar','fast')
                cell.verify(cell.vec(q),weights,True)
                self.known.append(P)
            else:
                raise ValueError(name)
        self.goals=[cell.on(f) for f in targets(kind)]
        self.scaled=False

    def sub(self,var,num,den):
        # At a root var=num/den, multiply each evaluation by den^deg.
        # The caller supplies the certificate den != 0.
        def put(f):
            p=sp.Poly(f,var)
            if p.is_zero:
                return sp.Integer(0)
            k=p.degree()
            return sp.expand(sum(a*num**i*den**(k-i) for (i,),a in p.terms()))
        self.eq={name:put(f) for name,f in self.eq.items()}
        self.goals=list(map(put,self.goals))
        self.known=list(map(put,self.known))

    def step(self,rec):
        op=rec['op']
        if op=='divide':
            name=rec['row']
            f=poly(rec['factor'])
            nonzero(f,rec['proof'],self)
            quot=poly(rec['quotient'])
            assert same(self.eq[name],quot*f)
            self.eq[name]=quot
        elif op=='solve':
            name=rec['row']
            z=SY[rec['variable']]
            assert z not in EX
            f=self.eq[name]
            a=f.coeff(z)
            d=f.subs(z,0)
            assert z not in a.free_symbols and same(f,a*z+d)
            nonzero(a,rec['proof'],self)
            self.sub(z,-d,a)
        elif op=='scale':
            # Choose R = L/X in K. R is a fresh residue variable.
            assert not self.scaled and all(R not in f.free_symbols for f in
                                           [*self.eq.values(),*self.known,*self.goals])
            nonzero(X,rec['proof'],self)
            self.scaled=True
            self.sub(L,R*X,1)
        else:
            raise ValueError(op)

    def identity(self,rec,target):
        e=rec['power']
        assert type(e) is int and 1<=e<=20
        lhs=sum((poly(a)*self.eq[key] for key,a in rec['cofactors'].items()),sp.Integer(0))
        assert same(lhs,target**e), ('cofactor',target,lhs)

def check_closing(data,cell,faces):
    kind=data['kind']
    if kind!='exclude':
        mode,eq,gt=goal_domain(kind)
        assert cell.mode==mode and all(cell.on(f)==0 for f in eq)
        for f,w in zip(gt,data['domain_proofs'],strict=True):
            cell.verify(cell.vec(f),w,True)
    state=State(cell,faces,kind,data['strict'])
    for rec in data['steps']:
        state.step(rec)
    if kind=='exclude':
        target=poly(data['obstruction'])
        nonzero(target,data['nonzero'],state)
        state.identity(data['identities'][0],target)
        assert len(data['identities'])==1
    else:
        for rec,target in zip(data['identities'],state.goals,strict=True):
            state.identity(rec,target)
