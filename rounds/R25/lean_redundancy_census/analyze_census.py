#!/usr/bin/env python3
"""Join the census (census_body.lean's output) with the module costs; write the tables of the README.

usage: analyze_census.py <census dir> <module_costs.tsv> <lean-pressure dir> <out dir>

<census dir> holds consts.tsv, sizes.tsv, imports.tsv and use_edges.tsv of job 33917256 (cluster out/ORCH/census/main3/census).
Writes into <out dir>:
  modules.txt          one row per module of the top closure: declarations, use, lines, cost, peak
  unused_decls.txt     every user-level declaration of the top closure that the top roots do not reach
  duplicates.txt       groups of user-level theorems with equal statements (k0, k1, k2) and of equal definitions
  summary.txt          the totals quoted in README.md
"""
import collections, importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
spec = importlib.util.spec_from_file_location("check", os.path.join(REPO, "lean", "check.py"))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

TOP_MODULES = ["QS.Proofs.PressureRigidity", "QS.Proofs.Rigidity", "QS.Proofs.Rigidity_witness",
               "QS.Proofs.AngularRigidity_witness_resonant", "QS.Proofs.AngularRigidity_witness_varying",
               "QS.Proofs.ForceFreeProfile_witness"]


def read_tsv(path):
    with open(path) as f:
        head = f.readline().rstrip("\n").split("\t")
        for ln in f:
            p = ln.rstrip("\n").split("\t")
            if len(p) == len(head):
                yield dict(zip(head, p))


def longest_path(nodes, deps, w):
    """Longest weighted path through `nodes` (deps: node -> set of nodes it needs)."""
    memo = {}
    order = []
    seen = set()

    def visit(n):
        stack = [(n, iter(deps.get(n, ())))]
        seen.add(n)
        while stack:
            m, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                stack.pop()
                order.append(m)
            elif nxt in nodes and nxt not in seen:
                seen.add(nxt)
                stack.append((nxt, iter(deps.get(nxt, ()))))
    for n in nodes:
        if n not in seen:
            visit(n)
    best = {}
    for n in order:                      # dependencies first
        b, via = 0.0, None
        for d in deps.get(n, ()):
            if d in nodes and best[d][0] > b:
                b, via = best[d][0], d
        best[n] = (b + w.get(n, 0.0), via)
    end = max(nodes, key=lambda n: best[n][0])
    path, n = [], end
    while n is not None:
        path.append(n)
        n = best[n][1]
    return best[end][0], path


