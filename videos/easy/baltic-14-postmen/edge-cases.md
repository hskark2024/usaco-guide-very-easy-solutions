# Edge-case checklist

- One simple cycle: exactly one output line.
- Several cycles sharing one articulation junction.
- An Euler circuit that revisits multiple junctions before the final return.
- Output tour starts are not repeated at line ends.
- Every line contains distinct junction numbers.
- Shared edge IDs prevent an undirected street from being used twice.
- Defensive rejection of odd degree or an incomplete Euler circuit.
- Minimum simple cycle has three junctions because loops and parallel streets are absent.
- Maximum `n = 500000`, `m = 500000` uses no recursive DFS.
