"""Tests of qslib.stacks: the parser on a synthetic chapter (statements without proofs, slogans, names, items,
equations, verbatim and comments, LaTeX numbering), the tag map and the index cache on a synthetic mirror (counts,
staleness, a missing mirror), tokens and stemming, find_tags and scan_tags (citations across line breaks, before the
word, chains), `check` on the synthetic mirror (counts, --all, exit status); on the real mirror (skipped without it):
every tag against tags/tags and against a grep of its \\label in the source, known tags, searches with known answers,
the command line (the wrapped citation of M109's REVIEW)."""
import json
import random
import re
from pathlib import Path

import pytest

from qslib import stacks as S

CHAPTER = r"""\input{preamble}
\begin{document}
\title{Toy Algebra}
\maketitle
\phantomsection
\label{section-phantom}

\section{Valuation rings}
\label{section-valuation-rings}

\noindent
Some introduction about valuation rings.
% \begin{lemma} commented out: not a lemma
\begin{verbatim}
\begin{lemma}
\label{lemma-in-verbatim}
not a lemma either
\end{lemma}
\end{verbatim}

\begin{definition}
\label{definition-valuation-ring}
A {\it valuation ring} is a local domain maximal for domination.
\end{definition}

\begin{lemma}[Toy domination lemma]
\label{lemma-dominate}
\begin{slogan}
Local rings are dominated by valuation rings.
\end{slogan}
\begin{reference}
\cite[Theorem 1]{Toy}
\end{reference}
Let $K$ be a field. Let $A \subset K$ be a local subring.
\begin{enumerate}
\item
\label{item-exists}
There exists a valuation ring dominating $A$.
\item It has fraction field $K$, see Lemma \ref{lemma-other}.
\end{enumerate}
\begin{equation}
\label{equation-inside}
x = y
\end{equation}
\end{lemma}

\begin{proof}
By Zorn's lemma. Consider
\begin{equation}
\label{equation-in-proof}
a = b
\end{equation}
which is 50\% of the proof.
\end{proof}

\subsection{A subsection}
\label{subsection-sub}

\begin{remark}
\label{remark-untagged}
A remark without a tag.
\end{remark}

\section{Flatness}
\label{section-flat}

\begin{theorem}
\label{theorem-flat}
Flat and finitely presented implies open.
\end{theorem}

\begin{lemma}
\label{lemma-other}
Another statement about flatness of modules.
\end{lemma}

\end{document}
"""


def test_parser_synthetic():
    ents = S.parse_chapter(CHAPTER, "toy", 7)
    by = {e["label"]: e for e in ents if e["label"]}
    assert ents[0]["kind"] == "chapter" and ents[0]["name"] == "Toy Algebra" and ents[0]["label"] == "toy-section-phantom"
    assert "toy-lemma-in-verbatim" not in by
    assert sum(e["kind"] == "lemma" for e in ents) == 2          # the verbatim and the comment are not lemmas
    lem = by["toy-lemma-dominate"]
    assert lem["kind"] == "lemma" and lem["name"] == "Toy domination lemma"
    assert lem["section"] == "Valuation rings"
    assert lem["line"] == CHAPTER.split("\n").index(r"\begin{lemma}[Toy domination lemma]") + 1
    assert "Let $K$ be a field." in lem["statement"] and "dominating $A$" in lem["statement"]
    assert "Zorn" not in lem["statement"]                       # the proof is not part of the statement
    assert "\\label" not in lem["statement"] and "slogan" not in lem["statement"]
    assert lem["slogan"] == "Local rings are dominated by valuation rings."
    assert lem["reference"] == r"\cite[Theorem 1]{Toy}"
    # numbering: theorem kinds and \subsection share one counter per section; equations within it
    assert by["toy-section-valuation-rings"]["number"] == "7.1"
    assert by["toy-definition-valuation-ring"]["number"] == "7.1.1"
    assert lem["number"] == "7.1.2"
    assert by["toy-equation-inside"]["number"] == "7.1.2.1" and by["toy-equation-inside"]["parent"] == lem["label"]
    assert by["toy-equation-in-proof"]["number"] == "7.1.2.2"
    assert by["toy-equation-in-proof"]["parent"] == lem["label"]   # inside the proof of the lemma
    assert by["toy-subsection-sub"]["number"] == "7.1.3"
    assert by["toy-remark-untagged"]["number"] == "7.1.4"
    assert by["toy-theorem-flat"]["number"] == "7.2.1" and by["toy-theorem-flat"]["section"] == "Flatness"
    item = by["toy-item-exists"]
    assert item["kind"] == "item" and item["parent"] == lem["label"]
    assert "There exists a valuation ring dominating $A$." in item["statement"]
    assert "fraction field" not in item["statement"]
    assert "Some introduction" in by["toy-section-valuation-rings"]["statement"]


