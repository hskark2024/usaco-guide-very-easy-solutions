# Buy Low Sell High

- **USACO Guide ID:** `cf-866D` (the Guide currently uses this ID)
- **Canonical Codeforces problem:** `865D`
- **Source:** Codeforces
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [Codeforces — Buy Low Sell High](https://codeforces.com/problemset/problem/865/D)
- **Solution:** [C++](../../solutions/cf-866D.cpp)

## Paraphrased problem

Stock prices for the next `n` days are known. Each day permits at most one action: buy one share, sell one owned share, or do nothing. Start and finish with no shares, never sell without owning one, and maximize final profit.

## Visualization

Think of a min-heap as a tray of possible earlier purchase prices. On a day priced `p`, match `p` with the cheapest tray value `q`. The gain is `p-q`. Then put `p` back on the tray as a refund coupon: a later, better sale at `r` can replace today's sale because `(p-q)+(r-p)=r-q`.

```mermaid
flowchart LR
    A[Today's price p] --> B[Add p as a candidate]
    B --> C[Remove cheapest q]
    C --> D[Add profit p - q]
    D --> E[Reinsert p as undo candidate]
    E --> F[Next day]
```

For `5, 4, 7, 9`, the heap can earn `7-4`, then revise/extend choices so the final legal profit is `7`.

## Approach

For every price `p`:

1. Insert `p` into a min-heap.
2. Remove the minimum value `q` and add `p-q` to the answer.
3. Insert `p` again so a future transaction can undo or extend today's pairing.

The first insertion also models doing nothing as buying and selling at the same price, so `q <= p` and the added amount is never negative.

### Complexity

- Time: `O(n log n)`
- Extra space: `O(n)`

## Why it is correct

After each day, heap entries encode the buy endpoints available to an optimal set of completed or provisional transactions. Pairing today's price with the cheapest endpoint is safe by exchange: if an optimal plan sells today using a more expensive earlier buy while the cheaper one is used later, swapping those buys cannot reduce either sale's feasibility and cannot reduce profit.

Reinserting today's price preserves every future alternative. If the pair `q -> p` is later replaced by `q -> r`, selecting the stored `p` at `r` adds `r-p`, so the two gains telescope to `r-q`. The extra ordinary copy of `p` permits an independent buy today. Thus the heap transition keeps an optimal representation for every prefix. At the end, all recorded gain corresponds to legal buy-before-sell pairs, so the accumulated value is the maximum profit.

## Verification notes

- Checks both official examples (`20` and `41`).
- Compares hundreds of short random price sequences against an exact DP indexed by shares held.
- Covers decreasing prices, equal prices, alternating valleys and peaks, and several simultaneous holdings.
- Runs the maximum `n=300,000` strictly increasing case and checks its 64-bit profit.
