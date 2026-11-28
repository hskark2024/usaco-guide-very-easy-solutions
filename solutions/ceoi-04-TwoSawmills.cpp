#include <algorithm>
#include <cstdint>
#include <deque>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;

// CEOI 2004: Two Sawmills
//
// W[i] is the total weight of trees 1..i and D[i] is the downhill distance
// from tree 1 to tree i.  If new sawmills are placed at trees a < b, the
// transport cost is
//
// T - W[a]*(D[b]-D[a]) - W[b]*(D[n+1]-D[b]),
//
// where T is the cost of sending everything to the original bottom sawmill.
// For each b, the part depending on a is a line.  We negate it so a maximum
// hull can answer the required minimum.  Positive weights and distances make
// both slopes and queries strictly increase.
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

    int tree_count;
    cin >> tree_count;

    vector<int64> prefix_weight(tree_count + 1, 0);
    vector<int64> position(tree_count + 2, 0);
    int64 base_cost = 0;

    for (int tree = 1; tree <= tree_count; ++tree) {
        int64 weight, distance_to_next;
        cin >> weight >> distance_to_next;
        prefix_weight[tree] = prefix_weight[tree - 1] + weight;
        position[tree + 1] = position[tree] + distance_to_next;

        // Every kilogram in the prefix crosses this downhill road segment if
        // no new sawmill is built above it.
        base_cost += prefix_weight[tree] * distance_to_next;
    }

    MonotoneMaxHull hull;
    int64 answer = numeric_limits<int64>::max();

    for (int second = 1; second <= tree_count; ++second) {
        if (second > 1) {
            const int64 best_negated_first_part = hull.query(position[second]);
            const int64 cost = static_cast<int64>(
                -static_cast<__int128>(best_negated_first_part)
                - static_cast<__int128>(prefix_weight[second]) *
                      position[tree_count + 1]
                + static_cast<__int128>(prefix_weight[second]) *
                      position[second]
            );
            answer = min(answer, cost);
        }

        // Negate T + W[a]*D[a] - W[a]*x so the minimum becomes a maximum.
        hull.add({
            prefix_weight[second],
            static_cast<int64>(
                -static_cast<__int128>(base_cost)
                - static_cast<__int128>(prefix_weight[second]) * position[second]
            )
        });
    }

    cout << answer << '\n';
    return 0;
}
