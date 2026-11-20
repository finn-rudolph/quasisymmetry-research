"""Tests of swarm/ORCH/cluster_out.py offline (run: .venv/bin/python -m pytest -q swarm/ORCH/test_cluster_out.py).

Fixtures in swarm/ORCH/test_data/cluster_out/<case>/ (whoami.txt, sacct.txt, fs/ = the cluster's files at their
absolute paths; *.out and *.log stored as *.out.txt, *.log.txt because git ignores *.out and *.log):
  m52_unit     job 29682733 (M52/IIA10, 65519, chart B): two UNIT targets; logs = rounds/R8/cluster_out/M52_IIA10/
               IIA10_65519_B.txt with the stripped paths re-inserted under a FAKE user jdoe7 (/home/jdoe7/...); the
               sacct text is synthetic (times consistent with the log); a decoy input .ms that must not be copied.
  x37_timeout  job 29607521 (X37/AX11R): NO ANSWER at the msolve timeout, Restarts=2 (preempted twice), FAILED; real
               log and F4 tail from rounds/R8/cluster_out/X37_AX11R/; relative target path (resolved against WorkDir
               /orcd/scratch/orcd/005/jdoe7/...); sacct without the StdOut field, so -o is needed; a decoy older log.
  m47_g4       jobs 29639442, 29639453 (M47/G4, two primes): UNIT and NO ANSWER (timeout) targets, F4 tails cut
               mid-line; real logs from rounds/R8/cluster_out/M47_G4/, paths re-inserted; synthetic sacct.
  basis        synthetic job 29700001: two BASIS answers (blocks from swarm/M52/runs/lBr9_g6.txt and
               ctrlBr9_g6_p101_g2.txt, one with probabilistic linear algebra), the user name in a generator option,
               scratch-style paths /orcd/scratch/orcd/005/jdoe7/..., StdOut pattern %x.
"""
import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("cluster_out", HERE / "cluster_out.py")
co = importlib.util.module_from_spec(_spec)
sys.modules["cluster_out"] = co                    # dataclasses look the module up while the class is built
_spec.loader.exec_module(co)

DATA = HERE / "test_data" / "cluster_out"
REPO = HERE.parents[1]
ROW = re.compile(r"^\| \d\d-\d\d \d\d:\d\d \| [A-Z][A-Z0-9]*/[A-Za-z0-9_.-]+ \| OUT \| [0-9, ]+ \| .+ \|$")
M52_FS = "fs/home/jdoe7/orcd/scratch/orch/out/M52/IIA10_65519_B"


def run(capsys, *argv):
    rc = co.main([str(a) for a in argv])
    out, err = capsys.readouterr()
    return rc, out.strip(), err


def fixture_copy(tmp_path, name):
    d = tmp_path / name
    shutil.copytree(DATA / name, d)
    return d


# ---------------------------------------------------------------------------------------------------------------------
# whole runs on the fixtures
# ---------------------------------------------------------------------------------------------------------------------

def test_unit_case_row_and_copy(tmp_path, capsys):
    rc, row, err = run(capsys, "M52/IIA10", "29682733", "--from-dir", DATA / "m52_unit", "--dest", tmp_path / "d",
                       "--now", "11-20 08:27")
    assert rc == 0, err
    assert ROW.match(row) and row.count("\n") == 0
    assert row.startswith("| 11-20 08:27 | M52/IIA10 | OUT | 29682733 | COMPLETED (exit 0:0) on mit_preemptable, "
                          "node5900-c1, 32 cores, 380G; start 11-19 16:26, end 11-20 00:45, elapsed 8 h 18")
    assert "no restart; batch step peak 84.4 GB" in row
    assert "iia_65519_AN_h1.ms UNIT (796 s, 8.6 GB); iia_65519_B.ms UNIT (8 h 04, 84.2 GB); 0 of 2 without answer" in row
    assert "linalg 44; generator 15 s" in row
    assert row.endswith("IIA10_65519_B_29682733.txt`. MEANING: <orchestrator> |")
    copy = (tmp_path / "d" / "IIA10_65519_B_29682733.txt").read_text()
    assert "jdoe7" not in copy and "/home/" not in copy and "jdoe7" not in row
    assert "INPUT-MUST-NOT-BE-COPIED" not in copy                       # the input .ms is never read
    assert "== answer head (first 1200 bytes) of iia_65519_B.ms.answer (214 bytes)" in copy
    assert "[1]:" in copy and "max. matrix data            1673101 x 1677830" in copy
    assert "msolve overall time         795.94 sec" in copy
    assert co.find_leaks(copy, "jdoe7") == []
    assert sorted(p.name for p in (tmp_path / "d").iterdir()) == ["IIA10_65519_B_29682733.txt"]


