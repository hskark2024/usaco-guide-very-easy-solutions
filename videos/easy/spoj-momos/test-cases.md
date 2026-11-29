# Test-case walkthroughs

## Official example

For `N=20` and hunger values `3,6,5`, hunger six is redundant because every multiple of six is already a multiple of three. The union of multiples of three or five contains nine positions, leaving `11`.

## Hunger one

If any pig has hunger one, every index is divisible by one. The answer is zero, and all other hunger values are redundant.

## Hunger equal to N

With one hunger value equal to `N`, only index zero is eaten from `0..N-1`. The answer is `N-1`, which checks the extra zero in the intersection formula.
