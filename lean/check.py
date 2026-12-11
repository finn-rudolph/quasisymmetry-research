#!/usr/bin/env python3
"""The check of the Lean project: lean/README.md, The check. Run through check.sh (the entry point).

  check.sh [--comparator [--paranoid]]   the check; exit 0 pass, 1 fail, 3 unfinished (killed or timed out)
  check.sh blind <files> -o <dir>        the blind packet: <files> relative to lean/, <dir> relative to the checkout's
                                         root (the directory above lean/), or absolute
  check.sh selftest [<case> ...]         the planted-error tests in check_tests/ (on a copy in scratch/check_selftest/)

Standard library only (python3 >= 3.8), so that it runs on the cluster too. Needs `lake` on the path for the check.
"""
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LAYOUT = ("Defs", "Statements", "Proofs", "Lib", "Data", "Tests")
REGISTERED = ("Defs", "Statements", "Data")      # one register row per file
NO_SORRY = ("Defs", "Statements", "Data")         # sorry, admit, opaque, partial, local instances: forbidden
PROOFS = ("Proofs", "Lib")                        # sorry only as the whole proof of a named theorem
STD_AXIOMS = {"propext", "Quot.sound", "Classical.choice"}
EVERY = LAYOUT + ("root",)
NOT_TESTS = tuple(d for d in EVERY if d != "Tests")
NOT_DEFS = tuple(d for d in EVERY if d != "Defs")
MAX_LOG_LINES = 200


class Unfinished(Exception):
    pass


def on_term(signum, frame):
    raise Unfinished("stopped by signal %d (the memory cap or the timeout of swarm/sw lean?)" % signum)


# ---------------------------------------------------------------------------------------------------------------------
# Lean source: comments and strings


def strip_lean(src, blank_strings=True):
    """Comments (also doc comments) replaced by spaces, newlines kept, so line numbers stay; with blank_strings, also the
    contents of string literals."""
    out, i, n = [], 0, len(src)
    blank = lambda s: re.sub(r"[^\n]", " ", s)
    while i < n:
        c = src[i]
        if src.startswith("--", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i))
            i = j
        elif src.startswith("/-", i):
            depth, j = 0, i
            while j < n:
                if src.startswith("/-", j):
                    depth, j = depth + 1, j + 2
                elif src.startswith("-/", j):
                    depth, j = depth - 1, j + 2
                    if depth == 0:
                        break
                else:
                    j += 1
            out.append(blank(src[i:j]))
            i = j
        elif c == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            j = min(j + 1, n)
            seg = src[i:j]
            out.append('"' + blank(seg[1:-1]) + '"' if blank_strings and len(seg) >= 2 else seg)
            i = j
        elif c == "'" and (i == 0 or not (src[i - 1].isalnum() or src[i - 1] in "_'!?.")):
            m = re.match(r"'(?:\\[^']{1,8}|[^\\'\n])'", src[i:])   # a character literal, e.g. '"' or '\n'
            if m:
                out.append(m.group(0))
                i += len(m.group(0))
            else:
                out.append(c)
                i += 1
        else:
            out.append(c)
            i += 1
    return "".join(out)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def module_of(rel):        # QS/Defs/Foo.lean -> QS.Defs.Foo
    return rel[:-5].replace("/", ".")


def file_of(mod):          # QS.Defs.Foo -> QS/Defs/Foo.lean
    return mod.replace(".", "/") + ".lean"


def dir_class(rel):
    if rel == "QS.lean":
        return "root"
    parts = rel.split("/")
    if len(parts) >= 3 and parts[0] == "QS" and parts[1] in LAYOUT:
        return parts[1]
    return None


def project_files(root):
    """QS.lean and every .lean file under QS/, relative to root, sorted."""
    files = ["QS.lean"] if os.path.isfile(os.path.join(root, "QS.lean")) else []
    for d, dirs, fs in os.walk(os.path.join(root, "QS")):
        dirs[:] = sorted(x for x in dirs if not x.startswith("."))
        for f in sorted(fs):
            if f.endswith(".lean"):
                files.append(os.path.relpath(os.path.join(d, f), root))
    return files


IMPORT_RE = re.compile(r"^\s*(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?(.*)$")


def imports_of(stripped):
    """(line number, module) for every import."""
    out = []
    for ln, line in enumerate(stripped.split("\n"), 1):
        m = IMPORT_RE.match(line)
        if m:
            for mod in m.group(1).split():
                out.append((ln, mod))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# The register


