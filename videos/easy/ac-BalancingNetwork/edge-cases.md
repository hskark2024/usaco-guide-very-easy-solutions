# Edge-case checklist

- Minimum two wires.
- A disconnected wire causing `-1`.
- Repeated balancers between the same pair.
- Common destination at the top, bottom, or middle wire.
- Multiple valid common destinations.
- Both endpoint Booleans false during reconstruction.
- Both endpoint Booleans true during reconstruction.
- Maximum `N=50,000`, `M=100,000`, and memory use.
- Input is the `T=1` Easy subtask, not the separate `T=2` request.
