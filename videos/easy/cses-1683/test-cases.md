# Test-case walkthroughs

## One directed cycle

For `1 -> 2 -> 3 -> 1`, every planet reaches every other, so all three labels match and the kingdom count is one.

## Two cycles with a one-way bridge

If cycle A has one arrow to cycle B, A can reach B but B cannot return. The cycles must receive different labels.

## Isolated planet

A planet with no route is still an SCC of size one and receives its own valid kingdom ID.

## Independent validation

For random small graphs, DFS from every start builds a literal reachability table. Two output labels match exactly when both reachability directions are true.
