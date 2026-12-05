"""Maximal-centre fixed-profile residue equations. All arithmetic is rational."""
from pathlib import Path
import sys
from functools import lru_cache

from flint import fmpq as Q, fmpq_mpoly_ctx

from maximal import layers, NAMES

names = ('A','B','r','u','v','z','b','hF','omG','lFF','lGG','mFFG','mFGG','mGGG')
K = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, K.gens()))
A,B,r,u,v,z,b,h,o,lff,lgg,mffg,mfgg,mggg = K.gens()
zero,one = K.constant(0),K.constant(1)


def strip(f, indices=(0,1,2)):
    if not f:
        return f
    powers = [min(e[i] for e, a in f.terms()) if i in indices else 0 for i in range(len(names))]
    return f // K.from_dict({tuple(powers):Q(1)})


class Maximal:
    def __init__(self):
        raw = dict(layers())
        self.weights = {key: min(ls) for key,ls in raw.items()}
        self.raw = {key: ls[min(ls)] for key,ls in raw.items()}
        # H40 has a profile-only, more singular layer. Specialize it before the next face.
        assert str(self.raw['H40']) == '-8*x^4*lGG - 2*x^4*mFGG'
        self.raw['H40'] = raw['H40'][self.weights['H40']+1]
        self.weights['H40'] += 1
        self.v2 = (-z-2*u*v-(u+v)*Q(1,2)
                   +((u+3)*B+(v+3)*A+2*h*o*r*A*B)*Q(1,8))
        self.field = {0:(3-u)*A,1:(3-v)*B,2:-3*r,3:z+u-u*u,4:self.v2+v-v*v}
        # Here z = [(D^2 c)/(c x^2)]. Find E z from W11.
        self.field[5] = zero
        p0 = self.row('L4_W11')
        self.field[5] = one
        p1 = self.row('L4_W11') - p0
        assert len(p1) == 1, p1
        self.field[5] = -p0 // p1
        assert self.row('C3') == self.row('L4_W11') == zero

    def E(self, f):
        return sum((f.derivative(i)*v for i,v in self.field.items()), zero)

    def jets(self,jmax):
        cj,dj=[one],[one]
        for j in range(jmax):
            cj.append(self.E(cj[-1])+(u-j)*cj[-1])
            dj.append(self.E(dj[-1])+(v-j)*dj[-1])
        return cj,dj

    def row(self,key):
        f=self.raw[key]
        terms=[]
        for ex,co in f.terms():
            factors=[]
            coeff=K.constant(co)
            p=ex[1]
            for var,exp in zip(NAMES[2:],ex[2:]):
                if exp==0: continue
                if var.startswith(('s','y')):
                    j=int(var[1:] or 0)
                    factors += [(var[0],j)]*exp
                    p+=(j-1)*exp
                else:
                    coeff *= g[var]**exp
            terms.append((p,tuple(factors),coeff))
        low=min(p for p,fs,co in terms)
        count=max(len(fs) for p,fs,co in terms)
        maxj=max((j for p,fs,co in terms for sg,j in fs),default=0)
        cj,dj=self.jets(maxj)
        @lru_cache(None)
        def prod(fs):
            if not fs:
                return one
            sg,j=fs[-1]
            sign=1 if sg=='s' else -1
            return prod(fs[:-1])*(B*cj[j]+sign*A*dj[j])
        return sum((r**(p-low)*(A*B)**(count-len(fs))*co*prod(fs) for p,fs,co in terms),zero)

    def equations(self):
        return {key:strip(self.row(key)) for key in self.raw}


def main():
    m=Maximal()
    print('Coordinates A=1/(rc), B=1/(rd), u=Ec/c, v=Ed/d, z=(E^2-E)c/c.')
    for name,f in m.equations().items():
        print(name, 'weight',m.weights[name],'terms',len(f), 'degrees',f.degrees() if f else '-',flush=True)
        if f:
            print('  factors',[(len(k),j,str(k) if len(k)<15 else 'long') for k,j in f.factor()[1]],flush=True)
    print('complete')

if __name__=='__main__':
    main()
