# Algorithm derivation

1. Store candidate earlier buy prices in a min-heap.
2. On price `p`, insert `p`; this includes the harmless buy-and-sell-today choice.
3. Remove the smallest candidate `q` and add `p-q` to profit.
4. Insert `p` again as an undo endpoint.
5. If a later sale price is `r`, using that endpoint adds `r-p`; together the gain becomes `r-q`.
6. This exchange/undo rule keeps the best transaction set for every prefix.