def test_stripped_log_equals_the_r8_copy(tmp_path, capsys):
    """The fixture is the R8 copy with the paths put back; stripping it again must give the R8 copy (the orchestrator
    made that copy with the sed of rules/CLUSTER.md)."""
    r8 = REPO / "rounds/R8/cluster_out/M52_IIA10/IIA10_65519_B.txt"
    if not r8.exists():
        pytest.skip("round 8 copy not present")
    rc, row, err = run(capsys, "M52/IIA10", "29682733", "--from-dir", DATA / "m52_unit", "--dest", tmp_path)
    assert rc == 0, err
    copy = (tmp_path / "IIA10_65519_B_29682733.txt").read_text()
    section = copy.split("\n== Slurm log ", 1)[1].split("\n", 1)[1].split("\n\n== ", 1)[0]
    expected = r8.read_text().split("\nrc=0 end 2026-11-20T00:45:02-05:00\n")[0] + "\nrc=0 end 2026-11-20T00:45:02-05:00"
    assert section == expected


def test_timeout_no_answer_preempted(tmp_path, capsys):
    rc, row, err = run(capsys, "X37/AX11R", "29607521", "-o", "X37/AX11R_p65521", "--from-dir", DATA / "x37_timeout",
                       "--dest", tmp_path, "--now", "11-20 08:27")
    assert rc == 0, err
    assert ROW.match(row)
    assert "FAILED (exit 1:0)" in row and "last start 11-19 05:39" in row
    assert "Restarts=2 (preempted or requeued; each restart from scratch)" in row
    assert "batch step peak 130 GB" in row
    assert ("L11_nr2.ms NO ANSWER (timeout after 82800 s (killed); 23 h 00, 130 GB; F4: last complete round degree 13, "
            "2000 pairs selected, 56328 in the list, matrix 41228 x 138864; highest degree 18, largest matrix "
            "1183724 x 1437668") in row
    assert "1 of 1 without answer" in row
    copy = (tmp_path / "AX11R_p65521_29607521.txt").read_text()
    assert "== Slurm log AX11R.slurm.out" in copy                         # chosen by the job ID, not the decoy
    assert "job 29500001" not in copy
    # the relative target path was resolved against the job's WorkDir (a scratch path: second substitution)
    assert "path ~/orcd/scratch/orch/mhd/swarm/X37/runs/AX11R_p65521/L11_nr2.ms.log" in copy
    assert "L11_nr2.ms.answer: missing" in copy
    assert " 18    1436    7756 1183724 x 1437668" in copy
    assert "jdoe7" not in copy and "/orcd/scratch/orcd/" not in copy


def test_outdir_required_without_stdout_field(tmp_path, capsys):
    rc, row, err = run(capsys, "X37/AX11R", "29607521", "--from-dir", DATA / "x37_timeout", "--dest", tmp_path / "d")
    assert rc == 1 and row == ""
    assert "-o" in err and not (tmp_path / "d").exists()


