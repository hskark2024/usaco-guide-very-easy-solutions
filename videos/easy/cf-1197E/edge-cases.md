# Edge-case checklist

- Only one doll.
- Many dolls with identical dimensions.
- Several successor chains tie for minimum space.
- No doll can contain the current doll.
- A legal container has inner capacity exactly equal to the current outer volume.
- The best chain may begin at any sorted index.
- Counts require modulo `1,000,000,007`.
- Volumes reach `1,000,000,000` and `N=200,000`.