def test_tokens_and_stem():
    t = S.tokens(r"Let $\mathfrak p \subset R$ be a prime. Then $\Spec(R)$ is \'etale, see Lemma \ref{lemma-foo}.")
    assert "spec" in t and "subset" in t and S.stem("prime") in t and "etal" in t and "see" not in t
    assert "foo" not in t and "mathfrak" not in t and "let" not in t
    assert S.stem("valuations") == S.stem("valuation")
    assert S.stem("dominating") == S.stem("dominate") == S.stem("dominates") == S.stem("dominated")
    assert S.stem("specializations") == S.stem("specialization") == S.stem("specializes")
    assert S.stem("flatness") == S.stem("flat")
    assert S.stem("rings") == "ring" and S.stem("ring") == "ring"
    assert S.tokens(r"\xymatrix{A \ar[r]^f & B}") == []


def test_readable():
    r = S.readable(r"Let $R$ be a ring. \begin{enumerate} \item $A$ \item $B$ \begin{enumerate} \item c "
                   r"\end{enumerate} \end{enumerate}")
    assert r == "Let $R$ be a ring. (1) $A$ (2) $B$ (a) c"


def test_find_tags():
    text = ("see [Stacks, Tag 00IA] and Stacks 01KE, written in 2026 by 0ABC\n"
            "https://stacks.math.columbia.edu/tag/00I8 (Stacks 00I8)\n"
            + "filler words. " * 20 + "\n"
            "the year 0123 without context; 0.0123, 0123.5 and x0123 are no tokens\n")
    assert S.find_tags(text) == [(1, "00IA"), (1, "01KE"), (1, "0ABC"), (2, "00I8")]
    assert S.scan_tags(text) == [(1, "00IA", True), (1, "01KE", True), (1, "0ABC", True), (2, "00I8", True),
                                 (4, "0123", False)]


@pytest.mark.parametrize("text, cited", [
    ("(Stacks\n01KE)", [(2, "01KE")]),                                   # the fault case of M109's REVIEW
    ("valuative criterion (Stacks,\n      Tag 01KE).", [(2, "01KE")]),
    ("dominating valuation rings [Tag\n> 00IA]", [(2, "00IA")]),
    ("Stacks Project: " + "closures of generic fibres " * 4 + "00IA", [(1, "00IA")]),   # 108 characters after
    ("00IA (Stacks) and 01KE of the Stacks\nProject", [(1, "00IA"), (1, "01KE")]),        # before the word
    ("see 02GU and 03QG in a file. [Tag 04GK](https://stacks.math.columbia.edu/tag/04GK)",
     [(1, "02GU"), (1, "03QG"), (1, "04GK")]),                            # one entry per tag and line
    ("Stacks tags, one by one:\n" + "".join("- %s (%s)\n" % (t, "words " * 25) for t in ("00FV", "00T6", "00T7")),
     [(2, "00FV"), (3, "00T6"), (4, "00T7")]),                            # a list longer than the gap: a chain
    ("Stacks" + " " * 500 + "\n" * 50 + "00IA", [(51, "00IA")]),          # a whitespace run counts as one character
    ("Stacks " + "y" * 198 + " 00IA", [(1, "00IA")]),                     # 200 characters between: cited
    ("Stacks " + "y" * 199 + " 00IA", []),                                # 201: not cited
    ("00IA " + "y" * 199 + " tag", []),
    ("the height theorem (0BBZ; S is noetherian)", []),                   # no cue word: scan_tags only
])
def test_find_tags_across_lines(text, cited):
    assert S.find_tags(text) == cited
    toks = S.scan_tags(text)
    assert [(no, t) for no, t, c in toks if c] == cited and len(toks) >= len(cited)


