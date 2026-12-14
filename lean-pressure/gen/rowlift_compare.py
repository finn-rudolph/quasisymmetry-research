"""M200. Compare two lean4export (format 3.1.0) exports declaration by declaration, structurally.

Run from the repository root (exports in lean-pressure/scratch/M200_replay, see swarm/M200/result.md):

    swarm/sw run M200 lean-pressure/gen/rowlift_compare.py BASE.ndjson NEW.ndjson ROOT [ROOT ...]

Every name, level and expression of an export is rebuilt as a structural Merkle hash (constructor, de Bruijn
indices, literal values, constant names as strings, universe levels; a reference is the hash of what it refers
to, never the export's line number), so two declarations compare equal iff they are the same term up to the
names and annotations of bound variables (alpha-equivalence), independent of the numbering of either file.
Binder names are left out on purpose: lean4export shares alpha-equivalent subterms (Lean's `Expr` equality
ignores them), so which binder name an export keeps depends on the order of its traversal (M200 found
`QS.Cert.noCarryN` with different binder names in two exports of the same compiled module).

For the ROOT declarations (the public theorems), the script checks:
1. the statement: the type and the universe parameters of each root are identical;
2. the statement closure: every constant reachable from the roots' types through types, definition values,
   inductive types, constructors and recursors (not through theorem values, which are proofs) exists in both
   exports with an identical declaration (kind, universe parameters, type, value; inductives in full). This
   covers the data the statements are about (multipliers, jets, rates, constants, `Model`, `eval`, ...).
It then lists, for information, the declarations only in one export and those in both that differ.
Exit 0 iff 1 and 2 hold.
"""
import hashlib
import json
import sys


def H(*parts):
    h = hashlib.blake2b(digest_size=20)
    for p in parts:
        b = p if isinstance(p, bytes) else str(p).encode()
        h.update(len(b).to_bytes(4, "little"))
        h.update(b)
    return h.digest()


class Export:
    def __init__(self, path):
        self.path = path
        self.names = {0: ""}
        self.levels = {0: H("zero")}
        self.exprs = {}
        self.consts = {}
        self.children = {}
        self.decls = {}
        with open(path) as f:
            for line in f:
                d = json.loads(line)
                if "in" in d:
                    self._name(d)
                elif "il" in d:
                    self._level(d)
                elif "ie" in d:
                    self._expr(d)
                elif "meta" in d:
                    self.meta = d["meta"]
                else:
                    (kind, rec), = d.items()
                    self._decl(kind, rec)

    def _name(self, d):
        i = d["in"]
        if "str" in d:
            pre = self.names[d["str"]["pre"]]
            self.names[i] = (pre + "." if pre else "") + d["str"]["str"]
        else:
            pre = self.names[d["num"]["pre"]]
            self.names[i] = (pre + "." if pre else "") + str(d["num"]["i"])

    def _level(self, d):
        i = d["il"]
        if "succ" in d:
            self.levels[i] = H("succ", self.levels[d["succ"]])
        elif "max" in d:
            a, b = d["max"]
            self.levels[i] = H("max", self.levels[a], self.levels[b])
        elif "imax" in d:
            a, b = d["imax"]
            self.levels[i] = H("imax", self.levels[a], self.levels[b])
        elif "param" in d:
            self.levels[i] = H("param", self.names[d["param"]])
        else:
            raise ValueError(d)

    def _expr(self, d):
        i = d["ie"]
        e = self.exprs
        if "bvar" in d:
            h = H("bvar", d["bvar"])
        elif "sort" in d:
            h = H("sort", self.levels[d["sort"]])
        elif "const" in d:
            c = d["const"]
            h = H("const", self.names[c["name"]], *[self.levels[u] for u in c["us"]])
            self.consts[i] = self.names[c["name"]]
        elif "app" in d:
            h = H("app", e[d["app"]["fn"]], e[d["app"]["arg"]])
            self.children[i] = (d["app"]["fn"], d["app"]["arg"])
        elif "lam" in d or "forallE" in d:
            k = "lam" if "lam" in d else "forallE"
            b = d[k]
            h = H(k, e[b["type"]], e[b["body"]])
            self.children[i] = (b["type"], b["body"])
        elif "letE" in d:
            b = d["letE"]
            h = H("letE", e[b["type"]], e[b["value"]], e[b["body"]], b.get("nondep", False))
            self.children[i] = (b["type"], b["value"], b["body"])
        elif "proj" in d:
            b = d["proj"]
            h = H("proj", self.names[b["typeName"]], b["idx"], e[b["struct"]])
            self.children[i] = (b["struct"],)
        elif "natVal" in d:
            h = H("nat", d["natVal"])
        elif "strVal" in d:
            h = H("str", d["strVal"])
        elif "mdata" in d:
            h = e[d["mdata"]["expr"]]
            self.children[i] = (d["mdata"]["expr"],)
        else:
            raise ValueError(d)
        e[i] = h

    def _decl(self, kind, rec):
        if kind == "inductive":
            for t in rec["types"]:
                self.decls[self.names[t["name"]]] = ("inductive", rec)
            for c in rec["ctors"]:
                self.decls[self.names[c["name"]]] = ("inductive", rec)
            for r in rec["recs"]:
                self.decls[self.names[r["name"]]] = ("inductive", rec)
        else:
            self.decls[self.names[rec["name"]]] = (kind, rec)

    def canon(self, obj, key=None):
        """A declaration record with every name, expression and level id replaced by its string or hash."""
        if isinstance(obj, dict):
            return tuple((k, self.canon(obj[k], k)) for k in sorted(obj))
        if isinstance(obj, list):
            return tuple(self.canon(x, key) for x in obj)
        if isinstance(obj, int) and not isinstance(obj, bool):
            if key in ("type", "value", "rhs"):
                return self.exprs[obj].hex()
            if key in ("name", "induct", "all", "levelParams", "ctor", "ctors"):
                return self.names[obj]
        return obj

    def fingerprint(self, name, with_proof=True):
        kind, rec = self.decls[name]
        if kind == "thm" and not with_proof:
            rec = {k: v for k, v in rec.items() if k != "value"}
        return H(kind, repr(self.canon(rec)))

    def refs(self, expr_id, seen_e, out):
        stack = [expr_id]
        while stack:
            i = stack.pop()
            if i in seen_e:
                continue
            seen_e.add(i)
            if i in self.consts:
                out.add(self.consts[i])
            stack.extend(self.children.get(i, ()))


