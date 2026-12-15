# Algorithm derivation

1. A three-character fragment `xyz` overlaps a following fragment when its suffix `yz` equals the following fragment's prefix.
2. Represent every two-character string as a vertex and fragment `xyz` as directed edge `xy -> yz`.
3. Using every fragment exactly once is now a directed Euler-trail problem.
4. Check that all degree differences are zero, or that exactly one start has `out-in=1` and one end has `in-out=1`.
5. Run iterative Hierholzer from the forced start, or any nonempty state for a circuit.
6. Require `n+1` states in the final route to reject disconnected edge groups.
7. Write both characters of the first state and the final character of each later state.
8. The `n` route edges become exactly the reconstructed string's `n` length-three windows.
