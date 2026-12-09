module

public import QS.Statements.N
public import QS.Statements.TStar4

/-! Referee test (X91 review): a module importing X90's (N) (a non-module) and X91's (T*_4). Expected to fail. -/

public section
example (h : QS.TStar4) (red : QS.TStar4 → QS.N) : QS.N := red h
end