def test_two_jobs_mixed_answers(tmp_path, capsys):
    rc, row, err = run(capsys, "M47/G4", "29639442", "29639453", "--from-dir", DATA / "m47_g4", "--dest", tmp_path,
                       "--now", "11-19 13:17")
    assert rc == 0, err
    assert ROW.match(row) and "| OUT | 29639442, 29639453 |" in row
    assert "Job 29639442 (G4_65521): FAILED (exit 1:0) on mit_normal" in row
    assert "Job 29639453 (G4_32009): FAILED" in row
    assert "G4_32009_b_s1.ms UNIT (1 s, 0.06 GB)" in row
    assert ("G4_32009_br_chart.ms NO ANSWER (timeout after 7200 s (killed); 2 h 00, 38.0 GB; F4: last complete round "
            "degree 15, 7 pairs selected, 897 in the list, matrix 6831649 x 7676617; cut line: degree 16 started; "
            "highest degree 16, largest matrix 7843641 x 8712745") in row
    assert ("G4_65521_B_chart.ms NO ANSWER (timeout after 7200 s (killed); 2 h 00, 57.2 GB; F4: last complete round "
            "degree 19, 40 pairs selected, 3996 in the list, matrix 159526 x 3131027; cut round degree 20, 2000 pairs "
            "selected, 4054 in the list, matrix 343721 x 5557462") in row
    assert row.count("2 of 4 without answer") == 2
    assert "(G4_65521_29639442.txt, G4_32009_29639453.txt). MEANING: <orchestrator> |" in row
    for name in ("G4_65521_29639442.txt", "G4_32009_29639453.txt"):
        copy = (tmp_path / name).read_text()
        assert co.find_leaks(copy, "jdoe7") == []
        assert "~/orcd/scratch/orch/mhd/swarm/M47/work/" in copy           # /orcd/scratch/orcd/005/jdoe7 -> ~/orcd/scratch


def test_basis_case_and_user_name(tmp_path, capsys):
    rc, row, err = run(capsys, "M52/CTRL", "29700001", "--from-dir", DATA / "basis", "--dest", tmp_path)
    assert rc == 0, err
    assert ("lBr9_g6.ms BASIS (737 elements, mode g2; probabilistic linear algebra: NOT sound; 60 s, 0.55 GB); "
            "ctrlBr9_g6_p101.ms BASIS (732 elements, mode g2; 80 s, 0.61 GB); 0 of 2 without answer") in row
    copy = (tmp_path / "CTRL_29700001.txt").read_text()                 # found via StdOut %x.slurm.out, %x = CTRL
    assert "found via sacct StdOut" in copy
    assert "--tag <user>-ctrl" in copy and "jdoe7" not in copy.lower()
    assert "-o ~/orcd/scratch/orch/out/M52/CTRL/lBr9_g6.ms.answer" in copy


def test_leak_is_refused_and_files_deleted(tmp_path, capsys):
    d = fixture_copy(tmp_path, "basis")
    log = d / "fs/orcd/scratch/orcd/005/jdoe7/orch/out/M52/CTRL/CTRL.slurm.out.txt"
    log.write_text(log.read_text().replace("gen_solve: generator rc=0",
                                           "mail sent to someone.else@example.org\ngen_solve: generator rc=0"))
    dest = tmp_path / "dest"
    rc, row, err = run(capsys, "M52/CTRL", "29700001", "--from-dir", d, "--dest", dest)
    assert rc == 3 and row == ""
    assert "REFUSED" in err and "e-mail" in err and "someone" not in err
    assert not dest.exists()                                            # created by the run, removed again
    dest.mkdir()
    (dest / "keep.txt").write_text("earlier copy\n")
    rc, row, err = run(capsys, "M52/CTRL", "29700001", "--from-dir", d, "--dest", dest)
    assert rc == 3 and sorted(p.name for p in dest.iterdir()) == ["keep.txt"]


def test_requeued_log_with_two_starts(tmp_path, capsys):
    d = fixture_copy(tmp_path, "m52_unit")
    log = d / M52_FS / "IIA10_65519_B.slurm.out.txt"
    first = ("host node1620 job 29682733 start 2026-11-19T10:00:00-05:00: bash qslib/cluster/gen_solve.sh -o x -- y\n"
             "gen_solve: host node1620 job 29682733 start 2026-11-19T10:00:00-05:00 msolve 0.11.0\n"
             "gen_solve: 2 target(s), timeout 40000s each, threads 32, mode g2, pairs 300, elim 0, linalg 44\n")
    log.write_text(first + log.read_text())
    sacct = d / "sacct.txt"
    sacct.write_text(sacct.read_text().replace("|0|node5900-c1", "|1|node5900-c1"))
    rc, row, err = run(capsys, "M52/IIA10", "29682733", "--from-dir", d, "--dest", tmp_path / "o")
    assert rc == 0, err
    assert "Restarts=1" in row and "last start 11-19 16:26" in row
    assert "The log holds 2 starts; the last one is read." in row
    assert "iia_65519_B.ms UNIT (8 h 04, 84.2 GB)" in row


