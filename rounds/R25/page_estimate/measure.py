"""Measure project proofs: prose words, inline formulas, displayed rows and typeset pages.

typeset(pieces) converts Markdown (or passes LaTeX through) and compiles it with
pdflatex, so displayed formulas count with the space they really take.
Page: STYLE below. Links are reduced to their text, code blocks are dropped,
code spans are kept as text. Works in a scratch directory given by argv or TMP."""
import re, subprocess, pathlib, os, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
TMP = pathlib.Path(os.environ.get('PAGETMP', '/tmp/page_estimate'))
TMP.mkdir(parents=True, exist_ok=True)
STYLE = r'\documentclass[11pt]{amsart}'
PRE = STYLE + r'''
\usepackage{amsmath,amssymb,mathtools,bm,mathrsfs,tikz-cd}
\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}
\newcommand\curl{\operatorname{curl}}
\begin{document}\sloppy
'''
UNI = {'→':r'$\to$','−':'-','–':'--','—':'---','′':"'",'≤':r'$\le$','≥':r'$\ge$','≠':r'$\ne$','×':r'$\times$','·':r'$\cdot$',
 '∈':r'$\in$','√':r'$\surd$','⇒':r'$\Rightarrow$','⇔':r'$\Leftrightarrow$','∂':r'$\partial$','∇':r'$\nabla$','…':r'\ldots{}','“':'``','”':"''",'’':"'",'‘':'`','§':r'\S{}','∞':r'$\infty$','≈':r'$\approx$','±':r'$\pm$','∖':r'$\setminus$','∧':r'$\wedge$','∫':r'$\int$','∀':r'$\forall$','∃':r'$\exists$','ℝ':r'$\mathbb R$','ℂ':r'$\mathbb C$','ℤ':r'$\mathbb Z$'}
GREEK = dict(zip('αβγδεζηθικλμνξπρστυφχψωΓΔΘΛΞΠΣΦΨΩ', 'alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi pi rho sigma tau upsilon phi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Phi Psi Omega'.split()))
def text(s):
    out = []
    for c in s:
        if c in UNI: out.append(UNI[c])
        elif c in GREEK: out.append('$\\%s$' % GREEK[c])
        elif c in '#%&_{}': out.append('\\' + c)
        elif c == '^': out.append(r'\^{}')
        elif c == '~': out.append(r'\~{}')
        elif c == '\\': out.append(r'\textbackslash{}')
        elif ord(c) > 0x17f: out.append('x')
        else: out.append(c)
    return ''.join(out)
MATH = re.compile(r'(\$\$.*?\$\$|\$[^$]+?\$)', re.S)
def links(s): return re.sub(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\([^)]*\)', r'\1', s)
SUB = dict(zip('₀₁₂₃₄₅₆₇₈₉', '0123456789'))
MUNI = {'≠':r'\\ne ','≤':r'\\le ','≥':r'\\ge ','∈':r'\\in ','−':'-','·':r'\\cdot ','×':r'\\times ','→':r'\\to ','′':"'",'∨':r'\\vee ','∧':r'\\wedge ','⊆':r'\\subseteq ','∗':'*','★':r'\\star ','ᵢ':'_i','√':r'\\surd ','²':'^2','³':'^3','⁰':'^0'}
def mathfix(b):
    b = ''.join(MUNI.get(c, '_'+SUB[c] if c in SUB else '\\'+GREEK[c]+' ' if c in GREEK else c) for c in b)
    b = re.sub(r'\\tag\{([^}]*)\}', r'\\quad(\1)', b)
    return b
def md(s):
    s = re.sub(r'\\\((.*?)\\\)', r'$\1$', s, flags=re.S)
    s = re.sub(r'\\\[(.*?)\\\]', r'$$\1$$', s, flags=re.S)
    s = re.sub(r'^(~~~|```).*?^\1', '', s, flags=re.S | re.M)
    out = []
    for part in MATH.split(s):
        if part.startswith('$$'):
            b = re.sub(r'\n\s*\n', '\n', part[2:-2].strip())
            b = mathfix(b)
            out.append('\n\\[' + b + '\\]\n')
        elif part.startswith('$'): out.append(mathfix(part))
        else: out.append('\0' + part + '\0')
    s = ''.join(out)
    def prose(m):
        t = links(m.group(1)).replace('**', '').replace('`', '')
        t = re.sub(r'^\|[-:| ]+\|$', '', t, flags=re.M)
        t = re.sub(r'^\s*(#+)\s*', lambda k: '\n\x01', t, flags=re.M)
        t = re.sub(r'^\s*([*-]|\d+\.)\s+', '\n\n', t, flags=re.M)
        t = re.sub(r'^\|', '\n\n', t, flags=re.M)
        return text(t).replace('\x01', r'\medskip\noindent ')
    # links may contain math: strip link syntax first across math
    return re.sub('\0(.*?)\0', prose, s, flags=re.S)
def src(piece):
    f, a, b = piece
    L = (ROOT / f).read_text().splitlines()
    return '\n'.join(L[(a or 1) - 1:b or len(L)])
def strip_links_with_math(s):
    return re.sub(r'\]\([^)\s]*\)', ']', re.sub(r'\[([^\[\]]*)\]\([^)\s]*\)', r'\1', s))
def counts(s):
    s = re.sub(r'\\\((.*?)\\\)', r'$\1$', s, flags=re.S)
    s = re.sub(r'\\\[(.*?)\\\]', r'$$\1$$', s, flags=re.S)
    s = strip_links_with_math(re.sub(r'^(~~~|```).*?^\1', '', s, flags=re.S | re.M))
    disp = re.findall(r'\$\$(.*?)\$\$', s, re.S)
    rest = re.sub(r'\$\$.*?\$\$', ' ', s, flags=re.S)
    inl = re.findall(r'\$[^$]+\$', rest)
    prose = re.sub(r'\$[^$]+\$', ' ', rest)
    w = len(re.findall(r"[A-Za-z][A-Za-z'’-]*|\d+", prose))
    return w, len(inl), len(disp), sum(d.count('\\\\') + 1 for d in disp)
def typeset(items, name='m', raw=False, pre=PRE):
    """items: {key: source text}. Returns {key: pages}."""
    body = pre
    for k, s in items.items():
        t = s if raw else md(strip_links_with_math(s))
        body += '\\setcounter{page}{1}\n' + t + '\n\\par\\typeout{@@%s:\\thepage:\\the\\pagetotal:\\the\\textheight}\\newpage\n' % k
    (TMP / (name + '.tex')).write_text(body + '\\end{document}\n')
    subprocess.run(['pdflatex', '-interaction=nonstopmode', name + '.tex'], cwd=TMP, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    log = (TMP / (name + '.log')).read_text(errors='replace')
    r = {}
    for k, p, t, h in re.findall(r'@@([^:]+):(\d+):([\d.]+)pt:([\d.]+)pt', log):
        r[k] = int(p) - 1 + min(1, float(t) / float(h))
    r['_errors'] = len(re.findall(r'^! ', log, re.M))
    return r
if __name__ == '__main__':
    items = {}
    for a in sys.argv[1:]:
        f, _, r = a.partition(':'); x, _, y = r.partition('-')
        items[a.replace(':', '@').replace('_', '-')] = src((f, int(x) if x else None, int(y) if y else None))
    pg = typeset(items, 'cli')
    for k, s in items.items(): print(k, counts(s), round(pg.get(k, -1), 2))
    print('errors', pg['_errors'])
