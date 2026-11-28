"""Stacks Project (offline): a local mirror, parsed into tagged statements, with keyword search.

The rule "do not prove what is standard" (rules/COMMON.md, Standards) asks for precise Stacks citations; lanes without
network cite tags from memory, and some are wrong. This module answers, offline: what does tag 00IA say, and which tag
states "a valuation ring dominating a local ring"?

The mirror: external/stacks-project, a `git clone --depth 1` of https://github.com/stacks/stacks-project (never
committed: /external/ is in .gitignore); qslib/stacks_version.txt records its commit and date. The index is a JSON
file next to it, external/stacks_index.json, rebuilt by itself when the mirror's commit or this file changes (the one
disk cache of qslib, outside git). Environment: STACKS_MIRROR, STACKS_INDEX override the two paths. No network.

What is parsed. Every chapter of the Makefile's LIJST (115 .tex files; verbatim blocks and comments removed):
    statements  lemma proposition theorem definition remark remarks example situation exercise: kind, \\label, the
                optional name ([Nakayama's lemma]), the body up to \\end (the proof that follows is NOT part of it),
                with slogan / reference / history split off; chapter (file stem, \\title), enclosing \\section, line
    sections    \\section, \\subsection (and the chapter's own phantom label): title and the text before the first
                statement (searched only with kinds=('section', ...))
    equations, items   labelled \\begin{equation}/eqnarray and \\item: text, the statement (or the proof's statement)
                that contains them; resolved by tag() and label(), not searched
Tags: tags/tags, lines "TAG,full_label" with full_label = file stem + "-" + local label. Numbers ("Lemma 10.50.2") are
COMPUTED from the source as LaTeX would (all theorem kinds and \\subsection share the subsection counter; equations
are numbered within it): they match the website for the mirror's commit; tags never change, numbers can. Cite tags.

Search: BM25F (k1 = 1.2; b = 0.75 on the statement, the only length-normalized field) over cleaned tokens (LaTeX
formatting stripped, command names such as \\Spec or \\otimes kept as words, single letters and stopwords dropped, a
light suffix stemmer: valuations ~ valuation, dominating ~ dominate), with field weights statement 1, slogan 1.5,
section title 1, label words 2, name 3; a query word also matches the words it begins (hensel -> henselian, weight
0.7), and adjacent query words adjacent in the statement earn a bonus. It is keyword search: try several
formulations, and use the words Stacks uses ("quasi-compact", "finite presentation", "Noetherian"). Textbooks are
not covered.

Public functions:
    search(query, k=10, kinds=None, chapter=None)  -> list[Hit]   Hit.entry (Entry), Hit.score; kinds None = the
                                                   statement kinds but exercise ('all': with sections); chapter: stem
                                                   or title (or a list)
    tag(tag) -> Entry | None                       a tag ('00IA', 'Tag 00ia'); None if the mirror has no such tag
    label(label, chapter=None) -> Entry | None     a full label ('algebra-lemma-dominate'), or a local one with chapter
    find_tags(text) -> list[(line, tag)]           the citations: tag-like tokens (0XXX) within CITE_GAP = 200
                                                   characters of the word Stacks or Tag (before or after, across
                                                   lines) or of another citation; scan_tags(text) -> [(line, tag,
                                                   cited)] lists every tag-like token
    load(mirror=None, index=None, rebuild=False) -> StacksIndex     the index (built when stale); cached per paths
    build(mirror=None, index=None) -> StacksIndex  parse the mirror and write the index
    parse_chapter(text, stem, number=None) -> list[dict]           the parser on one file's text (tests)
    tokens(tex) -> list[str]                       the cleaned, stemmed search tokens of a LaTeX fragment
    Entry.url, Entry.title ('Lemma 10.50.2'), Entry.first_lines(n), Entry.text() (full, for printing), Entry.refs
    (the labels a statement \\refs, with their tags), readable(tex) (lists as (1), (2): for display)
Command line:  python -m qslib.stacks search "<words>" [-k N] [--kind lemma[,theorem]] [--chapter algebra] [-l LINES]
               | tag TAG... [--short] | label LABEL [--chapter C] | check [--all] FILE... | build | info
               (also swarm/sw stacks ...). check prints each citation (find_tags) with its statement, then per
               file the number of citations found and resolved and the lines of tag-like tokens not near
               Stacks / Tag; --all resolves every tag-like token (scan_tags). Exit status: 0 found; 1 a tag or
               label not found, or `check` met a citation that is not a tag (with --all: any tag-like token);
               2 usage or no mirror and no index.

Evidence level: a lookup shows the mirror's own text for the tag (exact, for the mirror's commit). A search hit is a
suggestion: read the statement and its hypotheses before citing. The parser does not expand macros; a \\ref is
listed (Entry.refs), not inlined; the statement of a definition or remark is its whole body.
Only the standard library is needed.
"""
from __future__ import annotations

import argparse
import bisect
import dataclasses
import functools
import hashlib
import json
import math
import os
import re
import sys
import textwrap
import time
from pathlib import Path

__all__ = ["Entry", "Hit", "StacksIndex", "MirrorMissing", "search", "tag", "label", "find_tags", "scan_tags", "load",
           "build", "parse_chapter", "tokens", "stem", "readable", "STATEMENT_KINDS", "URL", "CITE_GAP"]

FORMAT = 1
URL = "https://stacks.math.columbia.edu/tag/"
STATEMENT_KINDS = ("lemma", "proposition", "theorem", "definition", "remark", "remarks", "example", "situation",
                   "exercise")
SECTION_KINDS = ("chapter", "section", "subsection")
LOOKUP_KINDS = ("equation", "item")
K1, B = 1.2, 0.75
# BM25F field weights; only the statement is length-normalized (the other fields are a few words)
W_STATEMENT, W_SLOGAN, W_SECTION, W_LABEL, W_NAME = 1.0, 1.5, 1.0, 2.0, 3.0
RERANK = 300            # candidates that get the adjacency bonus
PREFIX_WEIGHT = 0.7     # a query word matching an indexed word it is a prefix of (hensel -> henselian)
PREFIX_MAX = 30
ADJ_BONUS = 0.5         # times the mean idf of an adjacent query pair found adjacent in the statement

_REPO = Path(__file__).resolve().parent.parent


class MirrorMissing(FileNotFoundError):
    """Neither the mirror nor an index is present: clone the mirror (qslib/README.md, "Stacks Project (offline)")."""


def default_mirror() -> Path:
    """The mirror's directory: $STACKS_MIRROR, else external/stacks-project in the repository."""
    return Path(os.environ.get("STACKS_MIRROR") or _REPO / "external" / "stacks-project")


