"""Tests of swarm/facts.py on a small synthetic graph (run: .venv/bin/python -m pytest -q swarm/test_facts.py)."""
import importlib.util
import io
import json
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location("facts", Path(__file__).resolve().parent / "facts.py")
facts = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(facts)

REVIEW = """Last updated 2026-11-20 10:00 by a referee

# L1 review

## Verdicts

1. **Lemma A.** **ACCEPTED.**
2. **Theorem B.** **ACCEPTED (exact).**
   - A nested remark.
3. **Lemma C.** Accepted in
   outline (the wrapped grade still counts).
**R4. Something.** CLAIM.
**R4b. Something else.** CLAIM.

## Errors and overstatements

1. A wording.

## Addendum (orchestrator): the cluster check L1-CHECK

Fine.
"""

REF3 = """# Referee report

## L2 (lane two), ended 14 Nov

- **Theorem: ACCEPTED.**

## L9 (lane nine), STOPPED by
## the usage limit

- **Corollary: ACCEPTED.**

## Cluster addendum to L2 (17 Nov 13:25)

Unit.
"""

LAYOUT = """
title = "Facts"
header = "Synthetic graph for the tests."

[[sections]]
name = "Main implications"
note = "Proved = refereed."
groups = ["Theorem C"]

[[sections]]
name = "Finite statements"
groups = ["W"]

[[sections]]
name = "Open questions"
groups = ["Q"]

[[sections]]
name = "Tools and engines"
groups = ["Tools"]

[headings]
"W" = "W (the whole and its parts)"
"Theorem C" = "Theorem C (the test implication)"
"""

TITLES = {}


def toml_value(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, list):
        return "[" + ", ".join(json.dumps(x) for x in v) + "]"
    return json.dumps(v)


def E(fid):
    """An edge 'id|title' to a fact written earlier in the test."""
    return f"{fid}|{TITLES[fid]}"