def statement_closure(ex, roots):
    """Constants reachable from the roots' types, through types, definition values and inductive records."""
    todo, seen, seen_e = list(roots), set(), set()
    while todo:
        n = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        if n not in ex.decls:
            continue
        kind, rec = ex.decls[n]
        ids = []
        if kind == "inductive":
            ids += [t["type"] for t in rec["types"]] + [c["type"] for c in rec["ctors"]]
            for r in rec["recs"]:
                ids.append(r["type"])
                ids += [rule["rhs"] for rule in r["rules"]]
        else:
            ids.append(rec["type"])
            if kind in ("def", "opaque") and "value" in rec:
                ids.append(rec["value"])
        refs = set()
        for i in ids:
            ex.refs(i, seen_e, refs)
        todo += [r for r in refs if r not in seen]
    return seen


def show(B, N, names):
    """The fields of each declaration that differ between the exports."""
    for n in names:
        print(n, B.decls[n][0], N.decls[n][0])
        for a, b in zip(B.canon(B.decls[n][1]), N.canon(N.decls[n][1])):
            if a != b:
                print("   base", str(a)[:400])
                print("   new ", str(b)[:400])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--show=")]
    base, new, roots = args[0], args[1], args[2:]
    B = Export(base)
    N = Export(new)
    shown = [a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--show=")]
    if shown:
        show(B, N, shown)
        return
    print(f"base {base}: {len(B.decls)} declarations; new {new}: {len(N.decls)} declarations")
    ok = True
    print("1. statements")
    for r in roots:
        kb, rb = B.decls[r]
        kn, rn = N.decls[r]
        same_t = B.exprs[rb["type"]] == N.exprs[rn["type"]]
        same_u = [B.names[x] for x in rb["levelParams"]] == [N.names[x] for x in rn["levelParams"]]
        same_p = B.exprs[rb["value"]] == N.exprs[rn["value"]]
        print(f"   {r}: kind {kb}/{kn}, type {'identical' if same_t else 'DIFFERENT'}, universe parameters "
              f"{'identical' if same_u else 'DIFFERENT'}, proof term {'identical' if same_p else 'different'}")
        ok &= same_t and same_u and kb == kn
    cb, cn = statement_closure(B, roots), statement_closure(N, roots)
    print(f"2. statement closure: {len(cb)} constants (base), {len(cn)} (new)")
    if cb != cn:
        ok = False
        print("   DIFFERENT sets; only base:", sorted(cb - cn)[:20], "only new:", sorted(cn - cb)[:20])
    both = sorted(cb & cn)
    missing = [n for n in both if (n in B.decls) != (n in N.decls) or n not in B.decls]
    diff = [n for n in both if n in B.decls and n in N.decls
            and B.fingerprint(n, with_proof=False) != N.fingerprint(n, with_proof=False)]
    print(f"   identical declarations: {len(both) - len(diff) - len(missing)} of {len(both)}; "
          f"different: {len(diff)}; missing in an export: {len(missing)}")
    for n in diff[:20] + missing[:20]:
        print("   DIFFERENT or MISSING:", n)
    ok &= not diff and not missing
    data = sorted(n for n in cb if n.startswith("QS."))
    print(f"   project constants in the statement closure ({len(data)}): " + " ".join(data))
    only_b = sorted(set(B.decls) - set(N.decls))
    only_n = sorted(set(N.decls) - set(B.decls))
    changed = sorted(n for n in set(B.decls) & set(N.decls) if B.fingerprint(n) != N.fingerprint(n))
    print(f"3. whole exports: {len(only_b)} declarations only in base, {len(only_n)} only in new, "
          f"{len(changed)} in both with a different declaration")
    for title, lst in (("only base", only_b), ("only new", only_n), ("different", changed)):
        qs = [n for n in lst if n.startswith("QS.")]
        print(f"   {title} ({len(lst)}; {len(qs)} in QS): " + " ".join(qs[:60]) + (" ..." if len(qs) > 60 else ""))
    print("RESULT: " + ("statements and statement closures IDENTICAL" if ok else "DIFFERENCES FOUND"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