def test_check_command_line_mini_mirror(tmp_path, monkeypatch, capsys):
    """check on the synthetic mirror (tags 0001-000D; 000E is retired): counts, --all, exit status."""
    m = _mini_mirror(tmp_path)
    monkeypatch.setenv("STACKS_MIRROR", str(m))
    monkeypatch.setenv("STACKS_INDEX", str(tmp_path / "index.json"))
    S.load.cache_clear()
    good, bad, none, far = (tmp_path / n for n in ("good.md", "bad.md", "none.md", "far.md"))
    good.write_text("valuation rings dominate (Stacks\n0006), and the flat theorem 000C\n")
    bad.write_text("a retired tag (Stacks\n000E)\n")
    none.write_text("no citation here\n")
    far.write_text("Stacks 0006\n" + "filler words. " * 20 + "\nthe theorem (000C) and a placeholder 0ZZZ\n")
    assert S.main(["check", str(good)]) == 0
    out = capsys.readouterr().out
    assert "good.md:2  0006  Lemma 2.1.2" in out and "good.md:2  000C  Theorem" in out
    assert "good.md: 2 citations found (2 distinct tags): 2 resolved, 0 not a tag of the mirror\n" in out
    assert S.main(["check", str(bad)]) == 1
    out = capsys.readouterr().out
    assert "bad.md:2  000E  NOT A STACKS TAG" in out and "1 citation found (1 distinct tag): 0 resolved, 1 not" in out
    assert S.main(["check", str(none)]) == 0
    assert capsys.readouterr().out == "%s: 0 citations found (0 distinct tags): 0 resolved, 0 not a tag of the " \
                                      "mirror\n" % none
    assert S.main(["check", str(far)]) == 0                       # 000C and 0ZZZ are not citations here
    out = capsys.readouterr().out
    assert "far.md:1  0006  Lemma" in out and "000C  Theorem" not in out and "0ZZZ" not in out
    assert "2 tag-like tokens not near Stacks/Tag (line 3; --all resolves every token)" in out
    assert S.main(["check", "--all", str(far)]) == 1              # --all: every token; 0ZZZ is no tag
    out = capsys.readouterr().out
    assert "far.md:3  (not near Stacks/Tag) 000C  Theorem" in out
    assert "far.md:3  (not near Stacks/Tag) 0ZZZ  NOT A STACKS TAG" in out
    assert "far.md: 3 tag-like tokens found (3 distinct tags): 2 resolved, 1 not a tag of the mirror; 2 of them" in out
    assert S.main(["check", str(good), str(none), str(tmp_path / "absent.md")]) == 1
    assert "total: 2 citations found in 3 files: 2 resolved, 0 not a tag of the mirror" in capsys.readouterr().out
    S.load.cache_clear()


def _mini_mirror(tmp_path, commit="a" * 40):
    m = tmp_path / "mirror"
    (m / "tags").mkdir(parents=True)
    (m / ".git").mkdir()
    (m / ".git" / "HEAD").write_text(commit + "\n")
    (m / "Makefile").write_text("LIJST = intro \\\n\ttoy\n\nOTHER = x\n")
    (m / "intro.tex").write_text("\\title{Intro}\n\\phantomsection\n\\label{section-phantom}\n"
                                 "\\section{Overview}\n\\label{section-overview}\nNothing.\n")
    (m / "toy.tex").write_text(CHAPTER)
    (m / "tags" / "tags").write_text(
        "# comment line, with a comma\n"
        "0001,intro-section-phantom\n0002,intro-section-overview\n0003,toy-section-phantom\n"
        "0004,toy-section-valuation-rings\n0005,toy-definition-valuation-ring\n0006,toy-lemma-dominate\n"
        "0007,toy-item-exists\n0008,toy-equation-inside\n0009,toy-equation-in-proof\n000A,toy-subsection-sub\n"
        "000B,toy-section-flat\n000C,toy-theorem-flat\n000D,toy-lemma-other\n000E,toy-lemma-removed-long-ago\n")
    return m