def default_index() -> Path:
    """The index file: $STACKS_INDEX, else external/stacks_index.json in the repository (outside git)."""
    return Path(os.environ.get("STACKS_INDEX") or _REPO / "external" / "stacks_index.json")


# ---------------------------------------------------------------------------------------------------------------------
# cleaning and tokens
# ---------------------------------------------------------------------------------------------------------------------

_STOP = frozenset("""a an the of and or be is are was were been let then if iff that this these those for in to with
we on as by at it its from which there their such some any all also not no but so than into via has have had our us
one may can will each where when what who whose how do does say said given see""".split())
# command names that only format: dropped (their braces' content stays)
_FORMAT_CMDS = frozenset("""text textit textbf textrm textsf texttt emph it bf rm sf tt sl sc em mathrm mathit mathbf
mathsf mathtt mathcal mathfrak mathbb mathscr boldsymbol operatorname mbox hbox vbox noindent medskip smallskip bigskip
left right big Big bigg Bigg bigl bigr Bigl Bigr biggl biggr quad qquad xymatrix ar begin end item label displaystyle
textstyle scriptstyle ldots cdots dots vdots ddots cdot hfill vspace hspace newline linebreak footnote phantom
phantomsection underline overline widetilde tilde hat widehat bar check vec nolinebreak kern mathop mathbin mathrel
limits nolimits prime enskip thinspace colon mid ref eqref cite hyperref url href S ss ell xrightarrow xleftarrow
longrightarrow rightarrow leftarrow longleftarrow mapsto longmapsto to in""".split())
_HYPERREF = re.compile(r"\\hyperref\s*\[[^\]]*\]")
_DROP_WITH_ARG = re.compile(r"\\(?:label|ref|eqref|url|input)\s*\{[^}]*\}|\\cite\s*(?:\[[^\]]*\])?\s*\{[^}]*\}")
_ACCENT = re.compile(r"\\[\'\"`^~=.]\s*\{?\s*([A-Za-z])\}?")
_ARROW = re.compile(r"\\ar\b\s*(?:@\{[^}]*\}|@[^\s\[]*)?\s*(?:\^\{[^}]*\}|_\{[^}]*\}|\^[^\s\[]|_[^\s\[])*\s*\[[^\]]*\]")
_CMD = re.compile(r"\\([A-Za-z]+)")
_WORD = re.compile(r"[a-z0-9]+")
_SUFFIXES = (("izations", "iz"), ("ization", "iz"), ("isations", "iz"), ("isation", "iz"), ("ations", "at"),
             ("ation", "at"), ("nesses", ""), ("ness", ""), ("ities", ""), ("ity", ""))


def stem(word: str) -> str:
    """A light suffix stemmer for search (not linguistics): consistent, so that the forms of one word agree
    (valuation, valuations -> valuat; dominate, dominating, dominates -> dominat; flatness -> flat)."""
    w = word
    if len(w) <= 3 or w.isdigit():
        return w
    for suf, rep in _SUFFIXES:
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[: len(w) - len(suf)] + rep
            break
    if w.endswith("sses"):
        w = w[:-2]
    elif w.endswith("ies") and len(w) > 4:
        w = w[:-3] + "y"
    elif w.endswith("s") and not w.endswith(("ss", "us", "is")) and len(w) > 3:
        w = w[:-1]
    for suf in ("ing", "ed"):
        if w.endswith(suf):
            base = w[: -len(suf)]
            if len(base) >= 3 and re.search(r"[aeiouy]", base):
                w = base
                if len(w) >= 3 and w[-1] == w[-2] and w[-1] not in "aeiouylsz":
                    w = w[:-1]
            break
    if w.endswith("ly") and len(w) > 5:
        w = w[:-2]
    if w.endswith("e") and len(w) > 4:
        w = w[:-1]
    return w


def tokens(tex: str) -> list[str]:
    """The search tokens of a LaTeX fragment: \\label, \\ref, \\cite and accents removed, formatting commands dropped
    (their arguments kept), other command names kept as words (\\Spec -> spec, \\otimes -> otimes), lower case, split
    at non-alphanumerics, single characters and stopwords dropped, stemmed. Order is kept (for the adjacency bonus)."""
    s = _HYPERREF.sub(" ", tex)
    s = _DROP_WITH_ARG.sub(" ", s)
    s = _ACCENT.sub(r"\1", s)
    s = _ARROW.sub(" ", s)
    s = _CMD.sub(lambda m: " " if m.group(1) in _FORMAT_CMDS else " " + m.group(1) + " ", s)
    out = []
    for w in _WORD.findall(s.lower()):
        if len(w) < 2 or w in _STOP:
            continue
        out.append(stem(w))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# parsing
# ---------------------------------------------------------------------------------------------------------------------

_COMMENT = re.compile(r"(^|[^\\])((?:\\\\)*)%.*$", re.M)
_VERBATIM = re.compile(r"\\begin\{verbatim\}.*?\\end\{verbatim\}", re.S)
_VERB = re.compile(r"\\verb\*?([^A-Za-z\s])(.*?)\1")
_TOKEN = re.compile(r"\\(begin|end)\s*\{([A-Za-z*]+)\}|\\(section|subsection|subsubsection)\b\s*\*?|"
                    r"\\label\s*\{([^}]*)\}|\\item\b|\\title\s*(?=\{)")
_SUB_BLOCKS = re.compile(r"\\begin\{(slogan|reference|history)\}(.*?)\\end\{\1\}", re.S)
_LABEL_ANY = re.compile(r"\\label\s*\{[^}]*\}")


def _blank(m: re.Match) -> str:
    return re.sub(r"[^\n]", " ", m.group(0))


def _strip_source(text: str) -> str:
    """Comments and verbatim material replaced by blanks; line structure and offsets of everything else kept."""
    text = _COMMENT.sub(lambda m: m.group(1) + m.group(2) + " " * (len(m.group(0)) - len(m.group(1) + m.group(2))),
                        text)
    text = _VERBATIM.sub(_blank, text)
    text = _VERB.sub(_blank, text)
    return text


def _balanced(text: str, pos: int, open_: str, close: str) -> tuple[str, int] | None:
    """If text[pos] (after blanks) opens a group, its content and the index after it; braces nest inside []."""
    i = pos
    while i < len(text) and text[i] in " \t":
        i += 1
    if i >= len(text) or text[i] != open_:
        return None
    depth, brace, j = 0, 0, i
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if open_ == "[":
            if c == "{":
                brace += 1
            elif c == "}":
                brace -= 1
            elif brace == 0 and c == "[":
                depth += 1
            elif brace == 0 and c == "]":
                depth -= 1
                if depth == 0:
                    return text[i + 1: j], j + 1
        else:
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    return text[i + 1: j], j + 1
        j += 1
    return None


