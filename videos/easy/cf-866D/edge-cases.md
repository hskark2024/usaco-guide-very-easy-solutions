# Edge-case checklist

- Strictly decreasing prices: profit is zero.
- Strictly increasing prices: buy early and sell late with the daily action limit.
- All prices equal.
- Repeated valleys and peaks.
- Several shares held simultaneously.
- A provisional sale that is replaced by a later, better sale.
- Maximum price `10^6`.
- Maximum `n=300,000`, requiring a 64-bit profit.