def test_mini_mirror_build_and_cache(tmp_path):
    m = _mini_mirror(tmp_path)
    idx_path = tmp_path / "index.json"
    idx = S.build(m, idx_path)
    c = idx.data["counts"]
    assert c["tags"] == 14 and c["tagged"] == 13
    assert c["labels_without_tag"] == 1 and c["labels_without_tag_list"] == ["toy-remark-untagged"]
    assert c["tags_without_label"] == 1 and c["tags_without_label_list"] == ["000E,toy-lemma-removed-long-ago"]
    e = idx.tag("tag 0006")
    assert e.label == "toy-lemma-dominate" and e.kind == "lemma" and e.number == "2.1.2" and e.chapter == "toy"
    assert e.chapter_title == "Toy Algebra" and e.title == "Lemma 2.1.2" and e.url == S.URL + "0006"
    assert e.refs == ("000D toy-lemma-other",) and idx.tag("0001").kind == "chapter"
    assert idx.tag("000E") is None and idx.tag("ZZZZ") is None
    assert idx.label("toy-theorem-flat").tag == "000C"
    assert idx.label("theorem-flat", chapter="toy").tag == "000C" and idx.label("theorem-flat") is None
    assert idx.label("toy-remark-untagged").tag is None
    assert idx.labels_ending("lemma-other") == ["toy-lemma-other"]
    assert idx.tag("000D").refs == () and e.text().splitlines()[-1] == S.URL + "0006"
    # search, filters
    assert idx.search("valuation ring dominating local subring")[0].entry.tag == "0006"
    assert idx.search("flat open")[0].entry.tag == "000C"
    assert [h.entry.kind for h in idx.search("flat", kinds="theorem")] == ["theorem"]
    assert all(h.entry.chapter == "toy" for h in idx.search("valuation", chapter="Toy Algebra"))
    assert any(h.entry.kind == "section" for h in idx.search("valuation rings introduction", kinds="all"))
    assert idx.search("zzzz qqqq") == [] and idx.unknown_words("zzzz flat") == ["zzzz"]
    with pytest.raises(ValueError):
        idx.search("flat", kinds="lemmas")
    with pytest.raises(ValueError):
        idx.search("flat", chapter="nonexistent")
    # the cache: fresh for the same commit, rebuilt for another, kept without a mirror
    data = json.loads(idx_path.read_text())
    assert data["mirror_commit"] == "a" * 40
    S.load.cache_clear()
    assert S.load(m, idx_path).data["built"] == data["built"]
    data["entries"][0]["kind"] = "planted"            # a planted change survives only while the index is fresh
    idx_path.write_text(json.dumps(data))
    S.load.cache_clear()
    assert S.load(m, idx_path)._entries[0]["kind"] == "planted"
    (m / ".git" / "HEAD").write_text("b" * 40 + "\n")
    S.load.cache_clear()
    fresh = S.load(m, idx_path)
    assert fresh.data["mirror_commit"] == "b" * 40 and fresh._entries[0]["kind"] == "chapter"
    S.load.cache_clear()
    assert S.load(tmp_path / "absent", idx_path).tag("0006").label == "toy-lemma-dominate"
    S.load.cache_clear()
    with pytest.raises(S.MirrorMissing):
        S.load(tmp_path / "absent", tmp_path / "absent.json")
    S.load.cache_clear()


# ---------------------------------------------------------------------------------------------------------------------
# the real mirror
# ---------------------------------------------------------------------------------------------------------------------

needs_mirror = pytest.mark.skipif(not (S.default_mirror() / "tags" / "tags").exists(),
                                  reason="no Stacks mirror (qslib/README.md, 'Stacks Project (offline)')")


@pytest.fixture(scope="module")
def real():
    return S.load()


@needs_mirror
def test_real_tags_match_tags_file_and_source(real):
    mirror = S.default_mirror()
    tags = {}
    for ln in (mirror / "tags" / "tags").read_text().splitlines():
        if ln and not ln.startswith("#"):
            t, lab = ln.split(",", 1)
            tags[t] = lab
    c = real.data["counts"]
    assert c["tags"] == len(tags) > 20000
    # every tagged entry carries the tag of its label, and every tag of the file resolves except book parts and
    # the license (labels outside the chapters)
    for e in real._entries:
        if e.get("tag"):
            assert tags[e["tag"]] == e["label"]
    missing = [t for t in tags if real.tag(t) is None]
    assert all(re.match(r"(book-part-|fdl-)", tags[t]) for t in missing), [tags[t] for t in missing][:10]
    assert c["tags_without_label"] == len(missing) < 40
    assert c["labels_without_tag"] < 100 and c["duplicate_labels"] == 0
    # independent of the parser: grep the \label in the chapter file; the entry's line is at most 3 lines above it
    rnd = random.Random(109)
    sample = rnd.sample(sorted(t for t in tags if t not in missing), 300) + ["00IA", "00DV", "001P", "00FV"]
    files = {}
    for t in sample:
        e = real.tag(t)
        lines = files.setdefault(e.chapter, (mirror / (e.chapter + ".tex")).read_text().split("\n"))
        local = e.label[len(e.chapter) + 1:]
        hits = [i + 1 for i, ln in enumerate(lines) if ("\\label{%s}" % local) in ln]
        assert len(hits) == 1, (t, e.label)
        assert 0 <= hits[0] - e.line <= 3, (t, e.label, e.line, hits[0])
        if e.kind in S.STATEMENT_KINDS:
            assert lines[e.line - 1].lstrip().startswith("\\begin{%s}" % e.kind), (t, lines[e.line - 1])