def read_register(root):
    """{file: row dict}, problems. Rows: | file | declarations | source | review | state | sha256 |"""
    path = os.path.join(root, "STATEMENTS.md")
    rows, problems = {}, []
    if not os.path.isfile(path):
        return rows, ["no STATEMENTS.md"]
    for ln, line in enumerate(read(path).split("\n"), 1):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        f = cells[0].strip("` ")
        if not re.match(r"^QS/\S+\.lean$", f):
            continue
        if len(cells) != 6:
            problems.append("STATEMENTS.md:%d: %d cells, not 6 (a '|' inside a cell?): %s" % (ln, len(cells), f))
            continue
        if f in rows:
            problems.append("STATEMENTS.md:%d: a second row for %s" % (ln, f))
            continue
        state = cells[4]
        word = (state.split() or [""])[0].strip("*,").lower()
        if word not in ("planned", "draft", "review", "reviewed", "frozen"):
            problems.append("STATEMENTS.md:%d: state '%s' of %s is none of planned, draft, review, reviewed, frozen"
                            % (ln, state, f))
        rows[f] = {"line": ln, "decls": cells[1], "review": cells[3], "state": word, "sha": cells[5].strip("` ")}
    return rows, problems


# ---------------------------------------------------------------------------------------------------------------------
# Forbidden constructs (step 2): a first filter on the source, comments and strings removed

MODS = r"(?:(?:local|scoped|private|protected|public|noncomputable|meta|partial|nonrec|unsafe)\s+)*"
CMD = r"^\s*(?:@\[[^\]]*\]\s*)*" + MODS
RULES = [
    (r"\baxiom\b", EVERY, "axiom"),
    (r"\bset_option\s+debug\.", EVERY, "set_option debug.*"),
    (r"#exit\b", EVERY, "#exit (the rest of the file goes unchecked)"),
    (r"\bset_option\s+(?:relaxedAutoImplicit|autoImplicit)\s+true\b", EVERY, "autoImplicit switched on"),
    (r"\bmaxHeartbeats\s+0\b", EVERY, "maxHeartbeats 0"),
    (r"\bnative_decide\b|\bdecide\s*\+\s*native\b|\bnative\s*:=\s*true\b|\bofReduceBool\b|\bofReduceNat\b"
     r"|\btrustCompiler\b", EVERY, "trusts compiled code (native_decide, decide +native, Lean.ofReduceBool, "
                                   "Lean.trustCompiler): only with the user's go (pilot P1)"),
    (r"\b(?:implemented_by|extern|unsafe)\b", NOT_TESTS, "implemented_by, extern or unsafe (only in QS/Tests/)"),
    (CMD + r"(?:run_cmd|run_tac|run_elab|run_meta|elab|elab_rules|macro|macro_rules|syntax|declare_syntax_cat"
           r"|notation3?|infixl?|infixr|prefix|postfix|binder_predicate|simproc|dsimproc|initialize"
           r"|builtin_initialize)\b", NOT_TESTS, "a metaprogram or notation of our own (only in QS/Tests/)"),
    (r"\brun_tac\b|\brun_cmd\b", NOT_TESTS, "a metaprogram (only in QS/Tests/)"),
    (r"@\[[^\]]*\b(?:command_elab|term_elab|tactic|macro|delab|app_unexpander)\b", NOT_TESTS,
     "a metaprogram attribute (only in QS/Tests/)"),
    (r"\b(?:sorry|admit|sorryAx)\b", NO_SORRY, "sorry or admit (forbidden in QS/Defs/, QS/Statements/, QS/Data/)"),
    (r"\bopaque\b", NO_SORRY, "opaque (forbidden in QS/Defs/, QS/Statements/, QS/Data/)"),
    (r"\bpartial\b", NO_SORRY, "partial (forbidden in QS/Defs/, QS/Statements/, QS/Data/)"),
    (r"\b(?:local|scoped)\s+instance\b|\[[^\]]*\b(?:local|scoped)\s+instance\b", EVERY, "a local or scoped instance"),
    (r"\binstance\b", NOT_DEFS, "an instance outside QS/Defs/"),
    (r"\bsorryAx\b", PROOFS, "sorryAx written out"),
]
RULES = [(re.compile(p), dirs, msg) for p, dirs, msg in RULES]
DECL_RE = re.compile(r"^(?:@\[[^\]]*\]\s*)*" + MODS + r"(theorem|lemma|def|abbrev|instance|example|structure|class"
                     r"|inductive|opaque|axiom)\b\s*(\S*)")


