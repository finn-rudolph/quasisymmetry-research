#!/usr/bin/env python3
"""The fact graph in knowledge/graph/ (schema and conventions: knowledge/graph/README.md).

Usage (from the repository root; `swarm/sw facts <command> ...` does the same):
  swarm/facts.py render [--index] [--topic T] [--group G] [--tag T] [--open] [--tools] [--out FILE]   the overview
  swarm/facts.py check                                   schema, ids, edges, verdicts, quotes, levels, cycles
  swarm/facts.py show <id | id prefix | title or part of it>   one fact in full, with what uses it
  swarm/facts.py search <word> [<word> ...]              facts whose text contains every word
  swarm/facts.py revoke <id> --dry-run                   what rests on a fact: status or level at risk
  swarm/facts.py id [<statement>]                        the id of a statement (reads stdin without an argument)
Options before the command: --root DIR (repository root; default: the parent of swarm/), --graph DIR (default
<root>/knowledge/graph). Python >= 3.11, standard library only (tomllib).
"""
import argparse
import datetime
import hashlib
import re
import sys
import textwrap
import tomllib
from collections import defaultdict
from pathlib import Path

LEVELS = ["heuristic", "numerical", "CLAIM", "exact", "proved"]          # rules/COMMON.md, weakest first
RANK = {name: i for i, name in enumerate(LEVELS)}
NONE_RANK = -1                                                             # a fact without evidence
GRADES = ["ACCEPTED", "accepted in outline", "CLAIM", "rejected", "unrefereed", "none"]
NEED_REFS = {"ACCEPTED", "accepted in outline", "CLAIM", "rejected"}     # a referee's grade names its verdict
REFEREED = {"ACCEPTED", "accepted in outline"}
GRADE_RANK = {"ACCEPTED": 5, "accepted in outline": 4, "CLAIM": 3, "none": 2, "unrefereed": 1, "rejected": 0}
STATUSES = ["open", "partial", "proved", "refuted", "superseded"]
KINDS = ["goal", "implication", "finite statement", "lemma", "side result", "open question", "tool"]
DEFAULT_SECTION = {"goal": "Goal", "implication": "Main implications", "finite statement": "Finite statements",
                   "lemma": "Finite statements", "side result": "Side results", "open question": "Open questions",
                   "tool": "Tools and engines"}
FACT_KEYS = {"id": (str,), "title": (str,), "statement": (str,), "kind": (str,), "group": (str,), "tags": (list,),
             "status": (str,), "updated": (str,), "supersedes": (list,), "assumes": (list,), "part_of": (str,),
             "missing": (str,), "external": (bool,), "evidence": (list,)}
FACT_REQUIRED = ["id", "title", "statement", "kind", "group", "tags", "status", "updated"]
EV_KEYS = {"level": (str,), "grade": (str,), "verdict": (str,), "verdict_refs": (list,), "covers": (str,),
           "stage": (str, int), "primes": (str,), "engines": (str,), "note": (str,), "files": (list,),
           "requests": (list,), "depends_on": (list,), "checked_by": (list,)}
EV_REQUIRED = ["level", "grade", "verdict"]
REF_RE = re.compile(r"\[\[([^\]|]*)(?:\|([^\]]*))?\]\]")
ID_RE = re.compile(r"[0-9a-f]{8}")
UPDATED_RE = re.compile(r"\d{4}-\d{2}-\d{2}( \d{2}:\d{2})? by \S.*")
ITEM_RE = re.compile(r"^(?:\*\*)?(R?\d+[a-z]?)\.(?:\*\*)?\s")             # a top-level verdict or error item
# grade words a quoted verdict may contain, and what the cited verdict must then contain (lower case)
GRADE_PHRASES = [(re.compile(r"\bACCEPTED\b"), "accepted"), (re.compile(r"in outline", re.I), "in outline"),
                 (re.compile(r"\brejected\b", re.I), "reject")]
GRADE_NEEDS = {"ACCEPTED": "accepted", "accepted in outline": "in outline", "rejected": "reject"}
WIDTH = 118
MAX_LINE = 120


# ---------------------------------------------------------------------------------------------------------------
# ids and parsing

def normalise(statement):
    """Whitespace collapsed; a reference [[id|title]] counts as [[id]], so a changed title keeps the id."""
    return " ".join(REF_RE.sub(lambda m: f"[[{m.group(1).strip()}]]", statement).split())


def fact_id(statement):
    return hashlib.sha256(normalise(statement).encode("utf-8")).hexdigest()[:8]


def flat(text):
    return " ".join(str(text).split())


def text_of(d, key):
    """A field as text whatever its type (check reports wrong types; the rest of the code must not crash)."""
    v = d.get(key, "")
    return v if isinstance(v, str) else str(v)


def list_of(d, key):
    v = d.get(key, [])
    return [x for x in v if isinstance(x, str)] if isinstance(v, list) else []


def edge_id(raw):
    """'8da8c3b8|qexp (M31's exporter)' -> '8da8c3b8'."""
    return raw.partition("|")[0].strip()


class Evidence:
    def __init__(self, d):
        self.raw = d
        self.level, self.grade, self.verdict = text_of(d, "level"), text_of(d, "grade"), text_of(d, "verdict")
        self.covers, self.stage, self.primes = text_of(d, "covers"), text_of(d, "stage"), text_of(d, "primes")
        self.engines, self.note = text_of(d, "engines"), text_of(d, "note")
        self.verdict_refs, self.files = list_of(d, "verdict_refs"), list_of(d, "files")
        self.requests = list_of(d, "requests")
        self.depends_raw, self.checked_raw = list_of(d, "depends_on"), list_of(d, "checked_by")
        self.depends_on = [edge_id(x) for x in self.depends_raw]
        self.checked_by = [edge_id(x) for x in self.checked_raw]

    def texts(self):
        return [self.verdict, self.covers, self.stage, self.primes, self.engines, self.note]