def test_slurm_timeout_while_a_target_runs(tmp_path, capsys):
    d = fixture_copy(tmp_path, "m52_unit")
    log = d / M52_FS / "IIA10_65519_B.slurm.out.txt"
    text = log.read_text()
    log.write_text(text[:text.index("== target /home/jdoe7/orcd/scratch/orch/out/M52/IIA10_65519_B/iia_65519_B.ms")])
    f4 = (DATA / "x37_timeout/fs/orcd/scratch/orcd/005/jdoe7/orch/mhd/swarm/X37/runs/AX11R_p65521/"
          "L11_nr2.ms.log.txt").read_text()
    (d / M52_FS / "iia_65519_B.ms.log.txt").write_text(f4)
    sacct = d / "sacct.txt"
    sacct.write_text(sacct.read_text().replace("COMPLETED|0:0", "TIMEOUT|0:15"))
    rc, row, err = run(capsys, "M52/IIA10", "29682733", "--from-dir", d, "--dest", tmp_path / "o")
    assert rc == 0, err
    assert "TIMEOUT (exit 0:15)" in row
    assert "iia_65519_AN_h1.ms UNIT (796 s, 8.6 GB)" in row
    assert ("iia_65519_B.ms NO ANSWER (no block: the job ended while it ran; F4: last complete round degree 13"
            in row)
    assert "gen_solve did not finish (no end line)" in row


def test_large_log_is_cut_below_1mb(tmp_path, capsys):
    d = fixture_copy(tmp_path, "m52_unit")
    log = d / M52_FS / "IIA10_65519_B.slurm.out.txt"
    text = log.read_text()
    k = text.index("gen_solve: generator rc=0")
    log.write_text(text[:k] + "".join("generator chatter %07d\n" % i for i in range(80000)) + text[k:])
    assert log.stat().st_size > 1_500_000
    rc, row, err = run(capsys, "M52/IIA10", "29682733", "--from-dir", d, "--dest", tmp_path / "o")
    assert rc == 0, err
    copy = tmp_path / "o" / "IIA10_65519_B_29682733.txt"
    assert copy.stat().st_size < 1_000_000
    assert "the middle of this file (over 900 kB) is omitted" in copy.read_text()
    assert "iia_65519_B.ms UNIT (8 h 04, 84.2 GB)" in row                # the gen_solve blocks are in the tail


def test_meaning_and_append(tmp_path, capsys):
    jobs_md = tmp_path / "JOBS.md"
    jobs_md.write_text("| time | request | event | job IDs | details |\n|---|---|---|---|---|\n"
                       "| 11-20 09:20 | - | NOTE | - | opened |\n")
    before = jobs_md.read_text()
    common = ("M52/IIA10", "29682733", "--from-dir", DATA / "m52_unit", "--dest", tmp_path / "o", "--jobs-md", jobs_md)
    rc, row, err = run(capsys, *common, "--append")
    assert rc == 2 and jobs_md.read_text() == before                    # placeholder not replaced: nothing written
    rc, row, err = run(capsys, *common, "--meaning", "<orchestrator>", "--append")
    assert rc == 2 and jobs_md.read_text() == before
    rc, row, err = run(capsys, *common, "--meaning", "chart B [1] at 65519 | CLAIM")
    assert rc == 0 and jobs_md.read_text() == before                    # --meaning alone only prints
    assert row.endswith("`. chart B [1] at 65519 \\| CLAIM |") and co.PLACEHOLDER not in row
    rc, row, err = run(capsys, *common, "--meaning", "chart B [1] at 65519 (CLAIM)", "--append")
    assert rc == 0, err
    assert jobs_md.read_text() == before + row + "\n"
    assert ROW.match(row)


def test_append_refused_for_a_running_job(tmp_path, capsys):
    d = fixture_copy(tmp_path, "m52_unit")
    sacct = d / "sacct.txt"
    sacct.write_text(sacct.read_text().replace("|COMPLETED|0:0|08:18:04|1-00:00:00", "|RUNNING|0:0|08:18:04|1-00:00:00"))
    jobs_md = tmp_path / "JOBS.md"
    jobs_md.write_text("| a | b | c | d | e |\n")
    rc, row, err = run(capsys, "M52/IIA10", "29682733", "--from-dir", d, "--dest", tmp_path / "o", "--jobs-md",
                       jobs_md, "--meaning", "x", "--append")
    assert rc == 1 and "not ended" in err and jobs_md.read_text() == "| a | b | c | d | e |\n"
    rc, row, err = run(capsys, "M52/IIA10", "29682733", "--from-dir", d, "--dest", tmp_path / "o")
    assert rc == 0 and "RUNNING (exit 0:0)" in row and "NOT FINISHED" in row


