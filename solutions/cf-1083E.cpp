#include <algorithm>
#include <cstdint>
#include <deque>
#include <iostream>
#include <vector>
using namespace std;

// Codeforces 1083E: The Fair Nut and Rectangles
//
// After sorting rectangles by x, let dp[i] be the best profit of a chain
// ending at rectangle i.  The transition is
//
// dp[i] = x[i] * y[i] - cost[i]
//         + max(0, dp[j] - x[j] * y[i]).
//
// The maximized term is a line evaluated at -y[i]: slope x[j], intercept
// dp[j].  The statement's non-containment guarantee makes x increase while y
// decreases, so both inserted slopes and query coordinates increase.  A deque
// convex hull therefore handles every line once.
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
        // Slopes are strictly increasing.  "middle" is useless when the
        // first/middle intersection is not left of the middle/last one.
        return static_cast<__int128>(first.intercept - middle.intercept) *
                   (last.slope - middle.slope) >=
               static_cast<__int128>(middle.intercept - last.intercept) *
                   (middle.slope - first.slope);
    }

public:
    void add(Line line) {
        // Equal slopes can arise only outside the official distinct-x
        // promise, but keeping the larger intercept makes the helper robust.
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
        // Query x-coordinates are nondecreasing.  Once the second line wins,
        // the first line can never win a later query and may be discarded.
        while (hull.size() >= 2 && hull[0].value(x) <= hull[1].value(x)) {
            hull.pop_front();
        }
        return static_cast<int64>(hull.front().value(x));
    }
};

struct Rectangle {
    int64 x;
    int64 y;
    int64 cost;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int rectangle_count;
    cin >> rectangle_count;
    vector<Rectangle> rectangles(rectangle_count);
    for (Rectangle &rectangle : rectangles) {
        cin >> rectangle.x >> rectangle.y >> rectangle.cost;
    }
    sort(rectangles.begin(), rectangles.end(), [](const Rectangle &left,
                                                   const Rectangle &right) {
        if (left.x != right.x) return left.x < right.x;
        return left.y > right.y;
    });

    MonotoneMaxHull hull;
    hull.add({0, 0});  // Start a chain with no previous rectangle.

    int64 answer = 0;
    for (const Rectangle &rectangle : rectangles) {
        const int64 previous = hull.query(-rectangle.y);
        const int64 current = static_cast<int64>(
            static_cast<__int128>(rectangle.x) * rectangle.y
            - rectangle.cost + previous
        );
        answer = max(answer, current);
        hull.add({rectangle.x, current});
    }

    cout << answer << '\n';
    return 0;
}
