#include <algorithm>
#include <cstdint>
#include <deque>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;

// CSES 2087: Houses and Schools
//
// Walking distances form alternating downhill and uphill runs: from a school
// (a valley) to the midpoint between two schools (a peak), then down to the
// next school.  We keep one DP for each kind of endpoint.  After prefix-sum
// expansion, both transitions are minimums of linear functions.  Negating the
// functions lets a monotone maximum hull answer every transition in O(1)
// amortized time, for O(K*N) overall.
using int64 = long long;
using int128 = __int128_t;

struct Line {
    int64 slope;
    int64 intercept;

    int128 value(int64 x) const {
        return static_cast<int128>(slope) * x + intercept;
    }
};

// Slopes are inserted in increasing order, and every sequence of query x
// values is also increasing.  Those two facts let us use a deque rather than
// a Li Chao tree or an ordered line container.
class MonotoneMaxHull {
    deque<Line> hull;

    static bool middle_is_redundant(
        const Line &first, const Line &middle, const Line &last
    ) {
        // Compare intersection positions by cross multiplication.  int128 is
        // essential: each product may exceed signed 64-bit range even though
        // every final walking cost fits in long long.
        return static_cast<int128>(first.intercept - middle.intercept) *
                   (last.slope - middle.slope) >=
               static_cast<int128>(middle.intercept - last.intercept) *
                   (middle.slope - first.slope);
    }

public:
    void add(int64 slope, int64 intercept) {
        Line line{slope, intercept};

        // Equal slopes are not expected because every house has at least one
        // child, but handling them makes the hull self-contained and safe.
        while (!hull.empty() && hull.back().slope == slope) {
            if (hull.back().intercept >= intercept) return;
            hull.pop_back();
        }

        // If the middle line stops being best before it starts being best,
        // no future increasing-x query can ever need it.
        while (hull.size() >= 2 &&
               middle_is_redundant(hull[hull.size() - 2], hull.back(), line)) {
            hull.pop_back();
        }
        hull.push_back(line);
    }

    int64 query(int64 x) {
        // Once the second line wins at the current x, it also wins over the
        // first line at every later x, so the first line can be discarded.
        while (hull.size() >= 2 && hull[0].value(x) <= hull[1].value(x)) {
            hull.pop_front();
        }
        return static_cast<int64>(hull.front().value(x));
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int house_count, school_count;
    cin >> house_count >> school_count;

    // children[i] is not needed after these three prefix sums are built.
    // weight[i] = sum(c[1..i])
    // left_moment[i] = sum(j*c[j])
    // right_moment[i] = sum((N-j+1)*c[j])
    vector<int64> weight(house_count + 1, 0);
    vector<int64> left_moment(house_count + 1, 0);
    vector<int64> right_moment(house_count + 1, 0);
    for (int house = 1; house <= house_count; ++house) {
        int64 children;
        cin >> children;
        weight[house] = weight[house - 1] + children;
        left_moment[house] =
            left_moment[house - 1] + children * house;
        right_moment[house] = right_moment[house - 1] +
                              children * (house_count - house + 1LL);
    }

    // valley[i] is the best cost for a distance profile ending at a school at
    // i.  peak[i] ends at a boundary where distances have been increasing.
    // Only the previous school layer is required, so memory stays O(N).
    const int64 INF = numeric_limits<int64>::max() / 4;
    vector<int64> previous_peak(house_count + 1, INF);
    vector<int64> current_peak(house_count + 1, INF);
    vector<int64> valley(house_count + 1, INF);
    previous_peak[0] = 0;

    for (int schools = 1; schools <= school_count; ++schools) {
        MonotoneMaxHull peak_to_valley;
        MonotoneMaxHull valley_to_peak;

        // The empty prefix is the only valid zero-school starting state.
        peak_to_valley.add(0, 0);
        fill(current_peak.begin(), current_peak.end(), INF);

        for (int house = 1; house <= house_count; ++house) {
            // Choose the previous peak j and descend from j+1 to a school at
            // this house.  The line slopes are prefix child counts, while the
            // x coordinates (house-1-N) increase by one each iteration.
            const int64 best_peak_line =
                peak_to_valley.query(house - 1LL - house_count);
            valley[house] =
                -best_peak_line + right_moment[house - 1] -
                (house_count - house + 1LL) * weight[house - 1];

            // This valley can begin an increasing-distance run.  Its slope is
            // the house index, so insertion order is strictly increasing.
            valley_to_peak.add(
                house,
                -valley[house] + left_moment[house] -
                    house * weight[house]
            );

            // End the increasing run at this house.  Query x is the prefix
            // child count, which strictly increases because c[i] >= 1.
            current_peak[house] =
                -valley_to_peak.query(weight[house]) + left_moment[house];

            // States from the previous school layer become candidates for the
            // next valley.  Impossible states have a huge negative intercept
            // and therefore cannot win a maximum query.
            peak_to_valley.add(
                weight[house],
                -previous_peak[house] + right_moment[house]
            );
        }

        previous_peak.swap(current_peak);
    }

    cout << previous_peak[house_count] << '\n';
    return 0;
}