class Fact:
    def __init__(self, path, data, body):
        self.path = path
        self.data = data
        self.body = body
        self.id, self.title, self.statement = text_of(data, "id"), text_of(data, "title"), text_of(data, "statement")
        self.kind, self.group, self.status = text_of(data, "kind"), text_of(data, "group"), text_of(data, "status")
        self.updated, self.missing = text_of(data, "updated"), text_of(data, "missing")
        self.part_of_raw = text_of(data, "part_of")
        self.part_of = edge_id(self.part_of_raw)
        self.tags = list_of(data, "tags")
        self.supersedes_raw, self.assumes_raw = list_of(data, "supersedes"), list_of(data, "assumes")
        self.supersedes = [edge_id(x) for x in self.supersedes_raw]
        self.assumes = [edge_id(x) for x in self.assumes_raw]
        self.external = data.get("external", False) is True
        evidence = data.get("evidence", [])
        self.evidence = [Evidence(e) for e in evidence if isinstance(e, dict)] if isinstance(evidence, list) else []

    def texts(self):
        """(field name, text) pairs that may hold references."""
        out = [("statement", self.statement), ("missing", self.missing), ("body", self.body)]
        for i, e in enumerate(self.evidence):
            out += [(f"evidence[{i}]", t) for t in e.texts()]
        return [(k, t) for k, t in out if isinstance(t, str) and t]

    def edges(self):
        """(field, raw 'id|title') for every edge of the fact and of its evidence."""
        out = [("part_of", self.part_of_raw)] if self.part_of_raw else []
        out += [("supersedes", x) for x in self.supersedes_raw] + [("assumes", x) for x in self.assumes_raw]
        for i, e in enumerate(self.evidence):
            out += [(f"evidence[{i}].depends_on", x) for x in e.depends_raw]
            out += [(f"evidence[{i}].checked_by", x) for x in e.checked_raw]
        return out


def split_front(text):
    lines = text.split("\n")
    if not lines or lines[0].strip() != "+++":
        raise ValueError("the file must start with a '+++' line (TOML front matter)")
    for i in range(1, len(lines)):
        if lines[i].strip() == "+++":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1:]).strip("\n")
    raise ValueError("no closing '+++' line")