def test_usage_errors(tmp_path, capsys):
    base = ("--from-dir", DATA / "m52_unit", "--dest", tmp_path)
    assert run(capsys, "M52", "29682733", *base)[0] == 2
    assert run(capsys, "M52/IIA10", "29682733x", *base)[0] == 2
    assert run(capsys, "M52/IIA10", "1", "2", "3", "-o", "a", "-o", "b", *base)[0] == 2
    assert run(capsys, "M52/IIA10", "29682733", "--now", "2026-11-20", *base)[0] == 2
    assert run(capsys, "M52/IIA10", "29999999", *base)[0] == 1          # sacct has no record of it


# ---------------------------------------------------------------------------------------------------------------------
# pieces
# ---------------------------------------------------------------------------------------------------------------------

SAMPLE = ("a /home/jdoe7/orcd/scratch/orch/out/M52/x.ms: sha256 1\n"
          "tab\t/home/jdoe7/x\tafter and /home/ at the end /home/\n"
          "two /home/a/b and /home/c d\n"
          "written /orcd/scratch/orcd/005/jdoe7/orch/mhd/swarm/M47/work/L10.npz and /orcd/scratch/orcd/12/Jdoe7/x\n"
          "no paths here\n")


def test_strip_is_exactly_the_sed_of_the_rules():
    sed = subprocess.run(["sed", "-E", r"s#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g"],
                         input=SAMPLE, capture_output=True, text=True, check=True).stdout
    assert co.strip_text(SAMPLE, "") == sed
    stripped = co.strip_text(SAMPLE, "jdoe7")
    assert stripped == sed.replace("Jdoe7", "<user>")                   # the user name in any case
    assert co.find_leaks(stripped, "jdoe7") == []


def test_find_leaks():
    assert co.find_leaks("clean ~/orcd/scratch/orch/out/M52\n", "jdoe7") == []
    leaks = co.find_leaks("x JDOE7 y\n/home/x\nmail a.b@mit.edu\n/orcd/scratch/orcd/005/Ab/x\n", "jdoe7")
    assert leaks == ["line 1: the cluster user name", "line 2: a /home/ path", "line 3: an e-mail address",
                     "line 4: a scratch path with a user directory"]


def test_parse_helpers():
    assert co.parse_elapsed("23:00:47") == 82847
    assert co.parse_elapsed("1-00:00:47") == 86447
    assert co.parse_elapsed("05:30") == 330 and co.parse_elapsed("") is None
    assert co.parse_mem_kb("130324936K") == 130324936
    assert co.parse_mem_kb("84.5G") == int(84.5 * 1024 ** 2) and co.parse_mem_kb("512M") == 512 * 1024
    assert co.parse_mem_kb("") is None
    assert [co.fmt_secs(x) for x in (0.3, 796.1, 2719.9, 2747.9, 19448.1, 29060.2, 82813.5)] == [
        "0 s", "796 s", "45 min", "46 min", "5 h 24", "8 h 04", "23 h 00"]
    assert [co.fmt_gb(x) for x in (55632, 8559220, 14904000, 84242264, 129955640)] == [
        "0.06 GB", "8.6 GB", "14.9 GB", "84.2 GB", "130 GB"]
    assert co.fmt_when("2026-11-19T16:26:58") == "11-19 16:26" and co.fmt_when("Unknown") == "Unknown"


def test_expand_stdout():
    assert co.expand_stdout("/x/%x-%j.out", "123", "G4", "u") == "/x/G4-123.out"
    assert co.expand_stdout("/x/slurm-%A_%a.out", "123_4", "n", "u") == "/x/slurm-123_4.out"
    assert co.expand_stdout("/x/%N.out", "123", "n", "u") is None       # node name: not known afterwards
    assert co.expand_stdout("", "123", "n", "u") is None


