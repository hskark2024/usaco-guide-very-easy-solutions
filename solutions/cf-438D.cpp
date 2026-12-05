#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

// Codeforces 438D - The Child and Sequence
//
// Each segment-tree node stores two facts:
//   1. the sum, for range-sum queries;
//   2. the maximum, for pruning range-modulo updates.
//
// If a node's maximum is smaller than x, every value in that node is already
// unchanged by "value %= x", so the recursion stops immediately.  Whenever a
// value does change, modulo cuts it by at least half.  This gives the update
// sequence an efficient amortized running time even though one update can
// occasionally visit many leaves.

namespace {

struct Node {
    long long sum = 0;
    long long maximum = 0;
};

class SequenceTree {
public:
    explicit SequenceTree(const vector<long long> &values)
        : item_count_(static_cast<int>(values.size())),
          tree_(4 * values.size()) {
        build(1, 0, item_count_ - 1, values);
    }

    long long range_sum(int query_left, int query_right) const {
        return range_sum(1, 0, item_count_ - 1, query_left, query_right);
    }

    void range_modulo(int query_left, int query_right, long long modulus) {
        range_modulo(
            1,
            0,
            item_count_ - 1,
            query_left,
            query_right,
            modulus
        );
    }

    void set_value(int position, long long value) {
        set_value(1, 0, item_count_ - 1, position, value);
    }

private:
    int item_count_;
    vector<Node> tree_;

    static Node merge_nodes(const Node &left, const Node &right) {
        return {left.sum + right.sum, max(left.maximum, right.maximum)};
    }

    void pull(int node) {
        tree_[node] = merge_nodes(tree_[2 * node], tree_[2 * node + 1]);
    }

    void build(
        int node,
        int left,
        int right,
        const vector<long long> &values
    ) {
        if (left == right) {
            tree_[node] = {values[left], values[left]};
            return;
        }
        const int middle = left + (right - left) / 2;
        build(2 * node, left, middle, values);
        build(2 * node + 1, middle + 1, right, values);
        pull(node);
    }

    long long range_sum(
        int node,
        int left,
        int right,
        int query_left,
        int query_right
    ) const {
        if (query_right < left || right < query_left) {
            return 0;
        }
        if (query_left <= left && right <= query_right) {
            return tree_[node].sum;
        }
        const int middle = left + (right - left) / 2;
        return range_sum(2 * node, left, middle, query_left, query_right)
            + range_sum(
                2 * node + 1,
                middle + 1,
                right,
                query_left,
                query_right
            );
    }

    void range_modulo(
        int node,
        int left,
        int right,
        int query_left,
        int query_right,
        long long modulus
    ) {
        // The maximum test is the crucial optimization.  It proves that no
        // value in this interval can change, so there is no need to descend.
        if (
            query_right < left || right < query_left
            || tree_[node].maximum < modulus
        ) {
            return;
        }

        if (left == right) {
            tree_[node].sum %= modulus;
            tree_[node].maximum = tree_[node].sum;
            return;
        }

        const int middle = left + (right - left) / 2;
        range_modulo(
            2 * node,
            left,
            middle,
            query_left,
            query_right,
            modulus
        );
        range_modulo(
            2 * node + 1,
            middle + 1,
            right,
            query_left,
            query_right,
            modulus
        );
        pull(node);
    }

    void set_value(
        int node,
        int left,
        int right,
        int position,
        long long value
    ) {
        if (left == right) {
            tree_[node] = {value, value};
            return;
        }
        const int middle = left + (right - left) / 2;
        if (position <= middle) {
            set_value(2 * node, left, middle, position, value);
        } else {
            set_value(2 * node + 1, middle + 1, right, position, value);
        }
        pull(node);
    }
};

}  // namespace

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int item_count, operation_count;
    cin >> item_count >> operation_count;

    vector<long long> values(item_count);
    for (long long &value : values) {
        cin >> value;
    }

    SequenceTree tree(values);

    while (operation_count--) {
        int type;
        cin >> type;
        if (type == 1) {
            int left, right;
            cin >> left >> right;
            cout << tree.range_sum(left - 1, right - 1) << '\n';
        } else if (type == 2) {
            int left, right;
            long long modulus;
            cin >> left >> right >> modulus;
            tree.range_modulo(left - 1, right - 1, modulus);
        } else {
            int position;
            long long value;
            cin >> position >> value;
            tree.set_value(position - 1, value);
        }
    }

    return 0;
}