def _tidy(tex: str) -> str:
    """A body for display: own labels removed, blank edge lines dropped, common indentation removed."""
    tex = _LABEL_ANY.sub("", tex)
    lines = [ln.rstrip() for ln in tex.split("\n")]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    out, blank = [], False
    for ln in textwrap.dedent("\n".join(lines)).split("\n"):
        if not ln.strip():
            if not blank:
                out.append("")
            blank = True
        else:
            out.append(ln)
            blank = False
    return "\n".join(out)


def parse_chapter(text: str, stem: str, number: int | None = None) -> list[dict]:
    """Parse one chapter's LaTeX source into entry dicts (one per labelled object, plus unlabelled statements).

    text: the file's content; stem: the file stem (the chapter's name in labels and tags); number: the chapter's
    number in the book (None: numbers are not computed). Each dict has: kind, label (full: stem-local, or None),
    chapter, line (1-based, of the \\begin or the \\section), number (str or None), section (title of the enclosing
    \\section), name, statement (raw LaTeX, comments and own label removed; for sections: the text before the first
    statement; equations, items: their text), slogan, reference, history, parent (full label of the statement that
    contains an equation or item, or whose proof does), and for kind 'chapter' the \\title as name.
    Does not check: anything about the mathematics; macros are not expanded."""
    src = _strip_source(text)
    line_starts = [0]
    for m in re.finditer("\n", src):
        line_starts.append(m.end())

    def line_of(pos: int) -> int:
        lo, hi = 0, len(line_starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if line_starts[mid] <= pos:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1

    def num(*parts) -> str | None:
        if number is None or any(p is None for p in parts):
            return None
        return ".".join(str(p) for p in (number,) + parts)

    entries: list[dict] = []
    title = None
    sec, sub, eq = 0, 0, 0
    section_title = ""
    cur_stmt = None          # the open statement entry (dict), with its body start
    cur_proof_parent = None  # full label of the statement whose proof is open
    last_stmt = None         # the last closed statement (its proof follows)
    open_envs: list[tuple[str, int, dict | None]] = []   # (name, position after \begin, entry or None)
    last_section = None      # the last \section / \subsection entry (for its \label)
    last_item = None         # position after the last \item (for item labels)
    chapter_entry = {"kind": "chapter", "label": None, "chapter": stem, "line": 1, "number": num(), "section": "",
                     "name": None, "statement": "", "slogan": None, "reference": None, "history": None, "parent": None}

    def new(kind, pos, **kw) -> dict:
        e = {"kind": kind, "label": None, "chapter": stem, "line": line_of(pos), "number": None,
             "section": section_title, "name": None, "statement": "", "slogan": None, "reference": None,
             "history": None, "parent": None}
        e.update(kw)
        entries.append(e)
        return e

    for m in _TOKEN.finditer(src):
        be, env, secword, lab = m.group(1), m.group(2), m.group(3), m.group(4)
        if m.group(0).startswith("\\title"):
            g = _balanced(src, m.end(), "{", "}")
            if g and title is None:
                title = " ".join(g[0].split())
                chapter_entry["name"] = title
            continue
        if secword:
            g = _balanced(src, m.end(), "{", "}")
            if g is None:
                continue
            t = " ".join(g[0].split())
            if secword == "section":
                sec, sub, eq = sec + 1, 0, 0
                section_title = t
                last_section = new("section", m.start(), number=num(sec), name=t, section=t)
            elif secword == "subsection":
                sub, eq = sub + 1, 0
                last_section = new("subsection", m.start(), number=num(sec, sub), name=t)
            else:
                continue        # \subsubsection: not numbered with the statements, never labelled in the source
            last_section["_body"] = g[1]
            last_item = None
            continue
        if be == "begin":
            if env in STATEMENT_KINDS:
                sub, eq = sub + 1, 0
                pos = m.end()
                name = None
                g = _balanced(src, pos, "[", "]")
                if g is not None:
                    name, pos = " ".join(g[0].split()), g[1]
                cur_stmt = new(env, m.start(), number=num(sec, sub), name=name)
                open_envs.append((env, pos, cur_stmt))
                last_item = None
            elif env == "proof":
                cur_proof_parent = last_stmt["label"] if last_stmt else None
                open_envs.append((env, m.end(), None))
            elif env == "equation":
                eq = eq + 1 if eq is not None else None
                e = new("equation", m.start(), number=num(sec, sub, eq))
                open_envs.append((env, m.end(), e))
            elif env == "eqnarray":
                e = new("equation", m.start(), number=num(sec, sub, eq + 1) if eq is not None else None)
                open_envs.append((env, m.end(), e))
            else:
                open_envs.append((env, m.end(), None))
            continue
        if be == "end":
            # close the innermost open environment of that name (unbalanced sources: skip what is left open inside)
            for k in range(len(open_envs) - 1, -1, -1):
                if open_envs[k][0] == env:
                    name, start, e = open_envs[k]
                    del open_envs[k:]
                    break
            else:
                continue
            body = src[start: m.start()]
            if env in STATEMENT_KINDS and e is not None:
                for sm in _SUB_BLOCKS.finditer(body):
                    e[sm.group(1)] = _tidy(sm.group(2))
                e["statement"] = _tidy(_SUB_BLOCKS.sub("", body))
                last_stmt, cur_stmt = e, None
            elif env == "proof":
                cur_proof_parent = None
            elif env in ("equation", "eqnarray") and e is not None:
                e["statement"] = _tidy(body)
                if env == "eqnarray":
                    rows = [r for r in re.split(r"\\\\", body) if r.strip()]
                    n = sum(1 for r in rows if not re.search(r"\\(nonumber|notag)\b", r))
                    eq = eq + n if eq is not None else None
            continue
        if m.group(0).startswith("\\item"):
            last_item = m.end()
            continue
        if lab is not None:
            local = lab.strip()
            full = stem + "-" + local
            prefix = local.split("-", 1)[0]
            container = cur_stmt["label"] if cur_stmt is not None else cur_proof_parent
            if prefix in STATEMENT_KINDS and cur_stmt is not None and cur_stmt["label"] is None:
                cur_stmt["label"] = full
            elif local == "section-phantom":
                chapter_entry["label"] = full
                chapter_entry["line"] = line_of(m.start())
            elif prefix in ("section", "subsection") and last_section is not None and last_section["label"] is None:
                last_section["label"] = full
            elif prefix == "equation":
                inner = [x for x in open_envs if x[0] in ("equation", "eqnarray")]
                if inner and inner[-1][2] is not None and inner[-1][2]["label"] is None:
                    inner[-1][2]["label"] = full
                    inner[-1][2]["parent"] = container
                else:
                    new("equation", m.start(), label=full, parent=container)
            elif prefix == "item":
                start = last_item if last_item is not None else m.end()
                nxt = re.compile(r"\\item\b|\\end\{(?:enumerate|itemize|description)\}").search(src, m.end())
                stop = min(nxt.start() if nxt else len(src), m.end() + 1500)
                new("item", m.start(), label=full, parent=container, statement=_tidy(src[start: stop]))
            else:
                new(prefix or "other", m.start(), label=full, parent=container)
    # section texts: from the title to the first statement or the next section, at most 1500 characters
    starts = sorted(set(m.start() for m in re.finditer(
        r"\\begin\{(?:%s)\}|\\(?:sub)?section\b" % "|".join(STATEMENT_KINDS), src)))
    for e in entries:
        if e["kind"] in ("section", "subsection") and "_body" in e:
            b = e.pop("_body")
            i = bisect.bisect_left(starts, b)
            stop = starts[i] if i < len(starts) else len(src)
            e["statement"] = _tidy(src[b: min(stop, b + 1500)])
    chapter_entry["statement"] = title or ""
    return [chapter_entry] + entries


def chapter_list(mirror: Path) -> list[str]:
    """The chapters in book order: the Makefile's LIJST, else every .tex file of the mirror (sorted)."""
    mk = mirror / "Makefile"
    if mk.exists():
        m = re.search(r"^LIJST\s*=((?:.*\\\n)*.*)$", mk.read_text(errors="replace"), re.M)
        if m:
            stems = m.group(1).replace("\\\n", " ").split()
            if stems:
                return stems
    return sorted(p.stem for p in mirror.glob("*.tex"))


def read_tags(path: Path) -> dict[str, str]:
    """tags/tags as {tag: full label} (comment lines '#' skipped)."""
    out = {}
    for ln in path.read_text(errors="replace").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#") or "," not in ln:
            continue
        t, lab = ln.split(",", 1)
        out[t.strip().upper()] = lab.strip()
    return out


def mirror_commit(mirror: Path) -> str | None:
    """The mirror's HEAD commit, read from .git without running git (None if not a git checkout)."""
    g = mirror / ".git"
    try:
        head = (g / "HEAD").read_text().strip()
        if not head.startswith("ref:"):
            return head
        ref = head.split(None, 1)[1]
        p = g / ref
        if p.exists():
            return p.read_text().strip()
        for ln in (g / "packed-refs").read_text().splitlines():
            if ln.endswith(" " + ref):
                return ln.split()[0]
    except OSError:
        return None
    return None


def _code_key() -> str:
    return "%d:%s" % (FORMAT, hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16])