def test_parse_gen_solve_summary_only_target():
    text = ("gen_solve: 2 target(s), timeout 10s each, threads 1, mode g2, pairs 0, elim 0\n"
            "== target /x/a.ms: sha256 00, 1 bytes\n   cmd: msolve -f /x/a.ms -o /x/a.ms.answer -t 1 -g 2\n"
            "   rc=0 seconds=1.0 maxrss_kb=1000 timed_out=0 timeout=10s omp_num_threads=1 rlimit_as=unlimited\n"
            "   answer: UNIT (1 elements, mode g2)\n   head: [1]:\n"
            "gen_solve: summary\n   /x/a.ms: UNIT (1 elements, mode g2)\n"
            "   /x/b.ms: NO ANSWER (the runner itself failed, rc=1)\n"
            "gen_solve: end 2026-11-20T00:00:00-05:00 elapsed 3s; targets without answer: 1 of 2\n")
    gs = co.parse_gen_solve(text)
    assert [(t.name, t.status) for t in gs.targets] == [("a.ms", "UNIT"), ("b.ms", "NO ANSWER")]
    assert gs.targets[0].log_path == "/x/a.ms.log" and gs.without_answer == (1, 2)
    assert co.target_text(gs.targets[1], None) == "b.ms NO ANSWER (the runner itself failed, rc=1)"


def test_f4_summary_from_last_messages():
    msg = (" 15    1048    1086 7843641 x 8712745     0.01%       99 new     949 zero      1305.30 | 19292.85      |  15"
           "       7     897 6831649 x 7676617     0.01%        0 new       7 zero       626.26 | 676.61        |  16"
           "     858     890")
    assert co.f4_summary("", msg) == (
        "F4: last complete round degree 15, 7 pairs selected, 897 in the list, matrix 6831649 x 7676617; cut line: "
        "degree 16 started; highest degree 16, largest matrix 7843641 x 8712745 (gen_solve's last messages)")
    assert co.f4_summary("msolve overall time 1 sec\n", "") is None


def test_reader_and_remote_commands_are_read_only(monkeypatch):
    words = set(re.findall(r"[A-Za-z_]+", co.READER))
    assert not words & {"rm", "mv", "cp", "touch", "mkdir", "tee", "dd", "truncate", "chmod", "ln", "sbatch",
                        "scancel", "scontrol", "srun", "sed", "eval", "exec", "source"}
    assert ">" not in co.READER
    calls = []

    def fake_run(cmd, input=None, capture_output=None, timeout=None):
        calls.append((cmd, input))
        remote = cmd[-1]
        if remote == "whoami":
            out, err, rc = b"jdoe7\n", b"", 0
        elif remote.startswith("sacct") and "StdOut" in remote:
            out, err, rc = b"", b'sacct: error: Invalid field requested: "StdOut"\n', 1
        elif remote.startswith("sacct"):
            out, err, rc = (DATA / "x37_timeout/sacct.txt").read_bytes(), b"", 0
        else:
            n = len(remote.split()) - 4
            nonce = remote.split()[3]
            out = "".join("@@%s BEGIN %d\n\n@@%s END %d missing\n" % (nonce, i, nonce, i) for i in range(n)).encode()
            err, rc = b"", 0
        return subprocess.CompletedProcess(cmd, rc, out, err)

    monkeypatch.setattr(co.subprocess, "run", fake_run)
    rc = co.main(["X37/AX11R", "29607521", "-o", "X37/AX11R_p65521.slurm.out", "--dest", "/nonexistent/never"])
    assert rc == 1                                                       # the fake log is missing: no copy
    remotes = [c[-1] for c, _ in calls]
    assert all(c[:6] == list(co.SSH) for c, _ in calls)
    assert remotes[0] == "whoami"
    assert remotes[1].startswith("sacct -P -j 29607521 -o ") and "StdOut" in remotes[1]
    assert remotes[2].startswith("sacct -P -j 29607521 -o ") and "StdOut" not in remotes[2]
    assert remotes[3].startswith("bash -s -- ") and calls[3][1] == co.READER.encode()
    assert "'cat:~/orcd/scratch/orch/out/X37/AX11R_p65521.slurm.out'" in remotes[3]
    assert len(calls) == 4


def test_inputs_are_never_read():
    for op, path in (("cat", "/x/a.ms"), ("head", "/x/a.ms"), ("tail", "/x/a.ms"), ("head", "/x/a.log"),
                     ("tail", "/x/a.answer"), ("rm", "/x/a")):
        with pytest.raises(co.Fail):
            co._check_op(op, path)
