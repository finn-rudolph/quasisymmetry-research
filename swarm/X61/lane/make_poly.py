"""Generate C evaluation of the supplied polynomial with aG=0."""
from pathlib import Path
import sympy as sp
from sympy.printing.c import C99CodePrinter

class PolynomialPrinter(C99CodePrinter):
    def _print_Pow(self, expr):
        if expr.exp.is_Integer and 0 <= expr.exp <= 8:
            a = self.parenthesize(expr.base, 50)
            return '(' + ('*'.join([a]*int(expr.exp)) or '1') + ')'
        return super()._print_Pow(expr)

def read_poly():
    source = Path('degenerate_axis.md').read_text().split('Phat = ')[1].split('```')[0].strip()
    return sp.sympify(source,locals={'aG':0,'I':sp.I})
if __name__=='__main__':
    expr=read_poly()
    red, val=sp.cse(expr,symbols=sp.numbered_symbols('z'))
    fmt=PolynomialPrinter().doprint
    Path('poly.inc').write_text('/* Generated from degenerate_axis.md by make_poly.py. */\n' +
            ''.join(f'const double complex {t} = {fmt(v)};\n' for t,v in red)
            + 'return '+fmt(val[0])+';\n')
