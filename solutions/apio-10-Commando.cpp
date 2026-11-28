#include <cstdint>
#include <deque>
#include <iostream>
using namespace std;

// APIO 2010: Commando
//
// Let prefix[i] be the total size of the first i units.  If the final group
// begins after j, expanding its quadratic score gives
//
// dp[i] = A*P_i^2 + B*P_i + C
//       + max_j((-2*A*P_j) * P_i
//               + dp[j] + A*P_j^2 - B*P_j).
//
// Unit sizes are positive and A is negative.  Thus prefix sums, line slopes,
// and query coordinates all increase, enabling a linear deque hull.
using int64 = long long;

struct Line {
    int64 slope;
    int64 intercept;

    __int128 value(int64 x) const {
        return static_cast<__int128>(slope) * x + intercept;
    }
};

class MonotoneMaxHull {
    deque<Line> hull;

    static bool middle_is_redundant(
        const Line &first, const Line &middle, const Line &last
    ) {
        // Compare intersection positions by cross multiplication.  This is
        // exact even when the intersections are fractional or negative.
        return static_cast<__int128>(first.intercept - middle.intercept) *
                   (last.slope - middle.slope) >=
               static_cast<__int128>(middle.intercept - last.intercept) *
                   (middle.slope - first.slope);
    }

public:
    void add(Line line) {
        while (!hull.empty() && hull.back().slope == line.slope) {
            if (hull.back().intercept >= line.intercept) return;
            hull.pop_back();
        }
        while (hull.size() >= 2 &&
               middle_is_redundant(hull[hull.size() - 2], hull.back(), line)) {
            hull.pop_back();
        }
        hull.push_back(line);
    }

    int64 query(int64 x) {
        while (hull.size() >= 2 && hull[0].value(x) <= hull[1].value(x)) {
            hull.pop_front();
        }
        return static_cast<int64>(hull.front().value(x));
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int unit_count;
    int64 quadratic, linear, constant;
    cin >> unit_count >> quadratic >> linear >> constant;

    MonotoneMaxHull hull;
    hull.add({0, 0});  // j = 0: empty prefix with dp[0] = 0.

    int64 prefix = 0;
    int64 best = 0;
    for (int index = 1; index <= unit_count; ++index) {
        int64 size;
        cin >> size;
        prefix += size;

        const __int128 base =
            static_cast<__int128>(quadratic) * prefix * prefix
            + static_cast<__int128>(linear) * prefix + constant;
        best = static_cast<int64>(base + hull.query(prefix));

        const int64 slope = static_cast<int64>(
            -static_cast<__int128>(2) * quadratic * prefix
        );
        const int64 intercept = static_cast<int64>(
            static_cast<__int128>(best)
            + static_cast<__int128>(quadratic) * prefix * prefix
            - static_cast<__int128>(linear) * prefix
        );
        hull.add({slope, intercept});
    }

    cout << best << '\n';
    return 0;
}
