# Test-case walkthroughs

## Official first example

For `15, 1, 2, 4, 8` and length two, there are thirteen compatible ordered pairs.

## Length one

No transition is needed. The identity matrix has one diagonal entry per input position, so summing it returns `n`.

## Duplicate values

With two copies of `1`, every XOR is zero. They remain two distinct states, producing four length-two choices.
