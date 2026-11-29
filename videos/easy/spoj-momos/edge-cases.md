# Edge-case checklist

- `N=1`, where index zero is always eaten.
- Hunger value `1`, which eats every position.
- Duplicate hunger values.
- One hunger divides another.
- Pairwise-coprime hunger values.
- A hunger value equal to `N`.
- Subset LCM larger than `N-1`.
- LCM multiplication that would overflow without capping.
- Both statement regimes at their maximum sizes.