# ---------------------------------------------------------------------------------------------------------------------
# the index
# ---------------------------------------------------------------------------------------------------------------------

@dataclasses.dataclass(frozen=True)
class Entry:
    """One labelled object of the mirror. statement is raw LaTeX (comments, own \\label removed); number is computed
    from the source (see the module docstring); tag is None for a label not (yet) in tags/tags."""
    tag: str | None
    label: str | None
    kind: str
    chapter: str
    chapter_title: str
    number: str | None
    section: str
    name: str | None
    line: int
    statement: str
    slogan: str | None = None
    reference: str | None = None
    history: str | None = None
    parent: str | None = None
    refs: tuple = ()

    @property
    def url(self) -> str | None:
        return URL + self.tag if self.tag else None

    @property
    def title(self) -> str:
        """'Lemma 10.50.2', 'Section 10.50', 'Equation (10.50.2.1)'."""
        word = {"remarks": "Remarks"}.get(self.kind, self.kind.capitalize())
        if not self.number:
            return word
        return "%s (%s)" % (word, self.number) if self.kind == "equation" else "%s %s" % (word, self.number)

    def first_lines(self, n: int = 3, width: int = 110) -> list[str]:
        """The statement for a glance: lists as (1), (2) / (a), (b), whitespace collapsed, wrapped at width; the
        first n lines ('...' if cut). The math stays LaTeX."""
        text = readable(self.statement or "")
        lines = textwrap.wrap(text, width) or [""]
        if len(lines) > n:
            lines = lines[:n]
            lines[-1] += " ..."
        return lines

    def heading(self) -> str:
        where = self.chapter + (" (%s)" % self.chapter_title if self.chapter_title else "")
        if self.section and self.kind not in ("section", "chapter"):
            where += ", section " + self.section
        name = " [%s]" % self.name if self.name and self.kind not in ("section", "subsection", "chapter") else ""
        if self.kind in ("section", "subsection", "chapter") and self.name:
            name = ": " + self.name
        return "%s  %s%s  %s" % (self.tag or "(no tag)", self.title, name, where)

    def text(self, mirror: Path | None = None) -> str:
        """Everything about the entry, for printing: heading, label, source line, slogan, the full statement, the
        reference and history blocks, the containing statement of an equation or item, the URL."""
        src = "%s.tex:%d" % (self.chapter, self.line)
        if mirror is not None:
            src = str(Path(mirror) / src)
        out = [self.heading(), "label %s   source %s" % (self.label or "-", _display(src))]
        if self.parent:
            out.append("inside %s" % self.parent)
        if self.slogan:
            out.append("slogan: " + " ".join(self.slogan.split()))
        out += ["", self.statement or "(empty)", ""]
        if self.reference:
            out.append("reference: " + " ".join(self.reference.split()))
        if self.history:
            out.append("history: " + " ".join(self.history.split()))
        if self.refs:
            out.append("refers to: " + "; ".join(self.refs))
        if self.url:
            out.append(self.url)
        return "\n".join(out)


_LIST = re.compile(r"\\(begin|end)\{(enumerate|itemize|description)\}(?:\s*\[[^\]]*\])?|\\item\b(?:\s*\[([^\]]*)\])?|"
                   r"\\(?:noindent|medskip|smallskip|bigskip)\b")


