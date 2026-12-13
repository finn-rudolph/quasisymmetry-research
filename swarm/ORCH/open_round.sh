#!/usr/bin/env bash
# Last updated 2026-12-12 20:42 by the orchestrator (Codex)
# Open round R<n> (orchestrator only; why: rules/ORCH.md, A round's life; commands: swarm/ORCH/HOWTO.md, Rounds).
# It commits nothing.
#
#   swarm/ORCH/open_round.sh [--dry-run] [--no-jobs] [--root <dir>] <n> [<last merge commit>]
#
# 0. Refuses to open without rounds/R<n>/aim.md, the round's aim in the user's words (the user, 7 Dec 2026: ask the
#    user for it before the opening and write it there); --dry-run only warns.
# 1. Creates rounds/R<n>/ from rounds/template/. A rounds/R<n>/ that exists already is used if it holds no LANES.md or
#    JOBS.md (a file put there before the opening, e.g. aim.md or the strategy agent's STRATEGY.md): its files are kept,
#    the template adds only what is missing.
# 2. Its LANES.md: the template with the round number, the date and the next free IDs filled in; at the top, the last
#    merge commit (default HEAD); the rows of the current round's lanes (rounds/CURRENT) that have not ended or been
#    dropped (the rows `swarm/sw status --tsv <LANES.md>` lists) and the items of its "Next lanes" section.
# 3. Its JOBS.md: one NOTE row per cluster job of ours still queued or running (`squeue --me` over ssh, as the watcher
#    does; the tasks of an array are one job), named by its request from the current JOBS.md: its SUB row, else a NOTE
#    row that lists it (a job carried over from an earlier round), else only the job name (fill in the request).
# 4. Writes rounds/CURRENT and deletes swarm/.state/watch_*.txt (the watcher's state).
# Then fill in what it lists, restart the watcher (HOWTO.md, Watcher) and commit rounds/R<n>/ and rounds/CURRENT.
#
#   --dry-run       print the new files and what would change; change nothing (it still asks the cluster)
#   --no-jobs       no ssh (cluster unreachable): JOBS.md says that the running jobs still need their NOTE rows
#   --root <dir>    act on <dir>/rounds and <dir>/swarm (lane directories, .state) instead of the repository's (tests);
#                   the merge commit still comes from the repository
set -u
if locale -a 2>/dev/null | grep -qix 'c\.utf-\?8'; then export LC_ALL=C.UTF-8; else export LC_ALL=C; fi
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SELF="$ROOT/swarm/ORCH/open_round.sh"
die() { echo "open_round: $*" >&2; exit 2; }
warn() { echo "open_round: warning: $*" >&2; }
usage() { awk 'NR > 2 && /^#/ { sub(/^# ?/, ""); print; next } NR > 2 { exit }' "$SELF"; exit 2; }
short() { if [ ${#1} -le "$2" ]; then printf '%s' "$1"; else printf '%s...' "${1:0:$2}"; fi; }   # <text> <characters>

DRY=0 JOBS=1 BASE=$ROOT args=()
while [ $# -gt 0 ]; do
  case $1 in
    --dry-run) DRY=1 ;;
    --no-jobs) JOBS=0 ;;
    --root) [ $# -ge 2 ] || usage; BASE=$(cd "$2" && pwd) || die "no directory $2"; shift ;;
    -h|--help) usage ;;
    -*) die "unknown option $1" ;;
    *) args+=("$1") ;;
  esac
  shift
