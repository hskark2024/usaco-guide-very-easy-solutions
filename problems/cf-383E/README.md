# Codeforces 383E — Vowels

- Official problem: [Codeforces 383E — Vowels](https://codeforces.com/contest/383/problem/E)
- USACO Guide ID: `cf-383E`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [SOS DP module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/DP_SOS.problems.json)
- Topics: bitmasks, subset sums, SOS DP
- Solution: [`solutions/cf-383E.cpp`](../../solutions/cf-383E.cpp)

## Paraphrased summary

Each dictionary entry uses three of the first 24 lowercase letters. For every possible choice of vowel letters, count how many words contain at least one chosen letter, square that count, and XOR all the squares.

## Visualization

Put every word into the cell matching its set of distinct letters. The SOS transform makes each mask collect every cell below it in the subset lattice. A vowel choice then asks one complement lookup: how many word masks use consonants only?

```mermaid
flowchart LR
    W[three-letter word] --> M[distinct-letter mask]
    M --> F[exact frequency table]
    F --> S[SOS subset sums]
    V[vowel mask] --> C[24-bit complement]
    C --> S
    S --> B[incorrect words]
    B --> G[n minus incorrect]
    G --> X[XOR square]
```

## Approach

1. Convert each word to a 24-bit mask and count exact frequencies.
2. Run the subset zeta transform so `count[mask]` includes every word mask that is a submask of `mask`.
3. Enumerate every vowel mask `v`.
4. Words with no vowel are exactly the submasks of `ALL ^ v`, so the number of correct words is `n - count[ALL ^ v]`.
5. XOR the square of every correct-word count.

## Why it is correct

After SOS DP, `count[c]` equals the number of dictionary words whose distinct-letter masks are contained in `c`. For a vowel set `v`, a word is incorrect precisely when all its letters belong to the consonant set `ALL ^ v`; therefore `count[ALL ^ v]` counts every and only incorrect word. Subtracting from `n` gives the requested answer for that vowel set. The final loop visits all `2^24` sets once and XORs exactly their squared answers.

## Complexity

- Time: `O(24 * 2^24 + n)`
- Memory: `O(2^24)` integers, about 64 MiB

## Verification notes

The official sample is included as a smoke test. Independent structured checks cover eight disjoint three-letter groups and 24 single-letter words; their expected XORs follow from parity of the number of masks producing each count. These cases use every one of the 24 bits, so the full transform and complement lookup are exercised.
