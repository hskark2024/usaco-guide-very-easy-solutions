# Edge-case checklist

- One large SCC.
- Isolated singleton component beside other paths.
- One directed path.
- Branches pointing away from a component.
- Branches pointing toward a component.
- Mixed SCC sizes and component-tree orientations.
- Exclude the starting intersection itself.
- Maximum `N = 50000`, `M = 100000` without recursion.
