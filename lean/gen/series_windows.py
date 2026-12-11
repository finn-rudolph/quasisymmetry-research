"""Investigate sparse-window replay directly on the published Lean literals."""
from collections import Counter
from dataclasses import dataclass
from functools import cache
from math import gcd
from pathlib import Path
import argparse
import re
import sys

DATA = Path(__file__).resolve().parents[1] / "QS/Data"
TERM = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")
TOKEN = re.compile(r"[()]|\[|\]|,|⟨|⟩|-?\d+|[\w.]+")
GROUP = {"(": ")", "[": "]", "⟨": "⟩"}

def parse(s):
    s = TERM.sub(lambda m: f'({(int(m[2]) if m[1]=="ofNat" else -1-int(m[2]))},{m[3]})', s)
    tokens = TOKEN.findall(s)
    i = 0
    def node():
        nonlocal i
        v = tokens[i]
        i += 1
        if v not in GROUP:
            return int(v) if v.lstrip("-").isdigit() else v
        parts = []
        while tokens[i] != GROUP[v]:
            if tokens[i] == ",":
                i += 1
            else:
                parts.append(node())
        i += 1
        if v == "(" and len(parts) == 1:
            return parts[0]
        return tuple(parts)
    return node()

@dataclass(frozen=True)
class Poly:
    terms: tuple
    den: int

    def neg(self):
        return Poly(tuple((-c,m) for c,m in self.terms), self.den)
    def scale(self, s):
        if s == 0:
            return ZERO
        return Poly(tuple((s*c,m) for c,m in self.terms),self.den)
    def add(self,q):
        if not self.terms: return q
        if not q.terms: return self
        g = gcd(self.den, q.den)
        a,b = q.den // g, self.den // g
        terms = {m:a*c for c,m in self.terms}
        for c,m in q.terms:
            terms[m] = terms.get(m,0) + b*c
        return Poly(tuple((terms[m],m) for m in sorted(terms) if terms[m]),self.den*a)
    def mul(self,q):
        terms = {}
        for c,m in self.terms:
            for d,n in q.terms:
                terms[m+n] = terms.get(m+n,0)+c*d
        return Poly(tuple((terms[m],m) for m in sorted(terms) if terms[m]),self.den*q.den)
ZERO = Poly((),1)
ONE = Poly(((1,0),),1)

@dataclass(frozen=True)
class Window:
    terms: tuple
    cut: int | None
    def bound(self):
        return lower(self.terms[0][0] if self.terms else None,self.cut)
    def add(self,b):
        cut=lower(self.cut,b.cut)
        ts=dict(b.terms)
        for i,p in self.terms:
            ts[i]=p.add(ts.get(i,ZERO))
        return window(ts,cut)
    def neg(self):
        return Window(tuple((i,p.neg()) for i,p in self.terms),self.cut)
    def mul(self,b):
        cut=lower(plus(self.cut,b.bound()),plus(b.cut,self.bound()))
        ts={}
        for i,p in self.terms:
            for j,q in b.terms:
                if cut is not None and i+j>=cut: continue
                k=i+j
                prod=p.mul(q).add(ts.get(k,ZERO))
                if prod.terms: ts[k]=prod
                else: ts.pop(k,None)
        return window(ts,cut)
    def dp(self):
        return Window(tuple((i-1,p.scale(i)) for i,p in self.terms if i),plus(self.cut,-1))
    def size(self):
        return sum(len(p.terms) for i,p in self.terms)

def plus(a,b):
    return a+b if a is not None and b is not None else None
def lower(a,b):
    return b if a is None else a if b is None else min(a,b)
def window(ts,cut):
    return Window(tuple((i,p) for i,p in sorted(ts.items()) if p.terms and (cut is None or i<cut)),cut)
def single(i,p):
    return window({i:p},None)
def poly(val):
    if val==".zero": return ZERO
    if val==".one": return ONE
    return Poly(*val)
def win(val):
    if val[0]==".single":
        return single(val[1],poly(val[2]))
    terms, order, *tail = val
    return Window(tuple((i,poly(p)) for i,p in terms),tail[0] if order=="some" else None)

class Chart:
    def __init__(self, key):
        self.key=key
        self.defs={}
        self.witnesses={}
        src=(DATA/(key+".lean")).read_text()
        for name, typ, rhs in re.findall(r"^def (\w+) : (Expr|List Expr|List Window) :=\s*(.*?)(?=\n\n)", src,re.M|re.S):
            self.defs[name]=parse(rhs)
        self.inputs=[win(w) for w in self.defs['inputs']]
        self.speed=self.eval(self.defs['speed'])
    @cache
    def eval(self,expr):
        if isinstance(expr,str):
            if expr==".parameter":
                return single(1,ONE)
            return self.eval(self.defs[expr])
        op,*args=expr
        if op==".twist":
            minus,k,s,b=args
            sig=self.eval(s)
            sig=sig.neg() if minus=="true" else sig
            w=self.eval(b)
            for _ in range(k):
                w=w.dp().mul(self.speed).add(sig.mul(w))
            return w
        x=args[0]
        if op==".input": return self.inputs[x]
        if op==".coeff": return single(0,poly(x))
        if op==".inv": return win(args[1])
        a=self.eval(x)
        if op==".neg": return a.neg()
        if op==".deriv": return a.dp().mul(self.speed)
        y=args[1]
        if op==".cut": return window(dict(a.terms),lower(y,a.cut))
        if op==".pow":
            w=single(0,ONE)
            for _ in range(y): w=w.mul(a)
            return w
        b=self.eval(y)
        if op==".mul": return a.mul(b)
        if op==".add": return a.add(b)
        raise ValueError(op)

if __name__=="__main__":
    c=Chart(sys.argv[1])
    for name in sys.argv[2:] or [n for n in c.defs if n.startswith('chart_')]:
        w=c.eval(name)
        print(name,w.cut,[(i,len(p.terms),p.den.bit_length()) for i,p in w.terms],flush=True)
