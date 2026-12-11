#include <algorithm>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>

using namespace std;

using int64 = long long;

// A state remembers both the best penalized score and how many nonempty
// segments produced it.  The pair's normal lexicographic comparison is exactly
// what we need: maximize score first, then maximize segment count on a tie.
using State = pair<int64, int>;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, segment_limit;
    cin >> n >> segment_limit;

    vector<int64> satisfaction(n);
    int64 positive_sum = 0;
    for (int64 &value : satisfaction) {
        cin >> value;
        positive_sum += max<int64>(0, value);
    }

    // For a chosen penalty lambda, solve the unrestricted problem in O(N):
    // opening each nonempty segment subtracts lambda from its score.
    auto solve_with_penalty = [&](int64 lambda) -> State {
        // outside: the current plate is not eaten.
        // inside:  the current plate is the last plate of an open segment.
        State outside = {0, 0};

        // This value is far below any legal score (whose magnitude is at most
        // 3e14), yet it leaves ample room before signed 64-bit underflow.
        const int64 negative_infinity = numeric_limits<int64>::lowest() / 4;
        State inside = {negative_infinity, 0};

        for (int64 value : satisfaction) {
            const State previous_outside = outside;
            const State previous_inside = inside;

            // Skip this plate.  A previously open segment may end immediately
            // before it, or we may already have been outside a segment.
            outside = max(previous_outside, previous_inside);

            // Eat this plate either by starting a new segment (and paying the
            // penalty once) or by extending the currently open segment.
            const State start_new = {
                previous_outside.first + value - lambda,
                previous_outside.second + 1,
            };
            const State continue_open = {
                previous_inside.first + value,
                previous_inside.second,
            };
            inside = max(start_new, continue_open);
        }

        return max(outside, inside);
    };

    // If even a zero penalty uses fewer than K nonempty segments, the best
    // answer already uses fewer segments; the remaining people take empty
    // segments, which the statement allows.
    if (solve_with_penalty(0).second < segment_limit) {
        cout << solve_with_penalty(0).first << '\n';
        return 0;
    }

    // Scores are integral, so the useful slope/penalty is integral too.  A
    // penalty larger than every positive value combined cannot make opening a
    // segment worthwhile, giving us a guaranteed false upper boundary.
    int64 low = 0;
    int64 high = positive_sum + 1;

    // Find the largest lambda whose best penalized solution still uses at
    // least K segments.  Tie-breaking toward more segments makes this
    // predicate monotone at exact breakpoints.
    while (low < high) {
        const int64 middle = low + (high - low + 1) / 2;
        if (solve_with_penalty(middle).second >= segment_limit) {
            low = middle;
        } else {
            high = middle - 1;
        }
    }

    // The DP score subtracted lambda once per chosen segment.  Adding lambda*K
    // evaluates the concave at-most-K objective at K.  This remains valid when
    // several segment counts lie on the same supporting line.
    const State best = solve_with_penalty(low);
    cout << best.first + low * segment_limit << '\n';
}
