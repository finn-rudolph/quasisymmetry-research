module
public theorem foo : 1 = 1 := sorry
public theorem bar : True := by
  have := foo
  trivial