def sorry_hits_in_proof(stripped):
    """Line numbers of sorry/admit that are not the whole proof of a named theorem (QS/Proofs/, QS/Lib/)."""
    bad = []
    lines = stripped.split("\n")
    starts = [0]
    for line in lines[:-1]:
        starts.append(starts[-1] + len(line) + 1)
    for m in re.finditer(r"\b(?:sorry|admit)\b", stripped):
        ln = stripped.count("\n", 0, m.start()) + 1
        before = stripped[:m.start()]
        whole = re.search(r":=\s*(?:by\s+)?$", before) is not None
        # the declaration: the last line before, at column 0, that is not blank
        decl = None
        for k in range(ln - 1, -1, -1):
            if lines[k] and not lines[k][0].isspace():
                decl = DECL_RE.match(lines[k])
                if decl or not lines[k].startswith(("@[", "|")):
                    break
        named = decl is not None and decl.group(1) in ("theorem", "lemma") and decl.group(2) not in ("", ":", "_")
        # after it: only blank text up to the next line at column 0
        rest = stripped[m.end():]
        nxt = re.search(r"\n(?=\S)", rest)
        tail = rest[: nxt.start()] if nxt else rest
        if not (whole and named and tail.strip() == ""):
            bad.append(ln)
    return bad


def forbidden(root, files):
    hits = []
    for rel in files:
        cls = dir_class(rel)
        if cls is None:
            hits.append("%s: outside the layout (QS.lean and QS/<%s>/ only)" % (rel, "|".join(LAYOUT)))
            continue
        raw = read(os.path.join(root, rel))
        s = strip_lean(raw)
        slines, rlines = s.split("\n"), raw.split("\n")
        if cls != "root" and not re.match(r"\s*module\b", s):
            hits.append("%s:1: not a module: its first line must be `module` (lean/README.md, Modules)" % rel)
        for ln, line in enumerate(slines, 1):
            for rx, dirs, msg in RULES:
                if cls in dirs and rx.search(line):
                    hits.append("%s:%d: %s" % (rel, ln, msg))
            if re.search(r"\bmaxHeartbeats\s+[1-9]", line):
                prev = rlines[ln - 2].strip() if ln >= 2 else ""
                if "--" not in rlines[ln - 1] and not prev.startswith("--") and not prev.endswith("-/"):
                    hits.append("%s:%d: set_option maxHeartbeats without a comment saying why" % (rel, ln))
        for ln, mod in imports_of(s):
            if mod == "Mathlib":
                hits.append("%s:%d: import Mathlib (import only the modules the file needs)" % (rel, ln))
            elif not (mod.startswith("Mathlib.") or mod == "QS" or mod.startswith("QS.")):
                hits.append("%s:%d: import %s (only Mathlib and QS)" % (rel, ln, mod))
        if cls in PROOFS:
            for ln in sorry_hits_in_proof(s):
                hits.append("%s:%d: sorry or admit that is not the whole proof of a named theorem" % (rel, ln))
    return hits


# ---------------------------------------------------------------------------------------------------------------------
# Imports between project files


def import_graph(root, files):
    """{module: set of project modules it imports}"""
    g = {}
    for rel in files:
        mods = {m for _, m in imports_of(strip_lean(read(os.path.join(root, rel))))}
        g[module_of(rel)] = {m for m in mods if m == "QS" or m.startswith("QS.")}
    return g


def importers(graph, mod):
    """Project modules that import mod, directly or not."""
    out, todo = set(), [mod]
    while todo:
        m = todo.pop()
        for k, v in graph.items():
            if m in v and k not in out:
                out.add(k)
                todo.append(k)
    return sorted(out)


def closure(graph, mods):
    out, todo = set(), list(mods)
    while todo:
        m = todo.pop()
        if m in out:
            continue
        out.add(m)
        todo.extend(graph.get(m, ()))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# Running lake


def run(cmd, log, cwd):
    """Run cmd, output to the file log; returns (exit code, output). A signal or the timeout: Unfinished."""
    with open(log, "w") as f:
        p = subprocess.Popen(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT)
        try:
            rc = p.wait()
        except Unfinished:
            p.terminate()
            raise
    out = read(log)
    if rc < 0 or rc in (124, 137, 143):
        raise Unfinished("%s ended by a signal or a limit (exit %d); its log: %s" % (" ".join(cmd), rc, log))
    return rc, out


