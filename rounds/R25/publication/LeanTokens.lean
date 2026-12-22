import Lean.Parser

/- Independent check of the source token stream, without elaborating any
proof. Use Lean's built-in tokens plus punctuation for library notation.
The table is deliberately fixed across files. The line check in compare.py
also compares every gap within each nonblank code line. -/
open Lean Lean.Parser

private partial def trivia : ParserFn := fun c s =>
  let s := whitespace c s
  if s.hasError || c.atEnd s.pos then s
  else if c.get s.pos == '/' && c.getNext s.pos == '-' then
    -- whitespace already consumed ordinary comments. Lean normally parses
    -- the two doc-comment forms as syntax. Skip their bodies with Lean's
    -- own nested block-comment scanner, at the actual token boundary.
    let j := c.next (c.next s.pos)
    if c.get j == '-' || c.get j == '!' then
      let s := finishCommentBlock (pushMissingOnError := false) 1 c (s.setPos (c.next j))
      if s.hasError then s else trivia c s
    else s
  else s

private def tokenizeOne : ParserFn := fun c s =>
  -- The number in a projection such as (h x).2.imp is a field index.
  let ch := c.get s.pos
  let s := if ch.isDigit && ch != '0' && s.pos.byteIdx > 0 && c.get (c.prev s.pos) == '.'
    then fieldIdxFn c s
    else tokenFn [] c s
  if s.hasError then s else trivia c s

private def symbols (env : Environment) : TokenTable := Id.run do
  let mut t := Module.updateTokens (getTokenTable env)
  for ch in "!#$%&()*+,-./:;<=>?@[\\]^_{|}~¬·¹Ã×ˢˣΓΔΘΙΛΞΣΦΨΩαβγδεζηθικμνξπρςστφχψωϑᗮᵀᵐᵢᵣᵥᵦᶜᶠ‖•‹›⁄⁰⁻₀₁₂₃₄₅₆₇₈₉₊ₐₑₗₘₙₛℂℓℕℚℝℤℵ←↑→↓↔↥↦⇑∀∂∃∅∈∉∏∑∘∙√∞∣∧∨∩∪∫≃≠≤≥⊆⊓⊔⊕⊢⊤⊥⋃⌈⌉⌊⌋▸⟦⟧⟨⟩⟪⟫⦃⦄⧸⨅⨆⨯⬝⸨⸩𝓝𝓟𝕜".toList do
    if !isIdFirst ch then
      let tok := String.singleton ch
      t := t.insert tok tok
  for tok in ["''", "∑'", "⁻¹", "⁻¹'", "∈ᶠ", "→ₗ", "→L", "→ₗᵢ"] do
    t := t.insert tok tok
  return t

private def readContext (root file : String) : IO InputContext := do
  let path := System.FilePath.mk root / file
  let src ← IO.FS.readFile path
  let ctx := mkInputContext src path.toString false
  let (_, _, msgs) ← parseHeader ctx
  if msgs.hasErrors then throw <| IO.userError s!"invalid imports in {path}"
  return ctx

private def one (ictx : InputContext) (mc : ParserModuleContext) (t : TokenTable)
    (s : ParserState) : IO (String × ParserState) := do
  let start := s.pos
  let next := tokenizeOne.run ictx mc t s
  if next.hasError || next.pos <= start then
    throw <| IO.userError s!"{ictx.fileName}, near {ictx.get start}: {next.toErrorMsg ictx}"
  let some stop := next.stxStack.back.getTailPos?
    | throw <| IO.userError s!"missing token extent in {ictx.fileName}"
  unless start < stop && stop <= next.pos do
    throw <| IO.userError s!"invalid token extent in {ictx.fileName}"
  return (ictx.extract start stop, next.popSyntax)

private def compareBuffers (x y : InputContext) (mc : ParserModuleContext)
    (t : TokenTable) : IO Nat := do
  let mut a := trivia.run x mc t (mkParserState x.inputString)
  let mut b := trivia.run y mc t (mkParserState y.inputString)
  if a.hasError || b.hasError then throw <| IO.userError s!"initial comment in {x.fileName}"
  let mut n := 0
  while !x.atEnd a.pos && !y.atEnd b.pos do
    let (strA, nextA) ← one x mc t a
    let (strB, nextB) ← one y mc t b
    n := n + 1
    unless strA == strB do
      throw <| IO.userError s!"{x.fileName}, token {n}: {repr strA} != {repr strB}"
    a := nextA
    b := nextB
  unless x.atEnd a.pos && y.atEnd b.pos do
    throw <| IO.userError s!"trailing tokens in {x.fileName} or {y.fileName}"
  return n

def main (args : List String) : IO Unit := do
  let [original, publication, manifest] := args
    | throw <| IO.userError "expected two source directories and a list of relative paths"
  let env ← mkEmptyEnvironment
  let mc : ParserModuleContext := { env, options := {} }
  let table := symbols env
  let mut n := 0
  let mut total := 0
  for file in (← IO.FS.readFile manifest).splitOn "\n" do
    if file.isEmpty then continue
    let left ← readContext original file
    let right ← readContext publication file
    total := total + (← compareBuffers left right mc table)
    n := n + 1
    if n % 500 == 0 then IO.println s!"  {n} files compared"
  IO.println s!"PASS: parsed {n} module header pairs, compared {total} equal tokens using Lean {Lean.versionString} Parser.tokenFn and fieldIdxFn with a fixed symbol table."