def _same_commit(real):
    rec = (Path(S.__file__).parent / "stacks_version.txt").read_text()
    m = re.search(r"^commit\s+([0-9a-f]{40})", rec, re.M)
    return m is not None and m.group(1) == real.data.get("mirror_commit")


@needs_mirror
def test_real_known_tags(real):
    e = real.tag("00IA")      # cited by a referee on 27 Nov (X50): a valuation ring dominating a local subring
    assert e.kind == "lemma" and e.chapter == "algebra" and e.label == "algebra-lemma-dominate"
    assert "valuation ring" in e.statement and "dominating" in e.statement and "local subring" in e.statement
    assert "Zorn" not in e.statement and e.section == "Valuation rings"
    e = real.tag("00DV")
    assert e.kind == "lemma" and e.name == "Nakayama's lemma" and "Jacobson radical" in e.statement
    assert real.tag("00DW").kind == "item" and real.tag("00DW").parent == "algebra-lemma-NAK"
    e = real.tag("001P")
    assert e.kind == "lemma" and e.chapter == "categories" and "Yoneda" in e.name and "fully faithful" in e.statement
    e = real.tag("00FV")
    assert e.kind == "theorem" and e.name == "Hilbert Nullstellensatz" and "maximal ideal" in e.statement
    e = real.tag("01KE")
    assert e.chapter == "schemes" and "Specializations lift" in e.statement and "valuative" in e.statement
    assert real.tag("00I8").kind == "section" and real.tag("00I8").name == "Valuation rings"
    assert real.tag("0063").label in real.tag("01KC").refs[0]
    if _same_commit(real):    # numbers move when the Stacks Project inserts material; tags do not
        assert [real.tag(t).title for t in ("00IA", "00DV", "001P", "00FV", "00I8")] == [
            "Lemma 10.50.2", "Lemma 10.20.1", "Lemma 4.3.5", "Theorem 10.34.1", "Section 10.50"]


@needs_mirror
@pytest.mark.parametrize("query, tag_", [
    ("valuation ring dominating local ring", "00IA"),
    ("Nakayama", "00DV"),
    ("Yoneda lemma", "001P"),
    ("Hilbert Nullstellensatz", "00FV"),
    ("flat finite presentation Spec open", "00I1"),
    ("valuative criterion specializations lift", "01KE"),
])
def test_real_search_known_answers(real, query, tag_):
    hits = real.search(query, k=5)
    assert tag_ in [h.entry.tag for h in hits], [h.entry.tag for h in hits]


@needs_mirror
def test_real_filters(real):
    hits = real.search("Noetherian ring dimension", k=20, kinds=["theorem", "proposition"], chapter="algebra")
    assert hits and all(h.entry.kind in ("theorem", "proposition") and h.entry.chapter == "algebra" for h in hits)


@needs_mirror
def test_real_command_line(real, capsys, tmp_path):
    assert S.main(["tag", "00IA", "--short"]) == 0
    out = capsys.readouterr().out
    assert out.startswith("00IA  Lemma") and "valuation ring" in out
    assert S.main(["tag", "00IA"]) == 0 and S.URL + "00IA" in capsys.readouterr().out
    assert S.main(["tag", "0ZZZ"]) == 1
    capsys.readouterr()
    assert S.main(["label", "algebra-lemma-dominate"]) == 0 and "00IA" in capsys.readouterr().out
    assert S.main(["label", "lemma-dominate"]) == 1 and "algebra-lemma-dominate" in capsys.readouterr().out
    assert S.main(["search", "valuation", "ring", "dominating", "-k", "3"]) == 0
    assert "00IA" in capsys.readouterr().out
    f = tmp_path / "cites.md"
    f.write_text("[Stacks, Tag 00IA] and Stacks 0ZZZ\n")
    assert S.main(["check", str(f)]) == 1
    out = capsys.readouterr().out
    assert "00IA  Lemma" in out and "0ZZZ  NOT A STACKS TAG" in out
    f.write_text("by the valuative criterion (Stacks\n01KE)\n")       # M109's REVIEW: was missed with exit 0
    assert S.main(["check", str(f)]) == 0
    out = capsys.readouterr().out
    assert "cites.md:2  01KE  Lemma" in out and "1 citation found (1 distinct tag): 1 resolved, 0 not" in out
    f.write_text("a tag from memory (Stacks\n0ZZZ)\n")
    assert S.main(["check", str(f)]) == 1 and "cites.md:2  0ZZZ  NOT A STACKS TAG" in capsys.readouterr().out