def show(out, keep=None):
    lines = [l for l in out.split("\n") if keep is None or keep(l)]
    for l in lines[:MAX_LOG_LINES]:
        print("    " + l)
    if len(lines) > MAX_LOG_LINES:
        print("    ... (%d more lines in the log)" % (len(lines) - MAX_LOG_LINES))


AXIOMS_LEAN = r"""
open Lean Elab Command

/-- The project declarations that `root` reaches and whose own value uses `sorryAx`. -/
partial def qsCheckSorries (env : Environment) (root : Name) : Array Name := Id.run do
  let mut seen : NameSet := {}
  let mut stack : Array Name := #[root]
  let mut out : Array Name := #[]
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if seen.contains n then continue
    seen := seen.insert n
    let inQS := match env.getModuleIdxFor? n with
      | some idx => (`QS).isPrefixOf (env.header.moduleNames[idx.toNat]!)
      | none => false
    if !inQS then continue
    let some ci := env.find? n | continue
    let used := ci.getUsedConstantsAsSet
    if used.contains ``sorryAx then out := out.push n
    for m in used.toList do
      stack := stack.push m
  return out

#eval show CommandElabM Unit from do
  let env ← getEnv
  let mut lines : Array String := #[]
  -- the module names come as one string: a literal array of some thousand names overflows the code generator
  for m in (MODULES.splitOn "\n").map String.toName do
    match env.getModuleIdx? m with
    | none => lines := lines.push s!"NOMOD\t{m}"
    | some idx =>
      for n in (env.header.moduleData[idx.toNat]!).constNames do
        let axs ← liftCoreM (collectAxioms n)
        lines := lines.push s!"AX\t{m}\t{n}\t{",".intercalate (axs.toList.map toString)}"
        if n matches .str _ "proof" then
          let s := qsCheckSorries env n
          lines := lines.push s!"PROOF\t{n}\t{",".intercalate (s.toList.map toString)}"
  IO.FS.writeFile OUTFILE ("\n".intercalate lines.toList ++ "\n")
"""


def user_name(n):
    """QS.foo._proof_1 -> QS.foo; _private.QS.X.0.QS.foo -> QS.foo"""
    m = re.match(r"^_private\.(?:[^.]+\.)*?\d+\.(.*)$", n)
    if m:
        n = m.group(1)
    parts = []
    for p in n.split("."):
        if p.startswith("_") or re.match(r"^(?:match|proof|eq|eq_def)_?\d*$", p):
            break
        parts.append(p)
    return ".".join(parts) or n


# ---------------------------------------------------------------------------------------------------------------------
# The check


