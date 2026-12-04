# Test-case walkthroughs

## One word using `a`, `b`, and `c`

The word is correct whenever at least one of those three letters is selected. Every answer is zero or one; each occurs an even number of times across 24-bit masks, so the XOR is zero.

## Eight disjoint triples

Use `abc`, `def`, through `vwx`. Exactly `k` groups are hit in `C(8,k) * 7^k` vowel masks. Only `k=0` and `k=8` have odd multiplicity, so the answer is `8^2 = 64`.

## Repeated letters

`aaa` uses only the `a` bit. It is counted once, not three times, when `a` is a vowel.