class Graph:
    def __init__(self, root, graph_dir):
        self.root = Path(root)
        self.dir = Path(graph_dir)
        self.facts = {}            # id -> Fact (first file wins on a clash; check reports the clash)
        self.all = []              # every parsed fact, clashes included
        self.load_problems = []    # (severity, file, message)
        self.layout = {}
        for path in sorted(self.dir.glob("*.md")):
            if path.name == "README.md":
                continue
            try:
                front, body = split_front(path.read_text(encoding="utf-8"))
                data = tomllib.loads(front)
            except (ValueError, tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
                self.load_problems.append(("ERROR", self.rel(path), f"cannot parse: {exc}"))
                continue
            fact = Fact(path, data, body)
            self.all.append(fact)
            if fact.id not in self.facts:
                self.facts[fact.id] = fact
        layout = self.dir / "layout.toml"
        if layout.exists():
            try:
                self.layout = tomllib.loads(layout.read_text(encoding="utf-8"))
            except tomllib.TOMLDecodeError as exc:
                self.load_problems.append(("ERROR", self.rel(layout), f"cannot parse: {exc}"))
        self.parts = defaultdict(list)       # whole id -> part facts
        self.users = defaultdict(set)        # id -> ids whose evidence depends on it
        self.checkers = defaultdict(set)     # id -> ids whose evidence it cross-checks
        self.assumers = defaultdict(set)     # id -> ids that assume it
        self.superseders = defaultdict(set)  # id -> ids that supersede it
        for f in self.facts.values():
            if f.part_of:
                self.parts[f.part_of].append(f)
            for e in f.evidence:
                for d in e.depends_on:
                    self.users[d].add(f.id)
                for d in e.checked_by:
                    self.checkers[d].add(f.id)
            for d in f.assumes:
                self.assumers[d].add(f.id)
            for d in f.supersedes:
                self.superseders[d].add(f.id)

    def rel(self, path):
        try:
            return str(Path(path).resolve().relative_to(self.root.resolve()))
        except ValueError:
            return str(path)

    def find(self, key):
        """(fact, candidates): by id, unique id prefix (>= 4 characters), exact title or unique title substring
        (case-insensitive); fact is None unless exactly one matches."""
        if key in self.facts:
            return self.facts[key], [self.facts[key]]
        k = flat(key).lower()
        for test in (lambda f: len(key) >= 4 and f.id.startswith(key), lambda f: flat(f.title).lower() == k,
                     lambda f: k in flat(f.title).lower()):
            hits = sorted((f for f in self.facts.values() if test(f)), key=lambda f: f.title.lower())
            if hits:
                return (hits[0] if len(hits) == 1 else None), hits
        return None, []

    def level(self, f, entries=None):
        """The level a fact carries into the evidence of others (rules/COMMON.md order).

        proved / refuted / superseded: the best evidence that covers the whole statement; open / partial: the best
        evidence at all, but at most CLAIM (an unproved statement supports nothing above CLAIM)."""
        entries = f.evidence if entries is None else entries
        if f.status in ("proved", "refuted", "superseded"):
            return max((RANK.get(e.level, NONE_RANK) for e in entries if not e.covers), default=NONE_RANK)
        return min(max((RANK.get(e.level, NONE_RANK) for e in entries), default=NONE_RANK), RANK["CLAIM"])


def level_name(rank):
    return LEVELS[rank] if rank >= 0 else "none"


def is_proof(e, refereed_only=False):
    """An entry at level proved or exact with a referee's acceptance (or, unless refereed_only, no grade)."""
    return e.level in ("proved", "exact") and (e.grade in REFEREED or (e.grade == "none" and not refereed_only))


# ---------------------------------------------------------------------------------------------------------------
# verdict references

def item_block(lines, start):
    """Lines of the item starting at `start`, up to the next top-level item or heading."""
    end = next((j for j in range(start + 1, len(lines)) if ITEM_RE.match(lines[j]) or lines[j].startswith("#")),
               len(lines))
    return lines[start:end]


def numbered_section(lines, label, section):
    """The block of list item '<label>.' inside the '## ...<section>...' part of a markdown file (or anywhere when the
    file has no such part); None if absent."""
    start, end = 0, len(lines)
    for i, line in enumerate(lines):
        if line.startswith("## ") and section in line.lower():
            start = i + 1
            end = next((j for j in range(i + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
            break
    for i in range(start, end):
        m = ITEM_RE.match(lines[i])
        if m and m.group(1) == label:
            return item_block(lines[:end], i)
    return None


def heading_section(lines, label):
    """The sections under the headings that start with the label (else: that contain it), joined; None if none.
    A heading continued on the next line (two adjacent heading lines) counts as one heading."""
    pat = re.compile(r"(?<![A-Za-z0-9])" + re.escape(label) + r"(?![A-Za-z0-9])", re.IGNORECASE)
    heads = [i for i, line in enumerate(lines) if line.startswith("#") and pat.search(line)]
    first = [i for i in heads if pat.match(lines[i].lstrip("#").strip())]
    out = []
    for i in first or heads:
        depth = len(lines[i]) - len(lines[i].lstrip("#"))
        j = i + 1
        while j < len(lines) and lines[j].startswith("#") and lines[j - 1].startswith("#"):
            j += 1
        end = next((k for k in range(j, len(lines))
                    if lines[k].startswith("#") and len(lines[k]) - len(lines[k].lstrip("#")) <= depth), len(lines))
        out += lines[i:end]
    return out or None


def label_section(lines, label):
    """The lines a verdict label points to, or None. Labels: 4, 1-3, R4b (numbered verdicts), Errors 1, heading text."""
    m = re.fullmatch(r"(\d+)-(\d+)", label)
    if m:
        lo, hi = int(m.group(1)), int(m.group(2))
        blocks = [numbered_section(lines, str(i), "verdict") for i in range(lo, hi + 1)]
        return None if lo > hi or any(b is None for b in blocks) else [x for b in blocks for x in b]
    if re.fullmatch(r"R?\d+[a-z]?", label):
        return numbered_section(lines, label, "verdict")
    m = re.fullmatch(r"Errors? (\d+)", label)
    if m:
        return numbered_section(lines, m.group(1), "error")
    return heading_section(lines, label)


def cited_text(graph, ref, cache):
    """(message, text): message is None if the reference resolves; text is what it points to (lower case)."""
    path, _, label = ref.partition("#")
    path, label = path.strip(), label.strip()
    target = graph.root / path
    if not path or not target.is_file():
        return f"verdict file not found: {path or repr(ref)}", ""
    if path not in cache:
        cache[path] = target.read_text(encoding="utf-8", errors="replace").split("\n")
    lines = cache[path]
    if not label or target.suffix != ".md":
        return None, " ".join(" ".join(lines).split()).lower()
    block = label_section(lines, label)
    if block is None:
        return f"verdict '{label}' not found in {path}", ""
    return None, " ".join(" ".join(block).split()).lower()


# ---------------------------------------------------------------------------------------------------------------
# check

def check_types(where, data, keys, required, problems, what):
    for k in required:
        if k not in data:
            problems.append(("ERROR", where, f"{what}: missing field '{k}'"))
    for k, v in data.items():
        if k not in keys:
            problems.append(("ERROR", where, f"{what}: unknown field '{k}'"))
        elif not isinstance(v, keys[k]) or (isinstance(v, bool) and bool not in keys[k]):
            problems.append(("ERROR", where, f"{what}: field '{k}' has the wrong type"))
        elif isinstance(v, list) and k != "evidence" and not all(isinstance(x, str) for x in v):
            problems.append(("ERROR", where, f"{what}: field '{k}' must be a list of strings"))


def find_cycles(edges):
    """Cycles of a directed graph {node: [nodes]} (each reported once, as a list)."""
    color, stack, cycles, seen = {}, [], [], set()

    def visit(n):
        color[n] = 1
        stack.append(n)
        for m in edges.get(n, []):
            if color.get(m, 0) == 0:
                visit(m)
            elif color.get(m) == 1:
                cyc = stack[stack.index(m):]
                key = frozenset(cyc)
                if key not in seen:
                    seen.add(key)
                    cycles.append(cyc + [m])
        stack.pop()
        color[n] = 2

    sys.setrecursionlimit(max(10000, sys.getrecursionlimit()))
    for n in sorted(edges):
        if color.get(n, 0) == 0:
            visit(n)
    return cycles


def check_fact(graph, f, problems, cache):
    facts = graph.facts
    where = graph.rel(f.path)
    err = (lambda msg: problems.append(("ERROR", where, msg)))
    warn = (lambda msg: problems.append(("WARNING", where, msg)))
    check_types(where, f.data, FACT_KEYS, FACT_REQUIRED, problems, "fact")
    if not ID_RE.fullmatch(f.id):
        err(f"id {f.id!r} is not 8 lowercase hex digits")
    elif f.id != fact_id(f.statement):
        err(f"id {f.id} does not match the statement (its hash is {fact_id(f.statement)}): statements are frozen; "
            "a restated statement is a new fact with 'supersedes'")
    if f.path.stem != f.id:
        err(f"file name must be {f.id}.md")
    if "[" in f.title or "]" in f.title:
        err("title contains '[' or ']': every [[id|title]] reference to it would render raw; use parentheses")
    if sum(1 for g in graph.all if g.id == f.id) > 1:
        err(f"id {f.id} occurs in more than one file")
    if f.kind not in KINDS:
        err(f"kind {f.kind!r} not in {KINDS}")
    if f.status not in STATUSES:
        err(f"status {f.status!r} not in {STATUSES}")
    if not UPDATED_RE.fullmatch(f.updated):
        err("updated must read '<YYYY-MM-DD[ HH:MM]> by <agent>'")
    if f.external and f.kind != "tool":
        err("external = true is for tools only")
    layout_groups = {g for s in graph.layout.get("sections", []) for g in s.get("groups", [])}
    if layout_groups and f.group not in layout_groups:
        warn(f"group {f.group!r} is not in layout.toml (rendered at the end of its section)")
    for i, line in enumerate(f.path.read_text(encoding="utf-8").split("\n"), 1):
        if len(line) > MAX_LINE:
            warn(f"line {i} has {len(line)} characters (> {MAX_LINE})")

    # edges: 'id|title', the id must exist and the title be the target's
    for field, raw in f.edges():
        fid, sep, title = raw.partition("|")
        fid = fid.strip()
        if fid not in facts:
            err(f"{field}: unknown fact {fid!r}")
        elif not sep:
            err(f"{field}: write '{fid}|{flat(facts[fid].title)}' (id|title)")
        elif flat(title) != flat(facts[fid].title):
            err(f"{field}: title {flat(title)!r} of {fid} is now {flat(facts[fid].title)!r}")
        elif fid == f.id:
            err(f"{field}: the fact names itself")
    for t in f.supersedes:
        if t in facts and facts[t].status != "superseded":
            err(f"supersedes {t}, whose status is {facts[t].status!r}, not 'superseded'")
    for t in f.assumes:
        if t in facts and facts[t].status == "refuted":
            warn(f"assumes {t}, which is refuted")

    # evidence
    if not isinstance(f.data.get("evidence", []), list) or not all(isinstance(e, dict)
                                                                     for e in f.data.get("evidence", [])):
        err("evidence must be an array of tables ([[evidence]])")
    for i, e in enumerate(f.evidence):
        what = f"evidence[{i}]"
        check_types(where, e.raw, EV_KEYS, EV_REQUIRED, problems, what)
        if e.level not in LEVELS:
            err(f"{what}: level {e.level!r} not in {LEVELS}")
        if e.grade not in GRADES:
            err(f"{what}: grade {e.grade!r} not in {GRADES}")
        if e.grade in NEED_REFS and not e.verdict_refs:
            err(f"{what}: grade {e.grade} needs verdict_refs (file#verdict)")
        cited = []
        for ref in e.verdict_refs:
            msg, text = cited_text(graph, ref, cache)
            if msg:
                err(f"{what}: {msg}")
            cited.append(text)
        if e.verdict_refs and len(cited) == len(e.verdict_refs) and all(cited):
            # quote fidelity: the grade words of the quote and the grade must occur in the cited verdicts
            text = "\n".join(cited)
            needs = {need for pat, need in GRADE_PHRASES if pat.search(e.verdict)}
            if e.grade in GRADE_NEEDS:
                needs.add(GRADE_NEEDS[e.grade])
            for need in sorted(needs):
                if need not in text:
                    err(f"{what}: the quote or grade says {need!r}, the cited verdicts do not")
        for item in e.files:
            path = item.split(" (")[0].strip()
            if not (graph.root / path).exists():
                err(f"{what}: file not found: {path}")
        for d in e.depends_on:
            if d not in facts:
                continue
            dep = facts[d]
            if dep.status == "refuted":
                err(f"{what}: depends on {d} ({dep.title}), which is refuted")
            elif dep.status == "superseded":
                warn(f"{what}: depends on {d} ({dep.title}), which is superseded")
            if dep.kind != "tool" and e.level in RANK and RANK[e.level] > graph.level(dep):
                err(f"{what}: level {e.level} is above the level of {d} ({dep.title}: "
                    f"{level_name(graph.level(dep))}, status {dep.status})")
        for d in e.checked_by:
            if d in e.depends_on:
                err(f"{what}: {d} is both depends_on and checked_by")
            elif d in facts and facts[d].status == "refuted":
                warn(f"{what}: checked by {d}, which is refuted")

    # status against evidence and parts
    whole = [e for e in f.evidence if not e.covers]
    parts = graph.parts.get(f.id, [])
    parts_done = [p for p in parts if p.status in ("proved", "partial")]
    if f.status in ("proved", "refuted"):
        if not any(is_proof(e, refereed_only=True) for e in whole):
            if any(is_proof(e) for e in whole):
                if not any(is_proof(e) and e.note for e in whole):
                    warn(f"status {f.status} without a referee grade (ACCEPTED or accepted in outline): the whole-"
                         "statement evidence has grade none; say why in its note")
            else:
                err(f"status {f.status} needs an entry without 'covers' at level proved or exact with grade ACCEPTED "
                    "or accepted in outline (or none, with a reason)")
    if f.status == "partial" and not parts_done and not any(is_proof(e) for e in f.evidence if e.covers):
        err("status partial needs a proved or partial part (part_of) or a proved / exact entry with 'covers' "
            "graded ACCEPTED, accepted in outline or none")
    if f.status == "open":
        if any(is_proof(e, refereed_only=True) for e in whole):
            err("status open, but accepted proved / exact evidence covers the whole statement")
        if any(is_proof(e) for e in f.evidence if e.covers):
            err("status open, but a proved / exact entry with 'covers' (graded ACCEPTED, accepted in outline or none) "
                "settles part of the statement: use partial (README: open must have neither)")
        if parts_done:
            err(f"status open, but part {parts_done[0].id} is {parts_done[0].status}: use partial")
    refuted = [p for p in parts if p.status == "refuted"]
    if refuted and f.status in ("proved", "partial"):
        err(f"part {refuted[0].id} is refuted, but the whole is {f.status}: a refuted part refutes the whole")
    elif refuted and f.status == "open":
        warn(f"part {refuted[0].id} is refuted: the whole is refuted too")
    if f.status == "superseded" and not graph.superseders.get(f.id):
        err("status superseded, but no fact supersedes it")

    # references in text
    for field, text in f.texts():
        for m in REF_RE.finditer(text):
            rid, rtitle = m.group(1).strip(), m.group(2)
            if rid not in facts:
                err(f"{field}: reference to unknown fact [[{rid}]]")
            elif rtitle is None:
                err(f"{field}: reference [[{rid}]] needs its title: [[{rid}|{flat(facts[rid].title)}]]")
            elif flat(rtitle) != flat(facts[rid].title):
                err(f"{field}: reference title {rtitle!r} differs from the title of {rid}: "
                    f"{flat(facts[rid].title)!r}")


def check(graph):
    """All problems of the graph: list of (severity, file, message); severity ERROR or WARNING."""
    problems = list(graph.load_problems)
    facts = graph.facts
    cache = {}
    titles = defaultdict(list)
    for f in graph.all:
        titles[flat(f.title)].append(f)
        check_fact(graph, f, problems, cache)
    for title, fs in titles.items():
        if len(fs) > 1:
            problems.append(("ERROR", graph.rel(fs[0].path), f"title {title!r} is used by "
                             + ", ".join(x.id for x in fs)))
    for g, order in graph.layout.get("order", {}).items():
        for fid in order:
            fid = edge_id(fid)
            if fid not in facts:
                problems.append(("WARNING", "layout.toml", f"order of group {g!r}: unknown fact {fid}"))
            elif facts[fid].group != g:
                problems.append(("WARNING", "layout.toml", f"order of group {g!r}: {fid} is in group "
                                 f"{facts[fid].group!r}"))
    for path in sorted(graph.dir.parent.glob("*.md")):      # the knowledge base points to facts too
        for i, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            for m in REF_RE.finditer(line):
                rid, rtitle = m.group(1).strip(), m.group(2)
                where = f"{graph.rel(path)}:{i}"
                if not ID_RE.fullmatch(rid):
                    continue                   # a placeholder such as [[id|title]] in a description
                if rid not in facts:
                    problems.append(("ERROR", where, f"reference to unknown fact [[{rid}]]"))
                elif rtitle is None or flat(rtitle) != flat(facts[rid].title):
                    problems.append(("ERROR", where, f"reference [[{rid}|...]] must read "
                                     f"[[{rid}|{flat(facts[rid].title)}]]"))
    deps = {f.id: sorted({d for e in f.evidence for d in e.depends_on if d in facts}) for f in facts.values()}
    for cyc in find_cycles(deps):
        problems.append(("ERROR", graph.rel(facts[cyc[0]].path), "cycle in depends_on: " + " -> ".join(cyc)))
    for f in facts.values():
        seen, cur = {f.id}, f.part_of
        while cur in facts:
            if cur in seen:
                problems.append(("ERROR", graph.rel(f.path), f"cycle in part_of through {cur}"))
                break
            seen.add(cur)
            cur = facts[cur].part_of
    return problems


# ---------------------------------------------------------------------------------------------------------------
# revoke

def drops(graph, f, gone):
    """Would f's status or level drop if the facts in `gone` were withdrawn? (Their users lose the evidence entries
    that depend on them; a whole loses those parts.)"""
    kept = [e for e in f.evidence if not set(e.depends_on) & gone]
    if f.status in ("proved", "refuted") and not any(is_proof(e) for e in kept if not e.covers):
        return True
    if f.status == "partial":
        parts = [p for p in graph.parts.get(f.id, []) if p.id not in gone and p.status in ("proved", "partial")]
        if not parts and not any(is_proof(e) for e in kept if e.covers):
            return True
    return graph.level(f, kept) < graph.level(f)


def revoke_closure(graph, fid):
    """(at_risk, loses): {fact id: the withdrawn fact it was reached from}. at_risk: facts whose status or level
    would drop if fid were withdrawn, transitively through depends_on and through parts to their wholes; loses: facts
    that would lose an evidence entry or a part but keep their status and level. checked_by never propagates."""
    gone, via = {fid}, {}
    changed = True
    while changed:
        changed = False
        for f in sorted(graph.facts.values(), key=lambda x: x.id):
            if f.id in gone:
                continue
            hit = [d for e in f.evidence for d in e.depends_on if d in gone]
            hit += [p.id for p in graph.parts.get(f.id, []) if p.id in gone]
            if hit and drops(graph, f, gone):
                gone.add(f.id)
                via[f.id] = hit[0]
                changed = True
    loses = {}
    for f in graph.facts.values():
        if f.id not in gone:
            hit = [d for e in f.evidence for d in e.depends_on if d in gone]
            hit += [p.id for p in graph.parts.get(f.id, []) if p.id in gone]
            if hit:
                loses[f.id] = hit[0]
    return via, loses


# ---------------------------------------------------------------------------------------------------------------
# render, show, search

def sentence(s):
    s = flat(s)
    return s if not s or s[-1] in ".?!" else s + "."


def fill(text):
    return textwrap.fill(flat(text), width=WIDTH, break_long_words=False, break_on_hyphens=False)


def bullet(text, indent=0):
    pad = " " * indent
    return textwrap.fill(flat(text), width=WIDTH, initial_indent=pad + "- ", subsequent_indent=pad + "  ",
                         break_long_words=False, break_on_hyphens=False)


def ref_text(graph, fid, status=True):
    f = graph.facts.get(fid)
    if f is None:
        return f"[{fid}: unknown]"
    return f"{flat(f.title)} [{fid}, {f.status}]" if status else f"{flat(f.title)} [{fid}]"


def resolve_refs(graph, text):
    def sub(m):
        rid = m.group(1).strip()
        f = graph.facts.get(rid)
        return f"{flat(m.group(2) or (f.title if f else rid))} [{rid}{', ' + f.status if f else ': unknown'}]"
    return REF_RE.sub(sub, text)


def file_text(item):
    """'path (pointer)' -> '`path` (pointer)'."""
    path, sep, rest = str(item).partition(" (")
    return f"`{path.strip()}`" + (f" ({rest}" if sep else "")


def status_text(graph, f):
    ext = ", external tool" if f.external else ""
    if f.kind == "implication" and f.assumes and f.status == "proved":
        return "proved as an implication from " + ", ".join(
            flat(graph.facts[a].title) if a in graph.facts else a for a in f.assumes) + ext
    return f.status + ext


def tool_text(graph, d):
    t = graph.facts.get(d)
    if t is None:
        return f"[{d}: unknown]"
    return flat(t.title) + ("" if t.external or t.status == "proved" else f" [{t.status}]")


def evidence_text(graph, f, e, context, nested=(), detail=False):
    """One evidence entry. context: text the fact already shows (statement, heading), so scope fields that repeat
    the verdict or the context are left out (all are printed in detail mode)."""
    verdict = flat(e.verdict)
    seen = " ".join([verdict, e.covers, e.note, context]).lower()
    grade = e.grade
    if grade == "none":
        grade = "no referee grade" if f.status in ("proved", "refuted") and not e.covers else ""
    head = [x for x in dict.fromkeys((e.level, grade)) if x and (detail or x.lower() not in verdict.lower())]
    out = [("[" + " | ".join(head) + "] " if head else "") + resolve_refs(graph, verdict)]
    tool_titles = " ".join(flat(graph.facts[d].title) for d in e.depends_on + e.checked_by
                           if d in graph.facts).lower()
    if e.covers:
        out.append(f"Covers: {resolve_refs(graph, e.covers)}")
    if e.stage and (detail or f"stage {e.stage}".lower() not in seen):
        out.append(f"Stage {e.stage}")
    if e.primes and (detail or flat(e.primes).lower() not in seen):
        out.append(f"Primes: {e.primes}")
    if e.engines and (detail or flat(e.engines).lower() not in (verdict + " " + e.note + " " + tool_titles).lower()):
        out.append(f"Engines: {resolve_refs(graph, e.engines)}")
    if e.note:
        out.append(resolve_refs(graph, e.note))
    facts_used = [d for d in e.depends_on if not (d in graph.facts and graph.facts[d].kind == "tool")]
    if not detail:
        facts_used = [d for d in facts_used if d not in nested]
    if facts_used:
        out.append("Uses: " + "; ".join(ref_text(graph, d, status=False) for d in facts_used))
    tools = [d for d in e.depends_on if d in graph.facts and graph.facts[d].kind == "tool"
             and (detail or not graph.facts[d].external)]
    if tools:
        out.append("Tools: " + ("; ".join(ref_text(graph, d, status=False) for d in tools) if detail
                                else "; ".join(tool_text(graph, d) for d in tools)))
    if e.checked_by:
        out.append("Checked by: " + "; ".join(ref_text(graph, d, status=not detail) for d in e.checked_by))
    if e.requests:
        out.append("Requests: " + ", ".join(e.requests))
    if detail and e.files:
        out.append("Files: " + ", ".join(file_text(x) for x in e.files))
    if detail and e.verdict_refs:
        out.append("Verdicts: " + ", ".join(e.verdict_refs))
    return " ".join(sentence(x) for x in out)


def body_items(body):
    """The body as a list of items: '- ' lines start items, blank lines end them."""
    items, cur = [], []
    for line in body.split("\n"):
        s = line.strip()
        if not s or s.startswith("- "):
            if cur:
                items.append(" ".join(cur))
            cur = [s[2:]] if s.startswith("- ") else []
        else:
            cur.append(s)
    if cur:
        items.append(" ".join(cur))
    return [x for x in items if x]


def parts_text(graph, parts):
    return "; ".join(f"{flat(p.title)} [{p.id}]: {p.status}" for p in sorted(parts, key=lambda p: p.title.lower()))


def assumes_text(graph, f, rendered=frozenset(), detail=False):
    items = []
    for a in f.assumes:
        t = ref_text(graph, a)
        parts = graph.parts.get(a, [])
        if parts and (detail or any(p.id not in rendered for p in parts)):
            t += " (parts: " + parts_text(graph, parts) + ")"
        items.append(t)
    text = "Assumes: " + "; ".join(items) + "."
    if all(a in graph.facts and graph.facts[a].status == "proved" for a in f.assumes):
        text += " Every hypothesis is proved: needs no further finite input."
    return text


def render_fact(graph, f, compact=False, depth=0, group_ids=frozenset(), rendered=frozenset(), heading=None,
                detail=False):
    """One fact as markdown. compact: one paragraph (tools in the overview); depth nests a part under its whole;
    group_ids: the facts rendered in the same group (their part_of / parts / uses relations are visible from the
    nesting); rendered: every fact of this output; heading: the text of the heading (default the title); detail:
    everything (`show`)."""
    title = heading or flat(f.title)
    context = " ".join([f.statement, title, f.group]).lower()
    nested = {p.id for p in graph.parts.get(f.id, []) if p.id in group_ids}
    if compact:
        text = f"**{title}** [{f.id}]: {status_text(graph, f)}."
        if f.assumes:
            text += " " + assumes_text(graph, f, rendered)
        if (not f.part_of or f.kind == "implication") and f.kind != "tool":
            text += " " + sentence(resolve_refs(graph, f.statement))
        for e in f.evidence:
            extra = [x for x in (e.covers and f"covers: {resolve_refs(graph, e.covers)}",
                                 e.primes and flat(e.primes).lower() not in e.verdict.lower()
                                 and f"primes: {e.primes}") if x]
            head = [x for x in dict.fromkeys((e.level, "" if e.grade == "none" else e.grade)) if x and x.lower()
                    not in e.verdict.lower()]
            quote = resolve_refs(graph, flat(e.verdict))
            text += " " + sentence(("[" + " | ".join(head) + "] " if head else "") + quote
                                   + (" (" + "; ".join(extra) + ")" if extra else ""))
        if f.missing:
            text += " Missing: " + sentence(resolve_refs(graph, f.missing))
        if f.status in ("open", "partial") and body_items(f.body) and f.kind != "tool":
            text += " Notes: " + " ".join(sentence(resolve_refs(graph, x)) for x in body_items(f.body))
        return bullet(text, indent=2 * depth)
    lines = [f"{'#' * min(4 + depth, 6)} {title} [{f.id}]: {status_text(graph, f)}",
             fill(resolve_refs(graph, f.statement))]
    if f.part_of and (detail or f.part_of not in group_ids):
        lines.append(bullet("Part of: " + ref_text(graph, f.part_of)))
    elsewhere = [p for p in graph.parts.get(f.id, []) if detail or p.id not in group_ids]
    if elsewhere:
        lines.append(bullet("Parts: " + parts_text(graph, elsewhere)))
    if f.assumes:
        lines.append(bullet(assumes_text(graph, f, rendered, detail)))
    if f.supersedes:
        lines.append(bullet("Supersedes: " + "; ".join(ref_text(graph, s) for s in f.supersedes)))
    if graph.superseders.get(f.id):
        lines.append(bullet("Superseded by: " + "; ".join(ref_text(graph, s)
                                                            for s in sorted(graph.superseders[f.id]))))
    for e in f.evidence:
        lines.append(bullet(evidence_text(graph, f, e, context, nested, detail)))
    if f.missing:
        lines.append(bullet("Missing: " + resolve_refs(graph, f.missing)))
    items = body_items(f.body)
    if len(items) == 1:
        lines.append(bullet("Notes: " + resolve_refs(graph, items[0])))
    elif items:
        lines.append("- Notes:")
        lines += [bullet(resolve_refs(graph, x), indent=2) for x in items]
    return "\n".join(lines)


def best_entry(f):
    """The strongest evidence entry: whole statement first, then level, then grade."""
    return max(f.evidence, key=lambda e: (not e.covers, RANK.get(e.level, NONE_RANK), GRADE_RANK.get(e.grade, -1)),
               default=None)


def index_line(graph, f, depth=0, heading=None):
    """One line of the index: title [id]: status (best evidence: level | grade, "on part" if it covers only part)."""
    title = heading or flat(f.title)
    status = f.status + (", external tool" if f.external else "")
    if f.kind == "implication" and f.assumes and f.status == "proved":
        status = "proved as an implication from " + "; ".join(ref_text(graph, a) for a in f.assumes)
        if all(a in graph.facts and graph.facts[a].status == "proved" for a in f.assumes):
            status += "; every hypothesis proved"
    e = best_entry(f)
    if e is not None:
        ev = " | ".join(x for x in dict.fromkeys((e.level, "" if e.grade == "none" else e.grade)) if x)
        status += f" ({ev}{', on part' if e.covers else ''})"
    return bullet(f"{title} [{f.id}]: {status}", indent=2 * depth)


def ordered(group_facts, order=()):
    """(fact, depth) for one group: wholes first, each followed by its parts; siblings in the order layout.toml gives
    for the group, the others after them by kind, then title."""
    ids = {f.id for f in group_facts}
    children = defaultdict(list)
    roots = []
    for f in group_facts:
        (children[f.part_of] if f.part_of in ids else roots).append(f)
    rank = {edge_id(fid): i for i, fid in enumerate(order)}
    key = (lambda f: (rank.get(f.id, len(rank)), KINDS.index(f.kind) if f.kind in KINDS else len(KINDS),
                      f.title.lower()))
    out, seen = [], set()

    def visit(f, depth):
        if f.id in seen:
            return
        seen.add(f.id)
        out.append((f, depth))
        for c in sorted(children[f.id], key=key):
            visit(c, depth + 1)
    for r in sorted(roots, key=key):
        visit(r, 0)
    for f in sorted(group_facts, key=key):     # parts of a part_of cycle
        visit(f, 0)
    return out


def select(graph, group=None, tag=None, only_open=False, topic=None):
    out = []
    for f in graph.facts.values():
        tags = [t.lower() for t in f.tags]
        if group and group.lower() not in flat(f.group).lower():
            continue
        if tag and tag.lower() not in tags:
            continue
        if topic and topic.lower() not in flat(f.group).lower() and topic.lower() not in tags:
            continue
        if only_open and f.status not in ("open", "partial"):
            continue
        out.append(f)
    return out


def render(graph, facts, index=False, filters="", tools_detail=False):
    """The overview: full entries, or (index) one line per fact; both grouped as layout.toml says."""
    layout = graph.layout
    sections = [(s.get("name", "?"), s.get("note", ""), list(s.get("groups", []))) for s in layout.get("sections", [])]
    headings = layout.get("headings", {})
    by_group = defaultdict(list)
    for f in facts:
        by_group[f.group].append(f)
    placed = {g for _, _, gs in sections for g in gs}
    for g in sorted(by_group, key=str.lower):      # groups the layout does not name: by the kind of their facts
        if g in placed:
            continue
        kinds = [f.kind for f in by_group[g]]
        name = DEFAULT_SECTION.get(max(set(kinds), key=kinds.count), "Other")
        sec = next((s for s in sections if s[0] == name), None)
        if sec is None:
            sec = (name, "", [])
            sections.append(sec)
        sec[2].append(g)
    rendered = {f.id for f in facts}
    out = []
    if graph.load_problems:
        out += [f"WARNING: {len(graph.load_problems)} files of the graph could not be read and are missing below "
                "(run `swarm/sw facts check`): " + ", ".join(p[1] for p in graph.load_problems), ""]
    title = layout.get("index_title", "Facts: index") if index else layout.get("title", "Facts")
    out += [f"# {title}", ""]
    header = layout.get("index_header", "Orientation only.") if index else layout.get("header", "")
    for para in header.strip().split("\n\n"):
        if para.strip():
            out += [fill(para), ""]
    if filters:
        out += [f"Filter: {filters}.", ""]
    for name, note, groups in sections:
        groups = [g for g in groups if by_group.get(g)]
        if not groups:
            continue
        out += [f"## {name}", ""]
        if note:
            out += [fill(note), ""]
        for g in groups:
            items = ordered(by_group[g], layout.get("order", {}).get(g, []))
            heading = flat(headings.get(g, g))
            merge = len(items) == 1 and heading.startswith(flat(items[0][0].title))
            if not merge:
                out += [f"### {heading}", ""]
            group_ids = {f.id for f, _ in items}
            for f, depth in items:
                if index:
                    out.append(index_line(graph, f, depth, heading if merge else None))
                    continue
                short = f.kind == "tool" and not tools_detail
                out.append(render_fact(graph, f, short, depth, group_ids, rendered, heading if merge else None))
                if not short:
                    out.append("")
            if out[-1] != "":
                out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def show(graph, f):
    out = [render_fact(graph, f, detail=True), "", f"- File: `{graph.rel(f.path)}`; updated {f.updated}"]
    users = sorted(graph.users.get(f.id, []))
    if users:
        out.append(bullet("Used by (evidence): " + "; ".join(ref_text(graph, u) for u in users)))
    if graph.checkers.get(f.id):
        out.append(bullet("Cross-checks: " + "; ".join(ref_text(graph, u) for u in sorted(graph.checkers[f.id]))))
    if graph.assumers.get(f.id):
        out.append(bullet("Assumed by: " + "; ".join(ref_text(graph, u) for u in sorted(graph.assumers[f.id]))))
    cited = sorted(g.id for g in graph.facts.values() if g.id != f.id and
                   any(m.group(1).strip() == f.id for _, t in g.texts() for m in REF_RE.finditer(t)))
    if cited:
        out.append(bullet("Referenced in: " + "; ".join(ref_text(graph, u) for u in cited)))
    return "\n".join(out) + "\n"


def search(graph, words):
    words = [w.lower() for w in words]
    hits = []
    for f in graph.facts.values():
        title = f.title.lower()
        statement = f.statement.lower()
        rest = " ".join([f.group, " ".join(f.tags), f.missing, f.body] +
                        [t for e in f.evidence for t in e.texts()]).lower()
        if not all(w in title or w in statement or w in rest for w in words):
            continue
        score = sum(3 * title.count(w) + 2 * statement.count(w) + rest.count(w) for w in words)
        hits.append((-score, f.title.lower(), f))
    return [f for _, _, f in sorted(hits)]


# ---------------------------------------------------------------------------------------------------------------
# command line

def main(argv=None, out=None):
    out = out or sys.stdout
    here = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(prog="swarm/sw facts", description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(here), help="repository root (default: the parent of swarm/)")
    ap.add_argument("--graph", default=None, help="graph directory (default: <root>/knowledge/graph)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("render", help="the overview, grouped by kind and statement")
    p.add_argument("--index", action="store_true", help="one line per fact (orientation; the start read)")
    p.add_argument("--topic", help="only facts whose group contains T or that carry tag T (case-insensitive)")
    p.add_argument("--group", help="only groups whose name contains G (case-insensitive)")
    p.add_argument("--tag", help="only facts with tag T")
    p.add_argument("--open", action="store_true", help="only facts with status open or partial")
    p.add_argument("--tools", action="store_true", help="tools in full (by default one paragraph each)")
    p.add_argument("--out", help="write a snapshot file (first line: generated; do not edit)")
    sub.add_parser("check", help="check the graph; exit 1 on errors")
    p = sub.add_parser("show", help="one fact in full and what uses it")
    p.add_argument("key", help="id, unique id prefix, title or a unique part of a title")
    p = sub.add_parser("search", help="facts whose text contains every word")
    p.add_argument("words", nargs="+")
    p = sub.add_parser("revoke", help="what rests on a fact")
    p.add_argument("key", help="id, unique id prefix, title or a unique part of a title")
    p.add_argument("--dry-run", action="store_true", help="only list (the only mode)")
    p = sub.add_parser("id", help="the id of a statement")
    p.add_argument("statement", nargs="*")
    args = ap.parse_args(argv)

    if args.cmd == "id":
        text = " ".join(args.statement) if args.statement else sys.stdin.read()
        print(fact_id(text), file=out)
        return 0
    root = Path(args.root)
    graph = Graph(root, Path(args.graph) if args.graph else root / "knowledge" / "graph")
    unreadable = ", ".join(p[1] for p in graph.load_problems)

    if args.cmd == "render":
        facts = select(graph, args.group, args.tag, args.open, args.topic)
        filters = ", ".join(x for x in [f"topic {args.topic!r} (group or tag)" if args.topic else "",
                                        f"group contains {args.group!r}" if args.group else "",
                                        f"tag {args.tag!r}" if args.tag else "",
                                        "status open or partial" if args.open else ""] if x)
        text = render(graph, facts, args.index, filters, args.tools)
        if args.out:
            if graph.load_problems:
                print(f"not written: files of the graph cannot be read ({unreadable}); run swarm/sw facts check",
                      file=out)
                return 1
            stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
            opts = " ".join(x for x in ["--index" if args.index else "",
                                        f"--topic {args.topic!r}" if args.topic else "",
                                        f"--group {args.group!r}" if args.group else "",
                                        f"--tag {args.tag!r}" if args.tag else "", "--open" if args.open else "",
                                        "--tools" if args.tools else ""] if x)
            first = (f"Generated; do not edit. Source: knowledge/graph/ via `swarm/sw facts render"
                     f"{' ' + opts if opts else ''}` on {stamp}.")
            Path(args.out).write_text(first + "\n\n" + text, encoding="utf-8")
            print(f"wrote {args.out} ({len(facts)} facts)", file=out)
            return 0
        out.write(text)
        return 1 if graph.load_problems else 0
    if args.cmd == "check":
        problems = check(graph)
        for sev, where, msg in sorted(problems, key=lambda p: (p[0] != "ERROR", p[1], p[2])):
            print(f"{sev} {where}: {msg}", file=out)
        n_err = sum(1 for p in problems if p[0] == "ERROR")
        n_warn = len(problems) - n_err
        kinds = defaultdict(int)
        for f in graph.facts.values():
            kinds[f.kind] += 1
        summary = ", ".join(f"{kinds[k]} {k}" for k in KINDS if kinds[k])
        print(f"{len(graph.facts)} facts ({summary}); {n_err} errors, {n_warn} warnings", file=out)
        return 1 if n_err else 0
    if graph.load_problems:
        print(f"WARNING: files of the graph cannot be read ({unreadable}); run swarm/sw facts check", file=out)
    if args.cmd == "search":
        hits = search(graph, args.words)
        for h in hits:
            print(f"{h.id}  {h.status:<10}  {flat(h.title)}  ({h.group})", file=out)
        print(f"{len(hits)} facts", file=out)
        return 0
    f, hits = graph.find(args.key)
    if f is None:
        print(f"no unique fact for {args.key!r} (id, id prefix of >= 4 characters, title or part of a title)"
              + (": " + "; ".join(ref_text(graph, h.id) for h in hits) if hits else ""), file=out)
        return 2
    if args.cmd == "show":
        out.write(show(graph, f))
        return 0
    if args.cmd == "revoke":
        if not args.dry_run:
            print("revoke lists only (--dry-run): change the affected facts by hand after reading the list",
                  file=out)
            return 2
        via, loses = revoke_closure(graph, f.id)

        def chain(u):
            items, cur = [u], u
            while cur != f.id:
                prev = via.get(cur, f.id)
                items.append(prev + (" (part)" if graph.facts[prev].part_of == cur else ""))
                cur = prev
            return " <- ".join(items)
        print(fill(f"Withdrawing {ref_text(graph, f.id)}: {len(via)} facts would lose their status or level "
                   "(evidence through depends_on; a whole through its parts):"), file=out)
        for u in sorted(via, key=lambda x: graph.facts[x].title.lower()):
            print(bullet(f"{ref_text(graph, u)} (via {chain(u)})"), file=out)
        if loses:
            print(fill(f"{len(loses)} facts would lose an evidence entry or a part but keep their status and "
                       "level:"), file=out)
            for u in sorted(loses, key=lambda x: graph.facts[x].title.lower()):
                print(bullet(f"{ref_text(graph, u)} (cites {loses[u]})"), file=out)
        if graph.checkers.get(f.id):
            print(fill("Cross-checked by it (checked_by; nothing propagates): " + "; ".join(
                ref_text(graph, a) for a in sorted(graph.checkers[f.id]))), file=out)
        assumers = sorted(graph.assumers.get(f.id, []))
        if assumers:
            print(fill("Assumed as a hypothesis (not evidence) by: " + "; ".join(ref_text(graph, a)
                                                                                 for a in assumers)), file=out)
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