def check(root, comparator=False, paranoid=False):
    os.chdir(root)
    work = os.path.join(root, ".lake", "check")
    os.makedirs(work, exist_ok=True)
    fails, notes = [], []
    print("== lean/check.sh in %s" % os.path.basename(os.path.dirname(root)) + "/" + os.path.basename(root))
    if shutil.which("lake") is None:
        print("no lake on the path: run through swarm/sw lean (or export PATH=$HOME/.elan/bin:$PATH)")
        return 2
    try:
        st = subprocess.run(["git", "status", "--porcelain", "--", "QS", "QS.lean", "STATEMENTS.md", "lakefile.toml",
                             "lake-manifest.json", "lean-toolchain"], cwd=root, capture_output=True, text=True)
        if st.returncode == 0 and st.stdout.strip():
            notes.append("uncommitted changes (the check covers the files on disk):\n" + st.stdout.rstrip())
    except OSError:
        pass
    files = project_files(root)
    graph = import_graph(root, files)

    # 1. hashes
    print("\n== 1. register and hashes")
    rows, problems = read_register(root)
    fails += problems
    for f, r in sorted(rows.items()):
        exists = os.path.isfile(os.path.join(root, f))
        if r["state"] == "frozen":
            if not re.match(r"^[0-9a-f]{64}$", r["sha"]):
                fails.append("STATEMENTS.md:%d: %s is frozen without a sha256" % (r["line"], f))
            elif not exists:
                fails.append("%s: frozen, but the file is missing" % f)
            elif sha256(os.path.join(root, f)) != r["sha"]:
                imp = importers(graph, module_of(f))
                fails.append("%s: frozen, but its sha256 differs from the register's; files that import it: %s"
                             % (f, ", ".join(file_of(m) for m in imp) or "none"))
        elif r["state"] in ("draft", "review", "reviewed") and not exists:
            notes.append("%s: state %s, but no file" % (f, r["state"]))
    for rel in files:
        if dir_class(rel) in REGISTERED and rel not in rows:
            fails.append("%s: no row in STATEMENTS.md (add one: state `draft <ID>`)"
                         % rel)
    nfrozen = sum(1 for r in rows.values() if r["state"] == "frozen")
    print("  %d rows, %d frozen; %d project files" % (len(rows), nfrozen, len(files)))

    # 2. forbidden constructs
    print("\n== 2. forbidden constructs (a first filter, comments and strings removed)")
    hits = forbidden(root, files)
    for h in hits:
        print("  " + h)
    print("  %d hits" % len(hits))
    fails += hits

    # 3. build
    print("\n== 3. build (lake build: every file under QS/, the tests in QS/Tests/ included)")
    if any(": import Mathlib (" in h for h in hits):
        print("  skipped: a file imports all of Mathlib (6.6 GB); nothing built")
        return report(fails + ["build and axioms skipped (import Mathlib)"], notes)
    # first: Mathlib's compiled files must be there, else lake would compile Mathlib (hours, more memory than we have)
    mathlib = sorted({m for rel in files for _, m in imports_of(strip_lean(read(os.path.join(root, rel))))
                      if m.startswith("Mathlib.")})
    if mathlib:
        mrc, mout = run(["lake", "build", "--no-build"] + mathlib, os.path.join(work, "mathlib.log"), root)
        if mrc != 0:
            fails.append("Mathlib's compiled files are missing or stale (lake build --no-build: exit %d): lake would "
                         "compile Mathlib; get them first (swarm/ORCH/HOWTO.md, Lean)" % mrc)
            show(mout)
            return report(fails, notes)
    rc, out = run(["lake", "build"], os.path.join(work, "build.log"), root)
    sorries = sorted(set(re.findall(r"(QS/[^\s:]+\.lean):(\d+):\d+:[^\n]*?declaration uses .sorry.", out)))
    errors = [l for l in out.split("\n") if re.search(r"(?:^|\s)error(?:\(|:)", l)]
    if rc != 0 or errors:
        fails.append("lake build failed (exit %d); the log: %s" % (rc, os.path.relpath(os.path.join(work, "build.log"))))
        show(out, keep=lambda l: not re.match(r"^\s*(?:✔|⣿|info:|trace:)", l) and "designed for use with the module system" not in l)
    print("  exit %d; declarations that use sorry: %d" % (rc, len(sorries)))
    for f, ln in sorries:
        bad = dir_class(f) in NO_SORRY
        print("    %s:%s%s" % (f, ln, "   <- FORBIDDEN here" if bad else ""))
        if bad:
            fails.append("%s:%s: declaration uses sorry" % (f, ln))

    # 4. axioms
    print("\n== 4. axioms (every declaration outside QS/Tests/)")
    status = []
    # the comparator's challenge module states the top theorem again (with sorry): it is not imported with the rest
    challenge = None
    if os.path.isfile(os.path.join(root, "comparator.json")):
        try:
            challenge = json.loads(read(os.path.join(root, "comparator.json"))).get("challenge_module")
        except ValueError as e:
            fails.append("comparator.json: %s" % e)
    mods = [module_of(f) for f in files if dir_class(f) not in (None, "Tests") and module_of(f) != challenge]
    if rc != 0:
        notes.append("axioms not checked: the build failed")
        print("  skipped: the build failed")
    elif mods:
        out_file = os.path.join(work, "axioms.out")
        if os.path.exists(out_file):
            os.remove(out_file)
        src = "import Lean\n" + "".join("import %s\n" % m for m in mods)
        src += AXIOMS_LEAN.replace("MODULES", '"' + "\\n".join(mods) + '"') \
                          .replace("OUTFILE", '"' + out_file + '"')
        gen = os.path.join(work, "Axioms.lean")
        with open(gen, "w") as f:
            f.write(src)
        arc, aout = run(["lake", "env", "lean", gen], os.path.join(work, "axioms.log"), root)
        if arc != 0 or not os.path.exists(out_file):
            fails.append("the axioms file did not run (exit %d); its log: %s" % (arc, os.path.relpath(os.path.join(work, "axioms.log"))))
            show(aout)
        else:
            nax = 0
            for line in read(out_file).split("\n"):
                p = line.split("\t")
                if p[0] == "NOMOD":
                    fails.append("module %s not found by the axioms file" % p[1])
                elif p[0] == "AX":
                    nax += 1
                    m, n, axs = p[1], p[2], set(filter(None, p[3].split(",")))
                    cls = dir_class(file_of(m))
                    allowed = STD_AXIOMS | ({"sorryAx"} if cls in PROOFS else set())
                    if axs - allowed:
                        fails.append("%s (%s): axioms %s" % (n, file_of(m), ", ".join(sorted(axs - allowed))))
                elif p[0] == "PROOF":
                    status.append((p[1], sorted({user_name(x) for x in p[2].split(",") if x})))
            print("  %d declarations checked; allowed: %s, and sorryAx in QS/Proofs/, QS/Lib/"
                  % (nax, ", ".join(sorted(STD_AXIOMS))))
    print("\n== status of the statements (X.proof)")
    for n, sl in sorted(status):
        stmt = n[: -len(".proof")]
        f = file_of(stmt.replace("QS.", "QS.Statements.", 1)) if stmt.startswith("QS.") else "?"
        state = rows.get(f, {}).get("state", "no row")
        print("  %-40s %-8s %s" % (n, state, "proved" if not sl else "sorry: " + ", ".join(sl)))
    if not status:
        print("  (no X.proof yet)")

    # 5. comparator
    if comparator:
        print("\n== 5. comparator (lake comparator%s, comparator.json)" % (" --paranoid" if paranoid else ""))
        if not os.path.isfile(os.path.join(root, "comparator.json")):
            fails.append("--comparator: no comparator.json")
        else:
            crc, cout = run(["lake", "comparator"] + (["--paranoid"] if paranoid else []),
                            os.path.join(work, "comparator.log"), root)
            show(cout, keep=lambda l: not re.match(r"^\s*(?:✔|⣿)", l))
            print("  exit %d (0 accepted, 1 rejected, 2 could not start)" % crc)
            if crc != 0:
                fails.append("lake comparator: exit %d" % crc)

    return report(fails, notes)