def readable(tex: str) -> str:
    """One line of LaTeX for reading: enumerate / itemize markers replaced by (1), (2) (nested: (a), (b)),
    \\noindent and skips dropped, whitespace collapsed."""
    stack: list[list] = []
    out, pos = [], 0
    for m in _LIST.finditer(tex):
        out.append(tex[pos: m.start()])
        pos = m.end()
        if m.group(1) == "begin":
            stack.append([m.group(2), 0])
        elif m.group(1) == "end":
            if stack:
                stack.pop()
        elif m.group(0).startswith("\\item"):
            if m.group(3) is not None:
                out.append(" " + m.group(3) + " ")
            elif stack and stack[-1][0] == "enumerate":
                stack[-1][1] += 1
                k = stack[-1][1]
                depth = sum(1 for x in stack if x[0] == "enumerate")
                mark = str(k) if depth == 1 else (chr(96 + k) if k <= 26 else str(k))
                out.append(" (%s) " % mark)
            else:
                out.append(" - ")
        out.append(" ")
    out.append(tex[pos:])
    return " ".join("".join(out).split())


@dataclasses.dataclass(frozen=True)
class Hit:
    entry: Entry
    score: float


def _display(path: str) -> str:
    home = os.path.expanduser("~")
    try:
        rel = os.path.relpath(path, _REPO)
        if not rel.startswith(".."):
            return rel
    except ValueError:
        pass
    return "~" + path[len(home):] if path.startswith(home + os.sep) else path


class StacksIndex:
    """The loaded index: entries, tag and label maps, BM25 postings (decoded per query word)."""

    def __init__(self, data: dict, mirror: Path | None = None, path: Path | None = None):
        self.data = data
        self.mirror = mirror
        self.path = path
        self.chapters = {c["stem"]: c for c in data["chapters"]}
        self._entries = data["entries"]
        self._by_tag = {}
        self._by_label = {}
        for i, e in enumerate(self._entries):
            if e.get("tag"):
                self._by_tag[e["tag"]] = i
            if e.get("label"):
                self._by_label[e["label"]] = i
        s = data["search"]
        self._docs = s["docs"]               # entry index of each searchable document
        self._postings = s["postings"]       # word -> "doc:tf doc:tf ..." (tf: the weighted, normalized frequency)
        self._seq = s["seq"]                 # statement tokens of each document, space-joined
        self._decoded: dict[str, dict[int, float]] = {}
        self._vocab: list[str] | None = None

    def __len__(self) -> int:
        return len(self._entries)

    def entry(self, i: int) -> Entry:
        e = self._entries[i]
        ch = self.chapters.get(e["chapter"], {})
        return Entry(tag=e.get("tag"), label=e.get("label"), kind=e["kind"], chapter=e["chapter"],
                     chapter_title=ch.get("title") or "", number=e.get("number"), section=e.get("section") or "",
                     name=e.get("name"), line=e["line"], statement=e.get("statement") or "",
                     slogan=e.get("slogan"), reference=e.get("reference"), history=e.get("history"),
                     parent=e.get("parent"), refs=tuple(e.get("refs") or ()))

    def tag(self, tag: str) -> Entry | None:
        """The entry of a tag ('00IA'; case, a 'Tag ' prefix and blanks are ignored); None if unknown."""
        t = re.sub(r"(?i)^\s*(stacks\s*)?(tag\s*)?", "", str(tag)).strip().upper()
        i = self._by_tag.get(t)
        return None if i is None else self.entry(i)

    def label(self, label: str, chapter: str | None = None) -> Entry | None:
        """The entry of a full label ('algebra-lemma-dominate'), or of a local label with its chapter."""
        i = self._by_label.get(label)
        if i is None and chapter:
            i = self._by_label.get(chapter + "-" + label)
        return None if i is None else self.entry(i)

    def labels_ending(self, local: str) -> list[str]:
        """Full labels whose local part is `local` (any chapter)."""
        return sorted(lab for lab in self._by_label if lab.endswith("-" + local))

    def resolve_chapters(self, chapter) -> set[str]:
        """Chapter filter: stems or titles (case-insensitive), a list or a comma-separated string; ValueError if
        one matches nothing."""
        if chapter is None:
            return set()
        items = chapter.split(",") if isinstance(chapter, str) else list(chapter)
        out = set()
        for c in items:
            c = c.strip()
            hit = [s for s, ch in self.chapters.items() if s == c or (ch.get("title") or "").lower() == c.lower()]
            if not hit:
                raise ValueError("unknown chapter %r (stems: %s)" % (c, " ".join(self.chapters)))
            out.update(hit)
        return out

    def _post(self, word: str) -> dict[int, float]:
        d = self._decoded.get(word)
        if d is None:
            d = {}
            for pair in self._postings.get(word, "").split():
                a, w = pair.split(":")
                d[int(a)] = float(w)
            self._decoded[word] = d
        return d

    def unknown_words(self, query: str) -> list[str]:
        """Query tokens that no document contains, not even as a prefix of a word (they cannot contribute)."""
        return [w for w in dict.fromkeys(tokens(query)) if w not in self._postings and not self._expand(w)]

    def _expand(self, word: str) -> list[str]:
        """Indexed words that extend `word` (at least 4 letters): hensel -> henselian, henselization; at most
        PREFIX_MAX, the most frequent first."""
        if len(word) < 4 or word.isdigit():
            return []
        if self._vocab is None:
            self._vocab = sorted(self._postings)
        i = bisect.bisect_left(self._vocab, word)
        out = []
        while i < len(self._vocab) and self._vocab[i].startswith(word):
            if self._vocab[i] != word:
                out.append(self._vocab[i])
            i += 1
        out.sort(key=lambda t: -self._postings[t].count(" "))
        return out[:PREFIX_MAX]

    def search(self, query: str, k: int = 10, kinds=None, chapter=None) -> list[Hit]:
        """BM25 over the cleaned statements (see the module docstring). A query word also matches the indexed words
        it is a prefix of (hensel -> henselian), at PREFIX_WEIGHT, the best of them per document. kinds: None (the
        statement kinds except exercise), a kind, a list or a comma-separated string, 'all' for every statement
        kind and the sections; chapter: see resolve_chapters. Ties broken by entry order."""
        words = list(dict.fromkeys(tokens(query)))
        if not words:
            return []
        if kinds is None:
            kset = set(STATEMENT_KINDS) - {"exercise"}
        else:
            kl = [kinds] if isinstance(kinds, str) else list(kinds)
            kl = [x.strip() for k_ in kl for x in k_.split(",") if x.strip()]
            if "all" in kl:
                kl = list(STATEMENT_KINDS) + list(SECTION_KINDS)
            bad = [x for x in kl if x not in STATEMENT_KINDS + SECTION_KINDS]
            if bad:
                raise ValueError("unknown kind(s) %s (kinds: %s)" % (bad, " ".join(STATEMENT_KINDS + SECTION_KINDS)))
            kset = set(kl)
        cset = self.resolve_chapters(chapter)
        n = len(self._docs)
        scores: dict[int, float] = {}
        idf = {}
        for w in words:
            best: dict[int, float] = {}
            for t, f in [(w, 1.0)] + [(x, PREFIX_WEIGHT) for x in self._expand(w)]:
                post = self._post(t)
                if not post:
                    continue
                i_t = math.log(1 + (n - len(post) + 0.5) / (len(post) + 0.5))
                if t == w:
                    idf[w] = i_t
                for d, tf in post.items():
                    v = f * i_t * tf * (K1 + 1) / (tf + K1)
                    if v > best.get(d, 0.0):
                        best[d] = v
            for d, v in best.items():
                scores[d] = scores.get(d, 0.0) + v

        def ok(d: int) -> bool:
            e = self._entries[self._docs[d]]
            return e["kind"] in kset and (not cset or e["chapter"] in cset)

        cand = sorted((d for d in scores if ok(d)), key=lambda d: (-scores[d], d))[: max(RERANK, k)]
        pairs = [(a, b) for a, b in zip(words, words[1:]) if a in idf and b in idf]
        if pairs:
            for d in cand:
                seq = self._seq[d].split()
                adj = set(zip(seq, seq[1:]))
                for a, b in pairs:
                    if (a, b) in adj or (b, a) in adj:
                        scores[d] += ADJ_BONUS * (idf[a] + idf[b]) / 2
            cand.sort(key=lambda d: (-scores[d], d))
        return [Hit(self.entry(self._docs[d]), round(scores[d], 3)) for d in cand[:k]]

    def find_tags(self, text: str) -> list[tuple[int, str]]:
        return find_tags(text)


