# Test-case walkthroughs

## `N=14, M=11`

The construction `RRRLR` visits `1, 4, 9, 2, 11`. Every endpoint lies inside `1..14`.

## `N=14, M=5`

The exact small DP exhausts all legal layers without setting bit `5`, so it prints `NO`.

## `M=1001`

Choose `x=31`, because `31^2=961` has the same odd parity. Thirty-one right moves reach `961`, and twenty `LR` pairs add forty to reach `1001`.