def report(fails, notes):
    print("\n== result")
    for n in notes:
        print("  note: " + n)
    for f in fails:
        print("  FAIL: " + f)
    print("  " + ("FAIL (%d)" % len(fails) if fails else "PASS"))
    return 1 if fails else 0


# ---------------------------------------------------------------------------------------------------------------------
# The blind packet


def blind(root, args):
    if "-o" not in args or args.index("-o") == len(args) - 1:
        print("usage: check.sh blind <files> -o <dir>")
        return 2
    k = args.index("-o")
    outdir, names = args[k + 1], args[:k] + args[k + 2:]
    if not os.path.isabs(outdir):
        outdir = os.path.join(os.path.dirname(root), outdir)     # relative to the checkout's root
    files = project_files(root)
    graph = import_graph(root, files)
    start = []
    for n in names:
        rel = n[len("lean/"):] if n.startswith("lean/") else n
        if os.path.isabs(n):
            rel = os.path.relpath(n, root)
        if rel not in files:
            print("blind: %s is not a project file (paths relative to lean/, e.g. QS/Statements/N.lean)" % n)
            return 2
        start.append(module_of(rel))
    mods = sorted(closure(graph, start))
    os.makedirs(outdir, exist_ok=True)
    mathlib = set()
    for m in mods:
        rel = file_of(m)
        text = strip_lean(read(os.path.join(root, rel)), blank_strings=False)
        mathlib |= {x for _, x in imports_of(text) if x.startswith("Mathlib")}
        lines = [l.rstrip() for l in text.split("\n")]
        compact = []
        for l in lines:
            if l or (compact and compact[-1]):
                compact.append(l)
        dst = os.path.join(outdir, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, "w") as f:
            f.write("\n".join(compact).strip("\n") + "\n")
    with open(os.path.join(outdir, "FILES.txt"), "w") as f:
        f.write("Blind packet: the files asked for, every project file they import, comments removed.\n\n")
        f.write("Asked for:\n" + "".join("  %s\n" % file_of(m) for m in start))
        f.write("Project files (all):\n" + "".join("  %s\n" % file_of(m) for m in mods))
        f.write("Mathlib modules imported:\n" + "".join("  %s\n" % m for m in sorted(mathlib)))
    print("blind: %d files into %s (FILES.txt lists them)" % (len(mods), outdir))
    return 0