# ---------------------------------------------------------------------------------------------------------------------
# build and load
# ---------------------------------------------------------------------------------------------------------------------

def build(mirror: Path | str | None = None, index: Path | str | None = None) -> StacksIndex:
    """Parse every chapter of the mirror, map labels to tags, write the index (atomically) and return it.
    Raises MirrorMissing without a mirror. The counts (tags without labels, labels without tags, per kind) are in
    StacksIndex.data['counts']."""
    t0 = time.time()
    mirror = Path(mirror) if mirror else default_mirror()
    index = Path(index) if index else default_index()
    if not (mirror / "tags" / "tags").exists():
        raise MirrorMissing("no Stacks mirror at %s (tags/tags missing); see qslib/README.md, "
                            "'Stacks Project (offline)'" % _display(str(mirror)))
    tags = read_tags(mirror / "tags" / "tags")
    by_label = {}
    dup_tags = 0
    for t, lab in tags.items():
        if lab in by_label:
            dup_tags += 1
        by_label[lab] = t
    stems = chapter_list(mirror)
    chapters, entries = [], []
    for no, s in enumerate(stems, 1):
        p = mirror / (s + ".tex")
        if not p.exists():
            continue
        ents = parse_chapter(p.read_text(errors="replace"), s, no)
        chapters.append({"stem": s, "title": ents[0]["name"] or "", "number": no, "file": s + ".tex"})
        entries.extend(ents)
    full_labels = {e["label"] for e in entries if e["label"]}
    for e in entries:   # \ref{local} or \ref{chapter-local} in a statement -> "TAG label" (or "- label")
        if e["kind"] in STATEMENT_KINDS and "\\ref" in e["statement"]:
            refs = []
            for r in dict.fromkeys(re.findall(r"\\ref\s*\{([^}]*)\}", e["statement"])):
                full = r if r in full_labels else e["chapter"] + "-" + r
                refs.append("%s %s" % (by_label.get(full, "-"), full))
            e["refs"] = refs
    seen = set()
    dup_labels = 0
    for e in entries:
        lab = e["label"]
        if lab:
            if lab in seen:
                dup_labels += 1
            seen.add(lab)
            e["tag"] = by_label.get(lab)
        else:
            e["tag"] = None
    # counts
    found_by_kind: dict[str, int] = {}
    untagged: dict[str, int] = {}
    unlabelled: dict[str, int] = {}
    for e in entries:
        if e["kind"] == "chapter" and not e["label"]:
            continue
        if not e["label"]:
            unlabelled[e["kind"]] = unlabelled.get(e["kind"], 0) + 1
        elif e["tag"] is None:
            untagged[e["kind"]] = untagged.get(e["kind"], 0) + 1
        else:
            found_by_kind[e["kind"]] = found_by_kind.get(e["kind"], 0) + 1
    no_label = sorted(lab for lab in by_label if lab not in seen)
    counts = {"tags": len(tags), "entries": len(entries), "tagged": sum(found_by_kind.values()),
              "tagged_by_kind": found_by_kind, "labels_without_tag": sum(untagged.values()),
              "labels_without_tag_by_kind": untagged, "labels_without_tag_list": sorted(
                  e["label"] for e in entries if e["label"] and e["tag"] is None)[:200],
              "tags_without_label": len(no_label), "tags_without_label_list": [by_label[x] + "," + x for x in no_label][:200],
              "unlabelled_by_kind": unlabelled, "duplicate_labels": dup_labels, "duplicate_tag_labels": dup_tags}
    # search documents
    docs, fields = [], []
    for i, e in enumerate(entries):
        if e["kind"] not in STATEMENT_KINDS + ("section", "subsection"):
            continue
        docs.append(i)
        lb = []
        if e["label"]:
            local = e["label"][len(e["chapter"]) + 1:]
            lb = tokens(local.split("-", 1)[1].replace("-", " ") if "-" in local else local)
        fields.append((tokens(e["statement"]), tokens(e["slogan"] or ""), tokens(e["name"] or ""),
                       tokens(e["section"]) if e["kind"] not in ("section", "subsection") else [], lb))
    avg = sum(len(f[0]) for f in fields) / max(1, len(fields)) or 1.0
    post: dict[str, dict[int, float]] = {}
    seqs = []
    for d, (st, sl, nm, se, lb) in enumerate(fields):
        seqs.append(" ".join(st))
        tf: dict[str, float] = {}
        norm = 1 - B + B * len(st) / avg
        for ws, w in ((st, W_STATEMENT / norm), (sl, W_SLOGAN), (nm, W_NAME), (se, W_SECTION), (lb, W_LABEL)):
            for t in ws:
                tf[t] = tf.get(t, 0.0) + w
        for t, w in tf.items():
            post.setdefault(t, {})[d] = w
    postings = {t: " ".join("%d:%.4g" % (d, w) for d, w in sorted(p.items())) for t, p in sorted(post.items())}
    data = {"format": FORMAT, "code": _code_key(), "mirror_commit": mirror_commit(mirror),
            "built": time.strftime("%Y-%m-%d %H:%M"), "chapters": chapters, "entries": entries, "counts": counts,
            "search": {"docs": docs, "avglen": avg, "postings": postings,
                       "seq": seqs}}
    data["build_seconds"] = round(time.time() - t0, 1)
    index.parent.mkdir(parents=True, exist_ok=True)
    tmp = index.with_name(index.name + ".%d.tmp" % os.getpid())
    try:
        with open(tmp, "w") as f:
            json.dump(data, f, separators=(",", ":"))
        os.replace(tmp, index)
    except OSError:
        tmp.unlink(missing_ok=True)
    load.cache_clear()
    return StacksIndex(data, mirror, index)