def main(argv):
    cdir, costs, root, odir = argv[1:5]
    os.makedirs(odir, exist_ok=True)
    cost = {r["module"]: r for r in read_tsv(costs)}
    imports = collections.defaultdict(set)
    for ln in open(os.path.join(cdir, "imports.tsv")):
        a, b = ln.rstrip("\n").split("\t")
        imports[a].add(b)
    # the top closure by imports
    top, todo = set(), list(TOP_MODULES)
    while todo:
        m = todo.pop()
        if m not in top:
            top.add(m)
            todo.extend(imports.get(m, ()))
    sizes = {}
    for r in read_tsv(os.path.join(cdir, "sizes.tsv")):
        sizes[r["name"]] = (int(r["type_objs"]), int(r["value_objs"]))
    consts = list(read_tsv(os.path.join(cdir, "consts.tsv")))
    # Lean realizes some auxiliary constants (equation lemmas and the like) on demand in every module that needs
    # them, so one name can be stored in several modules; such a copy does not make its module needed
    nmods = collections.Counter(c["name"] for c in consts)
    realized = {n for n, k in nmods.items() if k > 1}
    # source lines per module, for the line spans
    nlines = {}
    for m in top:
        p = os.path.join(root, m.replace(".", "/") + ".lean")
        nlines[m] = sum(1 for _ in open(p)) if os.path.exists(p) else 0
    per = collections.defaultdict(lambda: collections.Counter())
    unused = []
    # user-level declarations; every other constant is charged to the user declaration it belongs to
    # (foo._proof_1, foo.match_1, foo.eq_1 -> foo); structure-generated constants are charged to nobody
    user = {c["name"]: c for c in consts if c["user"] == "1"}
    owner_objs = collections.Counter()
    for c in consts:
        if c["module"] not in top:
            continue
        tz, vz = sizes.get(c["name"], (0, 0))
        if c["user"] == "1":
            owner_objs[c["name"]] += tz + vz
        else:
            o = check.user_name(c["name"])
            if o in user and user[o]["module"] == c["module"]:
                owner_objs[o] += tz + vz
    for c in consts:
        m = c["module"]
        if m not in top:
            continue
        reachT = "T" in c["reach"]
        st = per[m]
        st["consts"] += 1
        if reachT and c["name"] not in realized:
            st["reached"] += 1
        if c["user"] != "1":
            continue
        st["user"] += 1
        span = int(c["line1"]) - int(c["line0"]) + 1 if int(c["line0"]) else 0
        st["user_lines"] += span
        gen = "p" in c["flags"] or c["kind"] in ("ctor", "induct", "rec")
        if not gen:
            st["objs"] += owner_objs[c["name"]]
        if reachT:
            st["user_reached"] += 1
        else:
            st["unused_gen" if gen else "unused"] += 1
            if not gen:
                st["unused_lines"] += span
                st["objs_unused"] += owner_objs[c["name"]]
                unused.append((m, c["name"], c["kind"], c["flags"], c["line0"], c["line1"], span,
                               owner_objs[c["name"]], c["reach"]))
    # module rows
    rows = []
    for m in sorted(top):
        st = per[m]
        cr = cost.get(m, {})
        cs = float(cr.get("cost_s") or 0)
        pk = float(cr.get("peak_gb") or 0) if cr.get("peak_gb") else None
        status = "used" if st["reached"] else "dead"
        objs_share = st["objs_unused"] / st["objs"] if st["objs"] else 0.0
        rows.append(dict(module=m, status=status, consts=st["consts"], reached=st["reached"], user=st["user"],
                         user_reached=st["user_reached"], unused=st["unused"], unused_gen=st["unused_gen"],
                         lines=nlines[m], unused_lines=st["unused_lines"], objs=st["objs"],
                         unused_objs_share=round(objs_share, 3), cost_s=cs, cost_src=cr.get("cost_src", ""),
                         peak_gb=pk, home=cr.get("m273_home", "")))
    keys = list(rows[0].keys())
    with open(os.path.join(odir, "modules.txt"), "w") as f:
        f.write("\t".join(keys) + "\n")
        for r in sorted(rows, key=lambda r: -r["cost_s"]):
            f.write("\t".join("" if r[k] is None else str(r[k]) for k in keys) + "\n")
    with open(os.path.join(odir, "unused_decls.txt"), "w") as f:
        f.write("module\tname\tkind\tflags\tline0\tline1\tlines\tobjs\treached_from\n")
        for u in sorted(unused):
            f.write("\t".join(str(x) for x in u) + "\n")
    # duplicates among user-level theorems (not projections or instances) and definitions
    groups = {}
    for key in ("k0", "k1", "k2"):
        g = collections.defaultdict(list)
        for c in consts:
            if c["user"] == "1" and c["kind"] == "thm" and not set(c["flags"]) & set("pi") and c[key]:
                g[c[key]].append(c)
        groups[key] = {k: v for k, v in g.items() if len(v) > 1}
    gd = collections.defaultdict(list)
    for c in consts:
        if c["user"] == "1" and c["kind"] == "def" and c["vh"] and "i" not in c["flags"]:
            gd[c["vh"]].append(c)
    groups["def"] = {k: v for k, v in gd.items() if len(v) > 1}
    with open(os.path.join(odir, "duplicates.txt"), "w") as f:
        f.write("level\tgroup\tsize\tmodule\tname\tkind\tlines\tvalue_objs\treach\ttop_closure\n")
        seen0 = set()
        for level in ("k0", "k1", "k2", "def"):
            for gi, (k, v) in enumerate(sorted(groups[level].items(), key=lambda kv: -len(kv[1]))):
                names = frozenset(c["name"] for c in v)
                if level in ("k1", "k2") and names in seen0:
                    continue                       # the same group at a finer level
                seen0.add(names)
                for c in sorted(v, key=lambda c: c["name"]):
                    span = int(c["line1"]) - int(c["line0"]) + 1 if int(c["line0"]) else 0
                    f.write("%s\t%s\t%d\t%s\t%s\t%s\t%d\t%d\t%s\t%s\n" % (
                        level, k, len(v), c["module"], c["name"], c["kind"], span,
                        sizes.get(c["name"], (0, 0))[1], c["reach"], "T" if c["module"] in top else "-"))
    # summary
    out = []
    P = out.append
    dead = [r for r in rows if r["status"] == "dead"]
    used = [r for r in rows if r["status"] == "used"]
    tot_cost = sum(r["cost_s"] for r in rows)
    P("top closure: %d modules, %d lines, cost %.0f s; peak %.0f GB" % (
        len(rows), sum(r["lines"] for r in rows), tot_cost, max((r["peak_gb"] or 0) for r in rows)))
    P("dead modules (no constant reached from the top roots): %d, %d lines, cost %.0f s, max peak %.1f GB" % (
        len(dead), sum(r["lines"] for r in dead), sum(r["cost_s"] for r in dead),
        max([(r["peak_gb"] or 0) for r in dead] or [0])))
    P("used modules: %d, %d lines, cost %.0f s, max peak %.1f GB" % (
        len(used), sum(r["lines"] for r in used), sum(r["cost_s"] for r in used),
        max((r["peak_gb"] or 0) for r in used)))
    nu = sum(r["unused"] for r in used)
    P("user declarations in used modules: %d, unreached %d (+%d structure-generated), unreached lines %d" % (
        sum(r["user"] for r in used), nu, sum(r["unused_gen"] for r in used), sum(r["unused_lines"] for r in used)))
    est = sum(r["cost_s"] * r["unused_objs_share"] for r in used)
    P("cost of used modules weighted by the unreached share of their term objects: %.0f s" % est)
    P("dead modules by cost:")
    for r in sorted(dead, key=lambda r: -r["cost_s"])[:40]:
        P("  %-60s %8.1f s  peak %6s  lines %6d  %s" % (r["module"], r["cost_s"], r["peak_gb"], r["lines"],
                                                        r["home"]))
    P("used modules with the largest unreached share x cost:")
    for r in sorted(used, key=lambda r: -r["cost_s"] * r["unused_objs_share"])[:40]:
        P("  %-60s %8.1f s  unreached objs %.3f  unreached decls %d/%d  peak %s" % (
            r["module"], r["cost_s"], r["unused_objs_share"], r["unused"], r["user"], r["peak_gb"]))
    # critical paths
    w = {r["module"]: r["cost_s"] for r in rows}
    cp, path = longest_path(set(w), imports, w)
    P("critical path by imports: %.0f s through %d modules" % (cp, len(path)))
    P("  " + " -> ".join("%s %.0f" % (m.split(".")[-1], w[m]) for m in path if w[m] >= 100))
    w0 = {m: (0.0 if any(r["module"] == m and r["status"] == "dead" for r in dead) else c) for m, c in w.items()}
    deadset = {r["module"] for r in dead}
    w0 = {m: (0.0 if m in deadset else c) for m, c in w.items()}
    cp0, path0 = longest_path(set(w), imports, w0)
    P("critical path by imports with dead modules free: %.0f s" % cp0)
    P("  " + " -> ".join("%s %.0f" % (m.split(".")[-1], w0[m]) for m in path0 if w0[m] >= 100))
    # use edges; census_body.lean charged a constant stored in several modules to the last of them, so an edge
    # A -> B with B outside A's import closure is such a charge and is dropped
    clo = {}
    def closure_of(m):
        if m not in clo:
            out, todo = set(), [m]
            while todo:
                x = todo.pop()
                if x not in out:
                    out.add(x)
                    todo.extend(imports.get(x, ()))
            clo[m] = out
        return clo[m]
    uses = collections.defaultdict(set)
    dropped = 0
    for ln in open(os.path.join(cdir, "use_edges.tsv")):
        a, b = ln.rstrip("\n").split("\t")
        if a in top and b in closure_of(a):
            uses[a].add(b)
        else:
            dropped += 1
    P("use edges: %d kept, %d dropped (target outside the source's import closure, or source outside the top closure)"
      % (sum(len(v) for v in uses.values()), dropped))
    usedset = {r["module"] for r in used}
    cpu, pathu = longest_path(usedset, uses, w)
    P("critical path by use (module B after A only if a reached constant of B uses one of A): %.0f s" % cpu)
    P("  " + " -> ".join("%s %.0f" % (m.split(".")[-1], w[m]) for m in pathu if w[m] >= 100))
    open(os.path.join(odir, "summary.txt"), "w").write("\n".join(out) + "\n")
    print("\n".join(out[:8]))


if __name__ == "__main__":
    main(sys.argv)
