# Test-case walkthroughs

## Valid chain

Fragments `aba`, `bac`, `aca` create edges `ab -> ba`, `ba -> ac`, and `ac -> ca`. Degrees force `ab` as the start and `ca` as the end. The state route rebuilds `abaca`.

## Duplicate fragments

Seven copies of `aaa` become seven parallel self-loop edges at state `aa`. Hierholzer consumes every copy separately and reconstructs nine `a` characters, whose seven windows are all `aaa`.

## Disconnected balanced pieces

Fragments `aaa` and `bbb` make two balanced self-loop components. Degree checks pass, but a traversal from one state contains only one edge. The route-size check detects the unused edge and prints `NO`.

## Independent validation

For small random multisets, the verifier searches unused fragment indices with memoization and literal two-character overlap. Successful C++ output is accepted only when its complete window multiset equals the input multiset.