@functools.lru_cache(maxsize=4)
def _load(mirror: str, index: str, rebuild: bool) -> StacksIndex:
    m, p = Path(mirror), Path(index)
    have_mirror = (m / "tags" / "tags").exists()
    if not rebuild and p.exists():
        try:
            data = json.loads(p.read_text())
        except (OSError, ValueError):
            data = None
        if data is not None:
            fresh = data.get("code") == _code_key() and (
                not have_mirror or data.get("mirror_commit") == mirror_commit(m))
            if fresh or not have_mirror:
                return StacksIndex(data, m if have_mirror else None, p)
    if not have_mirror:
        raise MirrorMissing("no Stacks mirror at %s and no index at %s; see qslib/README.md, 'Stacks Project "
                            "(offline)'" % (_display(str(m)), _display(str(p))))
    return build(m, p)


def load(mirror: Path | str | None = None, index: Path | str | None = None, rebuild: bool = False) -> StacksIndex:
    """The index for the mirror: read from the index file when it matches the mirror's commit and this code, else
    rebuilt (about half a minute). Without a mirror an existing index is used as it is. Cached per (paths, rebuild):
    load.cache_clear() after changing the mirror within one process."""
    return _load(str(Path(mirror) if mirror else default_mirror()), str(Path(index) if index else default_index()),
                 bool(rebuild))


load.cache_clear = _load.cache_clear   # type: ignore[attr-defined]


def search(query: str, k: int = 10, kinds=None, chapter=None) -> list[Hit]:
    """Search the default mirror (see StacksIndex.search). Raises MirrorMissing, ValueError (unknown kind or chapter)."""
    return load().search(query, k=k, kinds=kinds, chapter=chapter)


def tag(t: str) -> Entry | None:
    """The default mirror's entry for a tag, or None if the mirror has no such tag."""
    return load().tag(t)


def label(lab: str, chapter: str | None = None) -> Entry | None:
    """The default mirror's entry for a label (full, or local with chapter), or None."""
    return load().label(lab, chapter)


_TAGLIKE = re.compile(r"(?<![0-9A-Za-z.])(0[0-9A-Z]{3})(?![0-9A-Za-z]|\.[0-9])")
_CONTEXT = re.compile(r"(?i)stacks|\btags?\b")
_WS_RUN = re.compile(r"\s{2,}")
CITE_GAP = 200   # scan_tags: at most this many characters from a citation to its cue word or to the next citation


def scan_tags(text: str, gap: int = CITE_GAP) -> list[tuple[int, str, bool]]:
    """Every tag-like token of text: [(line, tag, cited)], one entry per tag and line, in the order of the text.

    Tag-like: '0' and three digits or capitals (every tag so far, 0000-0HB3), not inside a word and not part of a
    decimal number (0.0123, 0123.5). cited: the token is linked to the word Stacks or Tag/Tags (any case, also inside
    a word or a URL) by a chain of tag-like tokens and these words, each at most `gap` characters from the next,
    before or after it and across line breaks; every run of whitespace (a line break with the next line's indent)
    counts as one character. So "(Stacks\\n01KE)", "00IA (Stacks)" and "Stacks: 00FV (...), 00T6 (...), ..." (a
    list longer than gap) are citations; a tag written with neither word within gap characters is not (cited False).
    A heuristic: nearly every 4-digit number 0000-0999 is a tag too, so a number near the word is 'cited' and
    resolves to some statement. Whether a tag exists is decided by tag()."""
    runs_end, dropped, n = [], [], 0       # whitespace runs: their ends and the characters dropped up to there
    for m in _WS_RUN.finditer(text):
        n += m.end() - m.start() - 1
        runs_end.append(m.end())
        dropped.append(n)

    def squeezed(i: int) -> int:           # position i with every whitespace run counted as one character
        k = bisect.bisect_right(runs_end, i)
        return i - (dropped[k - 1] if k else 0)

    items = sorted([(m.start(), m.end(), None) for m in _CONTEXT.finditer(text)]
                   + [(m.start(), m.end(), m.group(1)) for m in _TAGLIKE.finditer(text)])
    groups, end = [], -1                   # items split where the gap to the previous one exceeds gap
    for s, e, t in items:
        if not groups or squeezed(s) - squeezed(end) > gap:
            groups.append([])
        groups[-1].append((s, t))
        end = max(end, e)
    newlines = [m.start() for m in re.finditer("\n", text)]
    out: dict[tuple[int, str], bool] = {}
    for g in groups:
        cited = any(t is None for _, t in g)
        for s, t in g:
            if t is not None:
                key = (bisect.bisect_left(newlines, s) + 1, t)
                out[key] = out.get(key, False) or cited
    return [(no, t, c) for (no, t), c in out.items()]


def find_tags(text: str, gap: int = CITE_GAP) -> list[tuple[int, str]]:
    """The Stacks citations of text: [(line, tag)], the tokens scan_tags() marks cited (near the word Stacks or Tag,
    across line breaks). A tag written with neither word nearby is missed: scan_tags() lists it."""
    return [(no, t) for no, t, cited in scan_tags(text, gap) if cited]


def _count(k: int, word: str) -> str:
    return "%d %s%s" % (k, word, "" if k == 1 else "s")


# ---------------------------------------------------------------------------------------------------------------------
# command line
# ---------------------------------------------------------------------------------------------------------------------

