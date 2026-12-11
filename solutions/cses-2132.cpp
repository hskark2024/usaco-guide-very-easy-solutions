#include <iostream>
#include <queue>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int n;
	cin >> n;

	// The heap stores the breakpoints of the convex prefix-cost function.
	// A max-heap is useful because only the rightmost (largest) breakpoint can
	// violate monotonicity when the next original value is processed.
	priority_queue<long long> breakpoints;
	long long minimum_moves = 0;

	for (int index = 0; index < n; ++index) {
		long long value;
		cin >> value;

		// |chosen - value| introduces a new breakpoint at `value`.
		breakpoints.push(value);

		// If an older breakpoint lies to the right of the new value, the
		// nondecreasing constraint forces that descending pair to be flattened.
		// Moving the breakpoint from `largest` down to `value` costs exactly
		// `largest - value`.  The second copy represents the new breakpoint that
		// remains after the slope-trick transition.
		if (breakpoints.top() > value) {
			minimum_moves += breakpoints.top() - value;
			breakpoints.pop();
			breakpoints.push(value);
		}
	}

	cout << minimum_moves << '\n';
}
