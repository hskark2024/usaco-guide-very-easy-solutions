# Test-case walkthroughs

## Five units

For sizes `1 2 3 4 5` with `A=-1`, `B=2`, and `C=3`, each possible final cut is represented by a line. The optimized DP returns `-10`, matching direct enumeration of all earlier cuts.

## One unit

Only the empty prefix may precede the unit. The zero line wins, so the result is exactly the score formula evaluated at that unit's size.

## More groups are useful

With a positive constant `C` and a sharply negative square term, splitting can beat one large group. The hull automatically chooses a recent prefix line for each cut.