def _print_hits(hits: list[Hit], lines: int) -> None:
    for i, h in enumerate(hits, 1):
        e = h.entry
        print("%2d. %s   score %.2f" % (i, e.heading(), h.score))
        for ln in e.first_lines(lines):
            print("    " + ln)
        print("    " + (e.url or "(no tag: label %s)" % e.label))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m qslib.stacks", description="Stacks Project, offline (qslib/README.md)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="keyword search (BM25) over statements")
    s.add_argument("words", nargs="+")
    s.add_argument("-k", type=int, default=10)
    s.add_argument("--kind", default=None, help="lemma, theorem, definition, ... (comma-separated; 'all' adds sections)")
    s.add_argument("--chapter", default=None, help="chapter stem or title (comma-separated), e.g. algebra")
    s.add_argument("-l", "--lines", type=int, default=3, help="statement lines per hit")
    t = sub.add_parser("tag", help="the full statement of one or more tags")
    t.add_argument("tags", nargs="+")
    t.add_argument("--short", action="store_true", help="one line per tag")
    lb = sub.add_parser("label", help="the full statement of a label")
    lb.add_argument("label")
    lb.add_argument("--chapter", default=None)
    c = sub.add_parser("check", help="resolve the Stacks tags cited in files (tag-like tokens near the words "
                                     "Stacks / Tag, across line breaks), with counts")
    c.add_argument("files", nargs="+")
    c.add_argument("--all", action="store_true", help="every tag-like token (0XXX), near those words or not")
    sub.add_parser("build", help="rebuild the index from the mirror")
    sub.add_parser("info", help="mirror, commit, index and counts")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "build":
            idx = build()
        else:
            idx = load()
    except MirrorMissing as exc:
        print("stacks: %s" % exc, file=sys.stderr)
        return 2
    if a.cmd == "search":
        q = " ".join(a.words)
        try:
            hits = idx.search(q, k=a.k, kinds=a.kind, chapter=a.chapter)
        except ValueError as exc:
            print("stacks: %s" % exc, file=sys.stderr)
            return 2
        unk = idx.unknown_words(q)
        if unk:
            print("(words in no statement, ignored: %s)" % " ".join(unk))
        if not hits:
            print("(no hits: try other words; Stacks' own vocabulary works best)")
        _print_hits(hits, a.lines)
        return 0
    if a.cmd == "tag":
        rc = 0
        for i, t_ in enumerate(a.tags):
            e = idx.tag(t_)
            if e is None:
                print("%s  NOT A TAG of the mirror (commit %s)" % (t_, (idx.data.get("mirror_commit") or "?")[:12]))
                rc = 1
                continue
            if a.short:
                print("%s: %s" % (e.heading(), e.first_lines(1, 200)[0]))
            else:
                if i:
                    print("\n" + "-" * 100)
                print(e.text(idx.mirror))
        return rc
    if a.cmd == "label":
        e = idx.label(a.label, a.chapter)
        if e is None:
            cands = idx.labels_ending(a.label)
            print("no label %r%s" % (a.label, (": candidates " + " ".join(cands[:20])) if cands else ""))
            return 1
        print(e.text(idx.mirror))
        return 0
    if a.cmd == "check":
        rc = 0
        total = [0, 0, 0]                  # listed, resolved, not a tag
        what = "tag-like token" if a.all else "citation"
        for f in a.files:
            try:
                text = Path(f).read_text(errors="replace")
            except OSError as exc:
                print("%s: %s" % (f, exc))
                rc = 1
                continue
            toks = scan_tags(text)
            shown = toks if a.all else [x for x in toks if x[2]]
            ok = 0
            for no, t_, cited in shown:
                e = idx.tag(t_)
                mark = "" if cited else "(not near Stacks/Tag) "
                if e is None:
                    print("%s:%d  %s%s  NOT A STACKS TAG" % (f, no, mark, t_))
                else:
                    ok += 1
                    print("%s:%d  %s%s: %s" % (f, no, mark, e.heading(), e.first_lines(1, 160)[0]))
            bad = len(shown) - ok
            rc = 1 if bad else rc
            line = "%s: %s found (%s): %d resolved, %d not a tag of the mirror" % (
                f, _count(len(shown), what), _count(len({t for _, t, _ in shown}), "distinct tag"), ok, bad)
            far = [no for no, _, cited in toks if not cited]
            if a.all:
                line += "; %d of them not near Stacks/Tag" % len(far)
            elif far:
                lines = sorted(set(far))
                line += "; %s not near Stacks/Tag (line%s %s%s; --all resolves every token)" % (
                    _count(len(far), "tag-like token"), "s" if len(lines) > 1 else "",
                    ", ".join(map(str, lines[:12])), ", ..." if len(lines) > 12 else "")
            print(line)
            total = [total[0] + len(shown), total[1] + ok, total[2] + bad]
        if len(a.files) > 1:
            print("total: %s found in %s: %d resolved, %d not a tag of the mirror" % (
                _count(total[0], what), _count(len(a.files), "file"), total[1], total[2]))
        return rc
    if a.cmd in ("build", "info"):
        d = idx.data
        rec = _REPO / "qslib" / "stacks_version.txt"
        recorded = None
        if rec.exists():
            m = re.search(r"^commit\s+([0-9a-f]{40})", rec.read_text(), re.M)
            recorded = m.group(1) if m else None
        cnt = d["counts"]
        print("mirror  %s  commit %s%s" % (_display(str(idx.mirror)) if idx.mirror else "(absent)",
                                           d.get("mirror_commit"),
                                           "" if not recorded or recorded == d.get("mirror_commit")
                                           else "  (qslib/stacks_version.txt records %s: update it)" % recorded))
        size = idx.path.stat().st_size if idx.path and idx.path.exists() else 0
        print("index   %s  %.1f MB, built %s in %s s" % (_display(str(idx.path)), size / 2**20, d.get("built"),
                                                     d.get("build_seconds")))
        print("chapters %d; entries %d; tags %d; tagged entries %d %s" % (
            len(d["chapters"]), cnt["entries"], cnt["tags"], cnt["tagged"],
            json.dumps(cnt["tagged_by_kind"], sort_keys=True)))
        print("labels without tag: %d %s" % (cnt["labels_without_tag"],
                                             json.dumps(cnt["labels_without_tag_by_kind"], sort_keys=True)))
        for x in cnt["labels_without_tag_list"][:30]:
            print("    " + x)
        print("tags without label: %d" % cnt["tags_without_label"])
        for x in cnt["tags_without_label_list"][:30]:
            print("    " + x)
        print("statements without label: %s; duplicate labels %d" % (
            json.dumps(cnt["unlabelled_by_kind"], sort_keys=True), cnt["duplicate_labels"]))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