def write_fact(gdir, statement, title, *, kind="finite statement", group="W", status="open", tags=(),
               evidence=(), body="", fid=None, **extra):
    fid = fid or facts.fact_id(statement)
    TITLES[fid] = title
    lines = ["+++", f"id = {json.dumps(fid)}", f"title = {json.dumps(title)}",
             f"statement = {json.dumps(statement)}", f"kind = {json.dumps(kind)}", f"group = {json.dumps(group)}",
             f"tags = {toml_value(list(tags))}", f"status = {json.dumps(status)}",
             'updated = "2026-11-20 13:00 by the tests"']
    lines += [f"{k} = {toml_value(v)}" for k, v in extra.items()]
    for e in evidence:
        lines += ["", "[[evidence]]"] + [f"{k} = {toml_value(v)}" for k, v in e.items()]
    lines += ["+++", body]
    (gdir / f"{fid}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return fid


def ev(level, grade, ref=None, **kw):
    e = {"level": level, "grade": grade, "verdict": f"{grade} (test)"}
    if ref:
        e["verdict_refs"] = [ref]
    e.update(kw)
    return e


@pytest.fixture
def repo(tmp_path):
    """A valid graph: tool T; whole W (partial) with parts A (proved) and B (open); implication C; question Q."""
    g = tmp_path / "knowledge" / "graph"
    g.mkdir(parents=True)
    (tmp_path / "swarm" / "L1").mkdir(parents=True)
    (tmp_path / "swarm" / "L1" / "REVIEW.md").write_text(REVIEW, encoding="utf-8")
    (tmp_path / "ref3.md").write_text(REF3, encoding="utf-8")
    (tmp_path / "data.txt").write_text("evidence\n", encoding="utf-8")
    (g / "layout.toml").write_text(LAYOUT, encoding="utf-8")
    ids = {}
    ids["T"] = write_fact(g, "Engine E computes the system.", "Engine E", kind="tool", group="Tools",
                          status="proved", tags=["tool"],
                          evidence=[ev("exact", "ACCEPTED", "swarm/L1/REVIEW.md#1")])
    ids["W"] = write_fact(g, "W holds for all parameters.", "W", status="partial", tags=["AX"])
    ids["A"] = write_fact(g, "W holds on the line t = 0.", "W on t = 0", status="proved", part_of=E(ids["W"]),
                          tags=["AX"], evidence=[ev("exact", "ACCEPTED", "swarm/L1/REVIEW.md#2",
                                                    depends_on=[E(ids["T"])], files=["data.txt (row 3)"])])
    ids["B"] = write_fact(g, "W holds on the plane u = 1.", "W on u = 1", status="open", part_of=E(ids["W"]),
                          evidence=[ev("CLAIM", "CLAIM", "swarm/L1/REVIEW.md#R4", depends_on=[E(ids["A"])],
                                       primes="65521, 32003")], missing="over Q")
    ids["C"] = write_fact(g, "W implies the theorem C.", "Theorem C", kind="implication", group="Theorem C",
                          status="proved", assumes=[E(ids["W"])],
                          evidence=[ev("proved", "ACCEPTED", "ref3.md#L2")])
    ids["Q"] = write_fact(g, "Is there a proof of W over Q?", "Q1. W over Q", kind="open question", group="Q",
                          body=f"See [[{ids['A']}|W on t = 0]].")
    return tmp_path, g, ids


def load(root):
    return facts.Graph(root, root / "knowledge" / "graph")


def problems(root, severity="ERROR"):
    return [p for p in facts.check(load(root)) if p[0] == severity]


def messages(root, severity="ERROR"):
    return " | ".join(p[2] for p in problems(root, severity))


def test_valid_graph_has_no_errors(repo):
    root, _, _ = repo
    assert facts.check(load(root)) == []
    buf = io.StringIO()
    assert facts.main(["--root", str(root), "check"], out=buf) == 0
    assert "6 facts" in buf.getvalue() and "0 errors, 0 warnings" in buf.getvalue()


def test_id_normalisation():
    assert facts.fact_id("a  b\n c ") == facts.fact_id("a b c")
    assert facts.fact_id("x [[abcd1234|one title]]") == facts.fact_id("x [[abcd1234|another title]]")
    assert facts.fact_id("a b c") != facts.fact_id("a b d")
    buf = io.StringIO()
    facts.main(["id", "a", "b", "c"], out=buf)
    assert buf.getvalue().strip() == facts.fact_id("a b c")


def test_id_freezes_the_statement(repo):
    root, g, ids = repo
    path = g / f"{ids['A']}.md"
    path.write_text(path.read_text().replace("on the line t = 0", "on the line t = 1"))
    assert "does not match the statement" in messages(root)


def test_file_name_must_be_the_id(repo):
    root, g, ids = repo
    (g / f"{ids['A']}.md").rename(g / "00000000.md")
    assert "file name must be" in messages(root)


def test_reference_must_resolve_with_the_right_title(repo):
    root, g, ids = repo
    q = g / f"{ids['Q']}.md"
    text = q.read_text()
    q.write_text(text.replace("|W on t = 0]]", "|W on t = 0, old title]]"))
    assert "differs from the title" in messages(root)
    q.write_text(text.replace(ids["A"], "deadbeef"))
    assert "unknown fact [[deadbeef]]" in messages(root)
    q.write_text(text.replace("|W on t = 0]]", "]]"))
    assert "needs its title" in messages(root)


def test_edges_carry_checked_titles(repo):
    root, g, ids = repo
    write_fact(g, "D uses something missing.", "D", assumes=["feedface|Nothing"], supersedes=[ids["W"]],
               evidence=[ev("CLAIM", "CLAIM", "swarm/L1/REVIEW.md#1", depends_on=[f"{ids['T']}|Engine F"],
                            checked_by=["12345678|Nothing"])])
    msg = messages(root)
    assert "assumes: unknown fact 'feedface'" in msg
    assert f"supersedes: write '{ids['W']}|W' (id|title)" in msg
    assert "title 'Engine F' of" in msg and "is now 'Engine E'" in msg
    assert "checked_by: unknown fact '12345678'" in msg


def test_verdict_refs_are_checked(repo):
    root, g, _ = repo
    good = ["swarm/L1/REVIEW.md#1-2", "swarm/L1/REVIEW.md#R4b", "swarm/L1/REVIEW.md#Errors 1",
            "swarm/L1/REVIEW.md#L1-CHECK", "ref3.md#Cluster addendum to L2 (17 Nov 13:25)", "ref3.md#L2", "ref3.md"]
    write_fact(g, "Good references.", "Good", evidence=[ev("CLAIM", "CLAIM", r) for r in good])
    assert errors_free(root)
    bad = ["swarm/L1/REVIEW.md#5", "swarm/L1/REVIEW.md#1-5", "swarm/L1/REVIEW.md#Errors 2", "ref3.md#L3",
           "ref3.md#L", "missing.md#1"]
    write_fact(g, "Bad references.", "Bad", evidence=[ev("CLAIM", "CLAIM", r) for r in bad])
    msg = messages(root)
    for label in ["'5' not found", "'1-5' not found", "'Errors 2' not found", "'L3' not found", "'L' not found",
                  "verdict file not found: missing.md"]:
        assert label in msg
    write_fact(g, "A graded entry without its verdict.", "No refs", evidence=[ev("CLAIM", "ACCEPTED")])
    assert "needs verdict_refs" in messages(root)


def errors_free(root):
    return problems(root) == []


def test_quoted_grades_must_be_in_the_cited_verdict(repo):
    root, g, _ = repo
    # verdict 3 says "accepted in outline" across a line break; L9's text sits under a heading continued on a line
    write_fact(g, "Outline fact.", "Outline", status="proved",
               evidence=[ev("proved", "accepted in outline", "swarm/L1/REVIEW.md#3"),
                         ev("proved", "ACCEPTED", "ref3.md#L9")])
    assert errors_free(root)
    # an edited quote: verdict 2 is ACCEPTED, not "in outline"
    edited = ev("exact", "ACCEPTED", "swarm/L1/REVIEW.md#2")
    edited["verdict"] = "accepted in outline (exact) (L1 REVIEW, verdict 2)"
    write_fact(g, "Edited quote.", "Edited", evidence=[edited])
    assert "says 'in outline', the cited verdicts do not" in messages(root)
    # a grade the cited verdict does not give
    write_fact(g, "Wrong grade.", "Wrong grade", evidence=[ev("CLAIM", "ACCEPTED", "swarm/L1/REVIEW.md#R4")])
    assert "says 'accepted', the cited verdicts do not" in messages(root)


def test_evidence_files_must_exist(repo):
    root, g, _ = repo
    write_fact(g, "Cites a missing file.", "Missing file",
               evidence=[ev("CLAIM", "unrefereed", files=["nowhere.txt (Sec. 2)"])])
    assert "file not found: nowhere.txt" in messages(root)


def test_level_propagation(repo):
    root, g, ids = repo
    # B is open with CLAIM evidence: exact evidence may not rest on it
    write_fact(g, "D rests on B.", "D", status="open",
               evidence=[ev("exact", "none", depends_on=[E(ids["B"])], covers="one point")])
    assert "level exact is above the level of" in messages(root)


def test_level_cap_for_unproved_facts(repo):
    root, g, ids = repo
    s = write_fact(g, "S on samples.", "S", status="open", evidence=[ev("exact", "none", covers="20 slices")])
    graph = load(root)
    assert facts.LEVELS[graph.level(graph.facts[s])] == "CLAIM"
    assert facts.LEVELS[graph.level(graph.facts[ids["A"]])] == "exact"
    assert graph.level(graph.facts[ids["Q"]]) == facts.NONE_RANK


def test_tools_do_not_cap_the_level(repo):
    root, g, ids = repo
    t2 = write_fact(g, "Exporter X writes the system.", "Exporter X", kind="tool", group="Tools", status="open",
                    evidence=[ev("CLAIM", "CLAIM", "swarm/L1/REVIEW.md#R4")])
    write_fact(g, "E is exact relative to exporter X.", "E", status="proved",
               evidence=[ev("exact", "ACCEPTED", "swarm/L1/REVIEW.md#2", depends_on=[E(t2)])])
    assert errors_free(root)


def test_cycles_are_found(repo):
    root, g, _ = repo
    x_statement, y_statement = "X holds.", "Y holds."
    x, y = facts.fact_id(x_statement), facts.fact_id(y_statement)
    TITLES[x], TITLES[y] = "X", "Y"
    write_fact(g, x_statement, "X", evidence=[ev("CLAIM", "CLAIM", "ref3.md#L2", depends_on=[E(y)])])
    write_fact(g, y_statement, "Y", evidence=[ev("CLAIM", "CLAIM", "ref3.md#L2", depends_on=[E(x)])])
    assert "cycle in depends_on" in messages(root)
    assert facts.find_cycles({"a": ["b"], "b": ["c"], "c": ["a"], "d": ["a"]}) == [["a", "b", "c", "a"]]


def test_status_consistency(repo):
    root, g, ids = repo
    write_fact(g, "P is claimed proved.", "P", status="proved", evidence=[ev("CLAIM", "CLAIM", "ref3.md#L2")])
    write_fact(g, "P2 is proved on a CLAIM grade.", "P2", status="proved",
               evidence=[ev("exact", "CLAIM", "swarm/L1/REVIEW.md#R4")])
    write_fact(g, "R is partial without parts.", "R", status="partial")
    write_fact(g, "S is superseded by nobody.", "S", status="superseded")
    write_fact(g, "U restates W.", "U", supersedes=[E(ids["W"])])
    msg = messages(root)
    assert msg.count("needs an entry without 'covers' at level proved or exact with grade ACCEPTED") == 2
    assert "status partial needs" in msg
    assert "no fact supersedes it" in msg
    assert "not 'superseded'" in msg


def test_proved_without_referee_grade_warns_unless_explained(repo):
    root, g, _ = repo
    write_fact(g, "L is a published result.", "L", status="proved", evidence=[ev("proved", "none")])
    assert "without a referee grade" in messages(root, "WARNING")
    write_fact(g, "L is a published result.", "L", status="proved",
               evidence=[ev("proved", "none", note="Published; no referee of the project graded it.")])
    assert "without a referee grade" not in messages(root, "WARNING")


def test_refuted_part_refutes_the_whole(repo):
    root, g, ids = repo
    write_fact(g, "W fails on u = 2.", "W on u = 2", status="refuted", part_of=E(ids["W"]),
               evidence=[ev("exact", "ACCEPTED", "swarm/L1/REVIEW.md#2")])
    assert "is refuted, but the whole is partial" in messages(root)


def test_open_with_a_proved_part_must_be_partial(repo):
    root, g, ids = repo
    path = g / f"{ids['W']}.md"
    path.write_text(path.read_text().replace('status = "partial"', 'status = "open"'))
    assert "use partial" in messages(root)


def test_open_with_an_exact_covers_entry_must_be_partial(repo):
    root, g, _ = repo
    write_fact(g, "S holds for every jet.", "S", evidence=[ev("exact", "none", covers="40 jets")])
    assert "settles part of the statement: use partial" in messages(root)
    write_fact(g, "S2 holds for every jet.", "S2", evidence=[ev("CLAIM", "none", covers="slices")])
    assert sum("settles part of the statement" in p[2] for p in problems(root)) == 1   # a CLAIM slice does not


def test_titles_without_square_brackets(repo):
    root, g, _ = repo
    write_fact(g, "D of index 1 vanishes.", "D[1,0] vanishes")
    assert "title contains '[' or ']'" in messages(root)


def test_unknown_fields_and_values(repo):
    root, g, _ = repo
    write_fact(g, "Odd fields.", "Odd", kind="theorem", status="done", colour="red")
    msg = messages(root)
    assert "unknown field 'colour'" in msg and "kind 'theorem'" in msg and "status 'done'" in msg


def test_duplicate_titles(repo):
    root, g, _ = repo
    write_fact(g, "Another statement with an old title.", "W on t = 0")
    assert "title 'W on t = 0' is used by" in messages(root)


def test_revoke_closure(repo):
    root, g, ids = repo
    graph = load(root)
    at_risk, loses = facts.revoke_closure(graph, ids["T"])
    assert set(at_risk) == {ids["A"], ids["B"], ids["W"]}      # W: both its parts drop
    assert at_risk[ids["A"]] == ids["T"] and at_risk[ids["B"]] == ids["A"]
    at_risk, loses = facts.revoke_closure(graph, ids["B"])
    assert at_risk == {} and set(loses) == {ids["W"]}         # W keeps its proved part A
    assert facts.revoke_closure(graph, ids["C"]) == ({}, {})
    buf = io.StringIO()
    assert facts.main(["--root", str(root), "revoke", ids["A"], "--dry-run"], out=buf) == 0
    text = buf.getvalue()
    assert "2 facts would lose their status or level" in text and "(part)" in text
    buf = io.StringIO()
    facts.main(["--root", str(root), "revoke", ids["W"], "--dry-run"], out=buf)
    assert "0 facts would lose" in buf.getvalue() and "Assumed as a hypothesis" in buf.getvalue()
    assert facts.main(["--root", str(root), "revoke", ids["A"]], out=io.StringIO()) == 2


def test_cross_checks_do_not_propagate(repo):
    root, g, ids = repo
    t2 = write_fact(g, "Engine F is a second engine.", "Engine F", kind="tool", group="Tools", status="open",
                    evidence=[ev("CLAIM", "CLAIM", "swarm/L1/REVIEW.md#R4")])
    x = write_fact(g, "X holds everywhere.", "X", status="proved",
                   evidence=[ev("exact", "ACCEPTED", "swarm/L1/REVIEW.md#2", depends_on=[E(ids["T"])]),
                             ev("CLAIM", "CLAIM", "swarm/L1/REVIEW.md#R4", checked_by=[E(t2)])])
    y = write_fact(g, "Y holds everywhere.", "Y", status="proved",
                   evidence=[ev("exact", "ACCEPTED", "swarm/L1/REVIEW.md#2", depends_on=[E(ids["T"])]),
                             ev("CLAIM", "CLAIM", "swarm/L1/REVIEW.md#R4", depends_on=[E(t2)])])
    assert errors_free(root)
    graph = load(root)
    at_risk, loses = facts.revoke_closure(graph, t2)
    assert at_risk == {} and set(loses) == {y}                # x: only cross-checked; y: loses an entry only
    at_risk, _ = facts.revoke_closure(graph, ids["T"])
    assert {x, y} <= set(at_risk)
    buf = io.StringIO()
    facts.main(["--root", str(root), "revoke", t2, "--dry-run"], out=buf)
    assert "Cross-checked by it" in buf.getvalue() and "X [" in buf.getvalue()
    text = facts.render(graph, facts.select(graph))
    assert "Checked by: Engine F [" in text


def test_render_sections_and_filters(repo):
    root, _, ids = repo
    graph = load(root)
    text = facts.render(graph, facts.select(graph))
    assert text.index("## Main implications") < text.index("## Finite statements") < text.index("## Open questions")
    assert "### W (the whole and its parts)" in text
    assert text.index("#### W [") < text.index("##### W on t = 0") < text.index("##### W on u = 1")
    # a single-fact group merges its heading; implications say they are implications
    assert "#### Theorem C (the test implication) [" in text and "\n### Theorem C" not in text
    assert "proved as an implication from W" in text
    assert "Assumes: W [" in text and "needs no further finite input" not in text
    assert "ACCEPTED (test)" in text and "[exact] ACCEPTED (test)" in text
    assert "\nW holds on the line t = 0." in text                # the statement under its heading
    assert "See W on t = 0 [" in text and "proved]" in text
    assert "Primes: 65521, 32003." in text
    assert "Tools: Engine E." in text and "Files:" not in text
    only_open = facts.render(graph, facts.select(graph, only_open=True))
    assert f"[{ids['B']}]: open" in only_open and f"#### W on t = 0" not in only_open
    assert "Theorem C" not in only_open
    by_group = facts.render(graph, facts.select(graph, group="theorem"))
    assert "Theorem C (the test implication)" in by_group and "#### W [" not in by_group
    assert "parts: W on t = 0" in by_group                    # the parts are not rendered there
    by_tag = facts.render(graph, facts.select(graph, tag="ax"))
    assert "W on t = 0" in by_tag and "Engine E [" not in by_tag
    assert "- **Engine E** [" in text                         # tools are compact unless --tools
    by_topic = facts.render(graph, facts.select(graph, topic="ax"))      # a tag
    assert "W on t = 0" in by_topic and "Theorem C" not in by_topic
    by_topic = facts.render(graph, facts.select(graph, topic="theorem c"))   # a group
    assert "Theorem C" in by_topic and "#### W [" not in by_topic


def test_render_index(repo):
    root, g, ids = repo
    graph = load(root)
    index = facts.render(graph, facts.select(graph), index=True)
    assert index.startswith("# Facts: index") and "Orientation only." in index
    assert f"- Theorem C (the test implication) [{ids['C']}]: proved as an implication from W [{ids['W']}, partial] " \
           "(proved | ACCEPTED)" in index
    assert f"- W [{ids['W']}]: partial\n" in index
    assert f"  - W on t = 0 [{ids['A']}]: proved (exact | ACCEPTED)" in index
    assert f"  - W on u = 1 [{ids['B']}]: open (CLAIM)" in index
    assert f"- Engine E [{ids['T']}]: proved (exact | ACCEPTED)" in index
    assert "Statement" not in index and "Tools:" not in index
    s = write_fact(g, "S on samples only.", "S", status="open", evidence=[ev("exact", "none", covers="20 slices")])
    graph = load(root)
    assert f"- S [{s}]: open (exact, on part)" in facts.render(graph, facts.select(graph), index=True)
    buf = io.StringIO()
    out = root / "index.md"
    assert facts.main(["--root", str(root), "render", "--index", "--out", str(out)], out=buf) == 0
    assert "--index" in out.read_text().split("\n")[0]


def test_render_says_when_all_hypotheses_are_proved(repo):
    root, g, ids = repo
    write_fact(g, "W on t = 0 implies D.", "Theorem D", kind="implication", group="Theorem C", status="proved",
               assumes=[E(ids["A"])], evidence=[ev("proved", "ACCEPTED", "ref3.md#L2")])
    graph = load(root)
    text = facts.render(graph, facts.select(graph))
    assert "Every hypothesis is proved: needs no further finite input." in text


def test_render_out_writes_a_generated_snapshot(repo, tmp_path):
    root, _, _ = repo
    out = tmp_path / "snapshot.md"
    assert facts.main(["--root", str(root), "render", "--open", "--out", str(out)], out=io.StringIO()) == 0
    first = out.read_text().split("\n")[0]
    assert first.startswith("Generated; do not edit.") and "--open" in first


def test_unreadable_file_is_never_skipped_silently(repo, tmp_path):
    root, g, _ = repo
    (g / "0badf00d.md").write_text("+++\nid = \n+++\n")
    assert "cannot parse" in messages(root)
    buf = io.StringIO()
    assert facts.main(["--root", str(root), "render"], out=buf) == 1
    assert buf.getvalue().startswith("WARNING: 1 files of the graph could not be read")
    out = tmp_path / "snap.md"
    buf = io.StringIO()
    assert facts.main(["--root", str(root), "render", "--out", str(out)], out=buf) == 1
    assert not out.exists() and "not written" in buf.getvalue()


def test_show_and_search(repo):
    root, _, ids = repo
    buf = io.StringIO()
    assert facts.main(["--root", str(root), "show", ids["A"][:5]], out=buf) == 0
    text = buf.getvalue()
    assert "Used by (evidence): W on u = 1" in text and "Referenced in: Q1. W over Q" in text
    assert "Files: `data.txt` (row 3)" in text
    graph = load(root)
    assert [f.id for f in facts.search(graph, ["engine"])][0] == ids["T"]
    assert {f.id for f in facts.search(graph, ["plane", "u = 1"])} == {ids["B"]}
    assert facts.search(graph, ["nothing-like-this"]) == []
    assert facts.main(["--root", str(root), "show", "W"], out=io.StringIO()) == 0
    assert facts.main(["--root", str(root), "show", "engine"], out=io.StringIO()) == 0
    buf = io.StringIO()
    assert facts.main(["--root", str(root), "show", "W on"], out=buf) == 2 and "W on t = 0" in buf.getvalue()
    assert facts.main(["--root", str(root), "show", "zzzz"], out=io.StringIO()) == 2
    buf = io.StringIO()
    assert facts.main(["--root", str(root), "search", "plane"], out=buf) == 0
    assert ids["B"] in buf.getvalue() and "1 facts" in buf.getvalue()


def test_wrong_types_are_reported_not_fatal(repo):
    root, g, _ = repo
    (g / "0badf00d.md").write_text('+++\nid = "0badf00d"\ntitle = 5\nstatement = ["x"]\nkind = "tool"\n'
                                   'group = "Tools"\ntags = "tool"\nstatus = "open"\nupdated = "2026-11-20 by t"\n'
                                   '[[evidence]]\nlevel = 3\ngrade = "none"\nverdict = "v"\ndepends_on = "x"\n+++\n')
    (g / "notoml.md").write_text("no front matter\n")
    msg = messages(root)
    assert "field 'title' has the wrong type" in msg and "field 'tags' has the wrong type" in msg
    assert "cannot parse" in msg
    graph = load(root)
    facts.render(graph, facts.select(graph))


def test_knowledge_files_point_to_facts(repo):
    root, _, ids = repo
    notes = root / "knowledge" / "notes.md"
    notes.write_text(f"See [[{ids['A']}|W on t = 0]]; write facts as [[id|title]].\n", encoding="utf-8")
    assert errors_free(root)
    notes.write_text(f"See [[{ids['A']}|W on t = 1]] and [[deadbeef|Nothing]].\n", encoding="utf-8")
    msg = messages(root)
    assert f"must read [[{ids['A']}|W on t = 0]]" in msg and "unknown fact [[deadbeef]]" in msg


def test_the_real_graph_passes_check():
    root = Path(__file__).resolve().parent.parent
    if not (root / "knowledge" / "graph").is_dir():
        pytest.skip("no knowledge/graph in this checkout")
    graph = facts.Graph(root, root / "knowledge" / "graph")
    assert [p for p in facts.check(graph) if p[0] == "ERROR"] == []