# ---------------------------------------------------------------------------------------------------------------------
# The self-test: check_tests/<case>/ holds EXPECT and the files laid over check_tests/base/


def selftest(root, only):
    tests = os.path.join(root, "check_tests")
    fx = os.path.join(root, "scratch", "check_selftest")
    os.makedirs(os.path.join(fx, ".lake"), exist_ok=True)
    for f in ("lakefile.toml", "lake-manifest.json", "lean-toolchain", "check.sh", "check.py"):
        shutil.copy2(os.path.join(root, f), fx)
    if not os.path.isdir(os.path.join(fx, ".lake", "packages")):
        print("selftest: copying Mathlib's files (cp -a --reflink=always .lake/packages) ...")
        subprocess.run(["cp", "-a", "--reflink=always", os.path.join(root, ".lake", "packages"),
                        os.path.join(fx, ".lake", "packages")], check=True)
    cases = sorted(d for d in os.listdir(tests) if d != "base" and os.path.isfile(os.path.join(tests, d, "EXPECT")))
    if only:
        cases = [c for c in cases if c in only]
    results = []
    for case in cases:
        for x in ("QS", "QS.lean", "STATEMENTS.md", "comparator.json", "blind_out"):
            p = os.path.join(fx, x)
            if os.path.isdir(p):
                shutil.rmtree(p)
            elif os.path.exists(p):
                os.remove(p)
        for src in (os.path.join(tests, "base"), os.path.join(tests, case)):
            for d, dirs, fs in os.walk(src):
                for f in fs:
                    if f == "EXPECT":
                        continue
                    rel = os.path.relpath(os.path.join(d, f), src)
                    os.makedirs(os.path.dirname(os.path.join(fx, rel)), exist_ok=True)
                    shutil.copy2(os.path.join(d, f), os.path.join(fx, rel))
        exp = {"exit": "0", "args": "", "grep": [], "filegrep": [], "filenogrep": []}
        for line in read(os.path.join(tests, case, "EXPECT")).split("\n"):
            if line.strip() and not line.startswith("#"):
                key, _, val = line.partition(" ")
                if key in ("grep", "filegrep", "filenogrep"):
                    exp[key].append(val)
                else:
                    exp[key] = val
        cmd = [sys.executable, os.path.join(fx, "check.py")] + exp["args"].split()
        log = os.path.join(fx, "%s.log" % case)
        with open(log, "w") as f:
            rc = subprocess.run(cmd, cwd=fx, stdout=f, stderr=subprocess.STDOUT).returncode
        out = read(log)
        if rc in (3, 124, 137, 143) or rc < 0:
            raise Unfinished("selftest case %s: exit %d" % (case, rc))
        missing = [g for g in exp["grep"] if not re.search(g, out, re.M)]
        for kind in ("filegrep", "filenogrep"):
            for spec in exp[kind]:
                path, _, rx = spec.partition(" ")
                p = os.path.join(fx, path)
                found = os.path.isfile(p) and re.search(rx, read(p), re.M) is not None
                if found != (kind == "filegrep"):
                    missing.append("%s %s" % (kind, spec))
        ok = str(rc) == exp["exit"] and not missing
        results.append(ok)
        print("%-24s %s  (exit %d, expected %s%s)" % (case, "ok  " if ok else "WRONG", rc, exp["exit"],
              "; missing: " + " | ".join(missing) if missing else ""))
        if not ok:
            print("    log: %s" % os.path.relpath(log, root))
    print("selftest: %d of %d cases as expected" % (sum(results), len(results)))
    return 0 if all(results) else 1


def main(argv):
    signal.signal(signal.SIGTERM, on_term)
    signal.signal(signal.SIGINT, on_term)
    root = HERE
    try:
        if argv[:1] == ["blind"]:
            return blind(root, argv[1:])
        if argv[:1] == ["selftest"]:
            return selftest(root, argv[1:])
        bad = [a for a in argv if a not in ("--comparator", "--paranoid")]
        if bad:
            print(__doc__)
            return 2
        return check(root, comparator="--comparator" in argv, paranoid="--paranoid" in argv)
    except Unfinished as e:
        print("\nUNFINISHED: %s" % e)
        return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
