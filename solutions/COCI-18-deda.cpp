#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

using namespace std;

// COCI 2017/2018 Contest 1 - Deda
//
// Child i is represented by the station where that child left the train.
// Before Marica mentions child i, that station is infinity.  A grandfather
// query asks for the smallest index i >= B whose stored station is <= Y.
//
// A segment tree of range minimums lets us discard a whole interval whenever
// its minimum is too large.  Searching the left child first guarantees that
// the first leaf we find is the youngest valid child.

namespace {

class MinimumTree {
public:
    explicit MinimumTree(int item_count)
        : item_count_(item_count), minimum_(4 * item_count, INF) {}

    void set_value(int position, long long value) {
        set_value(1, 0, item_count_ - 1, position, value);
    }

    int first_at_most(int first_position, long long limit) const {
        return first_at_most(1, 0, item_count_ - 1, first_position, limit);
    }

private:
    static constexpr long long INF = numeric_limits<long long>::max() / 4;

    int item_count_;
    vector<long long> minimum_;

    void set_value(
        int node,
        int left,
        int right,
        int position,
        long long value
    ) {
        if (left == right) {
            minimum_[node] = value;
            return;
        }

        const int middle = left + (right - left) / 2;
        if (position <= middle) {
            set_value(2 * node, left, middle, position, value);
        } else {
            set_value(2 * node + 1, middle + 1, right, position, value);
        }

        // The parent needs only the smallest station in its interval.
        minimum_[node] = min(minimum_[2 * node], minimum_[2 * node + 1]);
    }

    int first_at_most(
        int node,
        int left,
        int right,
        int first_position,
        long long limit
    ) const {
        // The interval is either before the requested suffix or contains no
        // station small enough.  In both cases it cannot hold the answer.
        if (right < first_position || minimum_[node] > limit) {
            return -1;
        }

        if (left == right) {
            return left;
        }

        const int middle = left + (right - left) / 2;

        // Always search younger children first.  If one works, it is the
        // smallest possible index and therefore the required answer.
        const int from_left = first_at_most(
            2 * node,
            left,
            middle,
            first_position,
            limit
        );
        if (from_left != -1) {
            return from_left;
        }

        return first_at_most(
            2 * node + 1,
            middle + 1,
            right,
            first_position,
            limit
        );
    }
};

}  // namespace

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int child_count, operation_count;
    cin >> child_count >> operation_count;

    MinimumTree tree(child_count);

    while (operation_count--) {
        char type;
        long long value;
        int child;
        cin >> type >> value >> child;
        --child;  // Convert the child's one-based number to an array index.

        if (type == 'M') {
            // This child is mentioned exactly once by the problem statement.
            tree.set_value(child, value);
        } else {
            // For D Y B, value is Y and child is B after zero-based conversion.
            const int answer = tree.first_at_most(child, value);
            cout << (answer == -1 ? -1 : answer + 1) << '\n';
        }
    }

    return 0;
}