done
[ ${#args[@]} -ge 1 ] && [ ${#args[@]} -le 2 ] || usage
N=${args[0]#R}
[[ $N =~ ^[1-9][0-9]*$ ]] || die "the round number: a positive integer (13 for R13)"
RD=$BASE/rounds NEW=R$N
CUR=$(cat "$RD/CURRENT" 2>/dev/null) || die "no $RD/CURRENT"
CL=$RD/$CUR/LANES.md CJ=$RD/$CUR/JOBS.md
for f in "$CL" "$CJ" "$RD/template/LANES.md" "$RD/template/JOBS.md"; do [ -f "$f" ] || die "no $f"; done
PRE=""   # rounds/R<n>/ made before the opening (the user, 3 Dec: R16 held the strategy agent's file): kept, not refused
if [ -e "$RD/$NEW" ]; then
  [ -d "$RD/$NEW" ] || die "$RD/$NEW exists and is not a directory"
  for f in LANES.md JOBS.md; do [ ! -e "$RD/$NEW/$f" ] || die "$RD/$NEW/$f exists: $NEW is open already"; done
  PRE=$(cd "$RD/$NEW" && find . -mindepth 1 -maxdepth 1 -printf '%f ' | sort); PRE=${PRE% }; PRE=${PRE:-(empty)}
fi
PREV=${CUR#R}
[[ $PREV =~ ^[0-9]+$ ]] || PREV=$((N - 1))
[ "$N" -eq $((PREV + 1)) ] || warn "the current round is $CUR; opening $NEW"

# --- the last merge commit -------------------------------------------------------------------------------------------
C=${args[1]:-HEAD}
SHA=$(git -C "$ROOT" rev-parse -q --verify "$C^{commit}") || die "not a commit: $C"
SUBJ=$(short "$(git -C "$ROOT" log -1 --format=%s "$SHA")" 120)
CDATE=$(git -C "$ROOT" log -1 --format=%cd --date=format:'%Y-%m-%d %H:%M' "$SHA")
MERGE="Last merge commit: \`$SHA\` ($CDATE, \"$SUBJ\")."

# --- lanes ------------------------------------------------------------------------------------------------------------
TSV=$("$ROOT/swarm/sw" status --tsv "$CL") || die "swarm/sw status --tsv $CL failed"
NUMS=$(printf '%s\n' "$TSV" | awk -F'\t' '$5 != "" { print $5 }' | sort -un | tr '\n' ' ')
ROWS=$(awk -v nums="$NUMS" 'BEGIN { n = split(nums, a, " "); for (i = 1; i <= n; i++) k[a[i]] = 1 } NR in k' "$CL")
CARRIED=$(printf '%s\n' "$ROWS" | awk -F'|' 'NF >= 4 { id = $2; gsub(/[ *`]/, "", id); printf "%s%s", s, id; s = ", " }')
# Keep each proposal with its continuation lines and subgroup. Only a peer or higher heading ends the section.
NEXT=$(awk '/^##?[ \t]/ { sec = ($0 ~ /^## +Next lanes/); it = 0; group = ""; next }
            !sec { next }
            /^###+[ \t]/ { group = $0; it = 0; next }
            /^- / {
              it = ($0 !~ /^- *<[^>]*> *$/)
              if (it) {
                if (group != "") { if (seen) print ""; print group; print ""; group = "" }
                print; seen = 1
              }
              next
            }
            /^[ \t]+[^ \t]/ { if (it) print; next }
            { it = 0 }' "$CL")
NNEXT=$(printf '%s' "$NEXT" | grep -c '^- ')
grep -q '^## \+Next lanes' "$CL" || NOSEC=1
nextid() {   # <letter>: one above every ID used (lane directories, rows of the current LANES.md), at least the current
  local L=$1 m=0 k d   # round's "Next free IDs"
  for d in "$BASE/swarm/$L"[0-9]*/; do
    k=$(basename "$d"); k=${k#"$L"}
    [[ $k =~ ^[0-9]+$ ]] && [ "$k" -gt "$m" ] && m=$k
  done
  k=$(awk -F'|' -v L="$L" 'NF >= 4 { id = $2; gsub(/[ *`]/, "", id)
                                     if (id ~ "^" L "[0-9]+$" && substr(id, 2) + 0 > m) m = substr(id, 2) + 0 }
                           END { print m + 0 }' "$CL")
  [ "$k" -gt "$m" ] && m=$k
  m=$((m + 1))
  k=$(grep -m1 '^Next free IDs' "$CL" | grep -o "\b$L[0-9]\+" | head -1); k=${k#"$L"}
  [ -n "$k" ] && [ "$k" -gt "$m" ] && m=$k
  echo "$L$m"
}

# --- jobs ------------------------------------------------------------------------------------------------------------
MD=$(date '+%m-%d %H:%M') NJ=0 NOREQ=""
if [ "$JOBS" = 1 ]; then
  Q=$(timeout 90 ssh -o BatchMode=yes engaging 'squeue --me -h -o "%i %j %T"' 2>/dev/null) \
    || die "squeue over ssh failed: check access (swarm/ORCH/HOWTO.md, Cluster 1), or pass --no-jobs"
  # one line per job: <ID> TAB <name> TAB <state, or the states of an array's tasks with their counts>
  JOBL=$(printf '%s\n' "$Q" | awk 'NF >= 3 { split($1, b, "_"); id = b[1]
             if (!(id in nm)) { nm[id] = $2; ids[++n] = id }
             if (!((id, $3) in c)) sts[id] = sts[id] (sts[id] == "" ? "" : " ") $3
             c[id, $3]++; t[id]++; arr[id] = arr[id] || (b[2] != "") }
           END { for (i = 1; i <= n; i++) { id = ids[i]; s = ""
                   if (!arr[id]) s = sts[id]
                   else { m = split(sts[id], a, " ")
                          for (j = 1; j <= m; j++) s = s (j > 1 ? ", " : "") a[j] " " c[id, a[j]]
                          s = "array tasks (squeue lines): " s }
                   print id "\t" nm[id] "\t" s } }' | sort -n)
  # the request of each job: its SUB row in the current JOBS.md, else a NOTE row listing it (IDs and ranges a-b)
  REQS=$(awk -F'|' -v ids="$(printf '%s\n' "$JOBL" | cut -f1 | tr '\n' ' ')" '
           BEGIN { n = split(ids, a, " "); for (i = 1; i <= n; i++) want[a[i]] = 1 }
           NF >= 7 { ev = $4; gsub(/ /, "", ev); if (ev != "SUB" && ev != "NOTE") next
                     req = $3; gsub(/^ +| +$/, "", req); if (req == "-" || req == "") next
                     t = $2; gsub(/^ +| +$/, "", t)
                     d = $6; for (k = 7; k < NF; k++) d = d "|" $k; gsub(/^ +| +$/, "", d)
                     s = $5
                     while (match(s, /[0-9]+(-[0-9]+)?/)) {
                       tok = substr(s, RSTART, RLENGTH); s = substr(s, RSTART + RLENGTH)
                       lo = tok; hi = tok; if (index(tok, "-")) { split(tok, r, "-"); lo = r[1]; hi = r[2] }
                       for (id in want) if (id + 0 >= lo + 0 && id + 0 <= hi + 0) {
                         if (ev == "SUB") su[id] = t "\t" req "\t" d; else no[id] = t "\t" req "\t" d } } }
           END { for (id in want) if (id in su) print id "\tSUB\t" su[id]; else if (id in no) print id "\tNOTE\t" no[id] }' "$CJ")
  JROWS=""
  while IFS=$'\t' read -r id name st; do
    [ -n "$id" ] || continue
    NJ=$((NJ + 1))
    m=$(printf '%s\n' "$REQS" | awk -F'\t' -v id="$id" '$1 == id' | head -1)
    if [ -n "$m" ]; then
      IFS=$'\t' read -r _ ev t req d <<< "$m"
      d=$(short "$d" 300)
      case $ev in
        SUB) txt="$st at the opening (job $name). Submitted in $CUR, SUB row $t: $d" ;;
        *) txt="$st at the opening (job $name). From $CUR's NOTE row $t: $d" ;;
      esac
    else
      req="?"; NOREQ="$NOREQ $id"
      txt="$st at the opening (job $name). No SUB or NOTE row in $CUR's JOBS.md lists it: name its request by hand"
    fi
    JROWS="$JROWS| $MD | $req | NOTE | $id | $(printf '%s' "$txt" | tr '|' '/') |"$'\n'
  done <<< "$JOBL"
  JROWS=${JROWS%$'\n'}
  if [ "$NJ" -gt 0 ]; then JSAY="one NOTE row each below (squeue at $MD; add what an answer means and what follows where a row lacks it)"
  else JSAY="none (squeue at $MD)"; fi
else
  JROWS="" JSAY="<not listed yet (open_round.sh --no-jobs): one NOTE row each below, with what an answer means and what follows; or: none>"
fi

# --- the new files ----------------------------------------------------------------------------------------------------
T=$(mktemp -d) || die "mktemp failed"
trap 'rm -rf "$T"' EXIT
NEXTM=$(nextid M) NEXTX=$(nextid X)
[ -n "$NEXT" ] || NEXT="- none"
export STAMP="$(date '+%Y-%m-%d %H:%M')" AGENT="the orchestrator (swarm/ORCH/open_round.sh)" N MERGE PREV \
       DATE="$(date '+%-d %b %H:%M')" NEXTM NEXTX NEXT ROWS MD JSAY JROWS
REP='function rep(s, a, b,   i) { i = index(s, a); return i ? substr(s, 1, i - 1) b substr(s, i + length(a)) : s }'
awk "$REP"'
  { l = $0
    if (NR == 1) { l = rep(l, "<YYYY-MM-DD HH:MM>", ENVIRON["STAMP"]); l = rep(l, "<agent>", ENVIRON["AGENT"]) }
    if (l ~ /^# Round <n>:/) { print rep(l, "<n>", ENVIRON["N"]); print ""; print ENVIRON["MERGE"]; dm = 1; next }
    if (l ~ /^Status: opened <date>/) { l = rep(l, "<date>", ENVIRON["DATE"]); l = rep(l, "<n-1>", ENVIRON["PREV"]) }
    if (l ~ /^Next free IDs:/) { l = rep(l, "M<n>", ENVIRON["NEXTM"]); l = rep(l, "X<n>", ENVIRON["NEXTX"]) }
    if (l ~ /^#/) sec = (l ~ /^## +Next lanes/)
    if (sec && l ~ /^- *<[^>]*> *$/) { print ENVIRON["NEXT"]; dn = 1; next }
    print l
    if (hdr && l ~ /^\|[- |]*$/) { if (ENVIRON["ROWS"] != "") print ENVIRON["ROWS"]; hdr = 0; dr = 1 }
    if (l ~ /^\| *ID *\|/) hdr = 1 }
  END { if (!dm) print "no \"# Round <n>:\" heading" > "/dev/stderr"
        if (!dr) print "no lane table (\"| ID |\" and its separator line)" > "/dev/stderr"
        if (!dn) print "no \"- <...>\" placeholder in its \"## Next lanes\" section" > "/dev/stderr"
        exit (dm && dr ? (dn || ENVIRON["NEXT"] == "- none" ? 0 : 1) : 1) }' \
  "$RD/template/LANES.md" > "$T/LANES.md" || die "rounds/template/LANES.md does not have the expected form (above)"
awk "$REP"'
  { l = $0
    if (l ~ /^# Round <n>:/) l = rep(l, "<n>", ENVIRON["N"])
    if (l ~ /^\| *<MM-DD HH:MM> *\|/ && index(l, "log opened")) {
      l = rep(l, "<MM-DD HH:MM>", ENVIRON["MD"]); l = rep(l, "Round <n>", "Round " ENVIRON["N"])
      if (match(l, /<one NOTE row[^>]*>/)) l = substr(l, 1, RSTART - 1) ENVIRON["JSAY"] substr(l, RSTART + RLENGTH)
      print l; if (ENVIRON["JROWS"] != "") print ENVIRON["JROWS"]; d = 1; next }
    print l }
  END { if (!d) { print "no \"| <MM-DD HH:MM> | ... log opened\" row" > "/dev/stderr"; exit 1 } }' \
  "$RD/template/JOBS.md" > "$T/JOBS.md" || die "rounds/template/JOBS.md does not have the expected form (above)"
OTHER=$(cd "$RD/template" && find . -mindepth 1 -maxdepth 1 ! -name LANES.md ! -name JOBS.md -printf '%f ')
WS=$(cd "$BASE/swarm/.state" 2>/dev/null && ls watch_*.txt 2>/dev/null | tr '\n' ' '); WS=${WS% }

# --- report, and write ------------------------------------------------------------------------------------------------
rel() { printf '%s' "${1#"$BASE"/}"; }
AIM=$RD/$NEW/aim.md   # the round's aim, written with the user before the opening (the user, 7 Dec 2026)
if ! grep -q '[^[:space:]]' "$AIM" 2>/dev/null; then
  [ "$DRY" = 1 ] || die "no $(rel "$AIM") (or it is empty): ask the user for the round's aim and write it there first"
  warn "no $(rel "$AIM") (or it is empty): the opening will refuse; ask the user for the round's aim first"
fi
if [ "$DRY" = 1 ]; then
  echo "open_round.sh $N, DRY RUN (nothing is written):"
  if [ -n "$PRE" ]; then
    echo "- would fill the existing $(rel "$RD/$NEW")/ (kept: $PRE) from $(rel "$RD/template")/ (LANES.md and JOBS.md as below${OTHER:+; copied where missing: $OTHER})"
  else
    echo "- would create $(rel "$RD/$NEW")/ from $(rel "$RD/template")/ (LANES.md and JOBS.md as below${OTHER:+; copied as they are: $OTHER})"
  fi
else
  [ -n "$PRE" ] || mkdir "$RD/$NEW" || die "cannot create $RD/$NEW"
  for e in $(cd "$RD/template" && find . -mindepth 1 -maxdepth 1 -printf '%f\n'); do   # what is there already stays
    [ -e "$RD/$NEW/$e" ] || cp -r "$RD/template/$e" "$RD/$NEW/" || die "copying $e into $RD/$NEW failed"
  done
  cp "$T/LANES.md" "$T/JOBS.md" "$RD/$NEW/" || die "copying into $RD/$NEW failed"
  printf '%s\n' "$NEW" > "$RD/CURRENT" || die "cannot write $RD/CURRENT"
  [ -z "$WS" ] || (cd "$BASE/swarm/.state" && rm -f -- $WS)
  echo "open_round.sh $N:"
  if [ -n "$PRE" ]; then echo "- filled the existing $(rel "$RD/$NEW")/ (kept: $PRE) from $(rel "$RD/template")/${OTHER:+ (also copied where missing: $OTHER)}"
  else echo "- created $(rel "$RD/$NEW")/ from $(rel "$RD/template")/${OTHER:+ (also copied: $OTHER)}"; fi
fi
w() { [ "$DRY" = 1 ] && printf 'would %s' "$1" || printf '%s' "$2"; }
echo "- $(w record recorded) the last merge commit at the top of LANES.md: $SHA ($CDATE, $SUBJ)$([ -n "${args[1]:-}" ] || echo "; HEAD now, a second argument names another")"
echo "- $(w carry carried) from $CUR's LANES.md the rows of the lanes not ended or dropped: ${CARRIED:-none}"
if [ -n "${NOSEC:-}" ]; then echo "- $CUR's LANES.md has no \"Next lanes\" section: next lanes none"
else echo "- $(w carry carried) $NNEXT item(s) of $CUR's \"Next lanes\""; fi
echo "- next free IDs: $NEXTM, $NEXTX"
if [ "$JOBS" = 1 ]; then
  echo "- $(w write wrote) $NJ NOTE row(s) for our jobs still queued or running (squeue)${NOREQ:+; no request found for:$NOREQ (named ? in JOBS.md)}"
else
  echo "- no jobs listed (--no-jobs): JOBS.md asks for them"
fi
echo "- $(w "write $(rel "$RD/CURRENT"): $NEW (now $CUR)" "wrote $(rel "$RD/CURRENT"): $NEW (was $CUR)")"
echo "- $(w delete deleted) the watcher's state in $(rel "$BASE/swarm/.state"): ${WS:-(none there)}"
if [ "$DRY" = 1 ]; then
  for f in LANES.md JOBS.md; do echo; echo "===== $(rel "$RD/$NEW")/$f ====="; cat "$T/$f"; done
  echo
fi
LEFT=$(for f in LANES.md JOBS.md; do sed 's/`[^`]*`//g' "$T/$f" | grep -n '<[^<>]*>' | sed "s|^|$NEW/$f:|"; done)
if [ -n "$LEFT" ]; then echo "Fill in by hand:"; printf '%s\n' "$LEFT" | cut -c1-200 | sed 's/^/  /'; fi
[ "$DRY" = 1 ] || echo "Then restart the watcher and commit: git add $(rel "$RD/$NEW") $(rel "$RD/CURRENT")"
exit 0
