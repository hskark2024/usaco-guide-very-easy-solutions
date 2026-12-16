# Test-case walkthroughs

## One cycle and an exit

Rooms 1 and 2 form a cycle with 4 and 5 coins. An exit reaches room 3 with 2 coins. Entering the cycle collects 9, then the exit raises the total to 11.

## Competing branches

If one component points to two separate destinations, a single walk chooses one branch. The DP compares complete path totals rather than adding both branches.

## Several sources

The collector may start anywhere, so every component begins with its own coin sum before predecessor relaxations.

## Independent validation

For up to eight rooms, the verifier explores every `(current room, collected mask)` state and compares the greatest literal coin sum.
