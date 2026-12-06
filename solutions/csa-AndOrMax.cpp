#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

using namespace std;

// Every update has the form f(value) = (value & and_mask) | or_mask.
// UINT32_MAX is the identity AND mask and also lets this implementation
// safely handle every non-negative 32-bit value, not only the judge's bits.
constexpr uint32_t ALL_BITS = UINT32_MAX;

struct Node {
    uint32_t maximum = 0;
    uint32_t all_and = ALL_BITS;
    uint32_t all_or = 0;

    // Lazy function waiting to be sent to this node's children.
    uint32_t lazy_and = ALL_BITS;
    uint32_t lazy_or = 0;
};

class SegmentTree {
  public:
    explicit SegmentTree(const vector<uint32_t> &values)
        : size_(static_cast<int>(values.size())), tree_(4 * size_) {
        build(1, 0, size_ - 1, values);
    }

    void range_and(int query_left, int query_right, uint32_t mask) {
        update_and(1, 0, size_ - 1, query_left, query_right, mask);
    }

    void range_or(int query_left, int query_right, uint32_t mask) {
        update_or(1, 0, size_ - 1, query_left, query_right, mask);
    }

    uint32_t range_maximum(int query_left, int query_right) {
        return query_maximum(1, 0, size_ - 1, query_left, query_right);
    }

  private:
    int size_;
    vector<Node> tree_;

    void build(int node, int left, int right, const vector<uint32_t> &values) {
        if (left == right) {
            tree_[node].maximum = values[left];
            tree_[node].all_and = values[left];
            tree_[node].all_or = values[left];
            return;
        }

        const int middle = (left + right) / 2;
        build(node * 2, left, middle, values);
        build(node * 2 + 1, middle + 1, right, values);
        pull(node);
    }

    void pull(int node) {
        const Node &first = tree_[node * 2];
        const Node &second = tree_[node * 2 + 1];
        tree_[node].maximum = max(first.maximum, second.maximum);
        tree_[node].all_and = first.all_and & second.all_and;
        tree_[node].all_or = first.all_or | second.all_or;
    }

    void apply_function(int node, uint32_t and_mask, uint32_t or_mask) {
        Node &current = tree_[node];

        // The beats condition guarantees that every changed bit is uniform in
        // this interval. Therefore transforming the old maximum gives the new
        // maximum; no element can overtake it in an uncontrolled bit.
        current.maximum = (current.maximum & and_mask) | or_mask;
        current.all_and = (current.all_and & and_mask) | or_mask;
        current.all_or = (current.all_or & and_mask) | or_mask;

        // Compose the new function after the function already stored here:
        // new(old(v)) = (v & old_and & and_mask)
        //             | (old_or & and_mask) | or_mask.
        current.lazy_and &= and_mask;
        current.lazy_or = (current.lazy_or & and_mask) | or_mask;
    }

    void push(int node) {
        const uint32_t and_mask = tree_[node].lazy_and;
        const uint32_t or_mask = tree_[node].lazy_or;
        if (and_mask == ALL_BITS && or_mask == 0) return;

        apply_function(node * 2, and_mask, or_mask);
        apply_function(node * 2 + 1, and_mask, or_mask);
        tree_[node].lazy_and = ALL_BITS;
        tree_[node].lazy_or = 0;
    }

    void update_and(int node, int left, int right, int query_left,
                    int query_right, uint32_t mask) {
        if (query_right < left || right < query_left) return;

        // A zero bit in mask is dangerous only when some values have that bit
        // and others do not. If every affected bit is uniform, the whole node
        // can accept the AND operation without visiting its children.
        const uint32_t mixed_bits = tree_[node].all_or ^ tree_[node].all_and;
        if (query_left <= left && right <= query_right &&
            (mixed_bits & ~mask) == 0) {
            apply_function(node, mask, 0);
            return;
        }

        push(node);
        const int middle = (left + right) / 2;
        update_and(node * 2, left, middle, query_left, query_right, mask);
        update_and(node * 2 + 1, middle + 1, right, query_left, query_right,
                   mask);
        pull(node);
    }

    void update_or(int node, int left, int right, int query_left,
                   int query_right, uint32_t mask) {
        if (query_right < left || right < query_left) return;

        // A one bit in mask is safe at this node when that bit is already
        // uniform throughout the interval. Otherwise we descend until this
        // condition becomes true.
        const uint32_t mixed_bits = tree_[node].all_or ^ tree_[node].all_and;
        if (query_left <= left && right <= query_right &&
            (mixed_bits & mask) == 0) {
            apply_function(node, ALL_BITS, mask);
            return;
        }

        push(node);
        const int middle = (left + right) / 2;
        update_or(node * 2, left, middle, query_left, query_right, mask);
        update_or(node * 2 + 1, middle + 1, right, query_left, query_right,
                  mask);
        pull(node);
    }

    uint32_t query_maximum(int node, int left, int right, int query_left,
                           int query_right) {
        if (query_left <= left && right <= query_right) {
            return tree_[node].maximum;
        }

        push(node);
        const int middle = (left + right) / 2;
        uint32_t answer = 0;
        if (query_left <= middle) {
            answer = query_maximum(node * 2, left, middle, query_left,
                                   query_right);
        }
        if (query_right > middle) {
            answer = max(answer,
                         query_maximum(node * 2 + 1, middle + 1, right,
                                       query_left, query_right));
        }
        return answer;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int item_count, query_count;
    cin >> item_count >> query_count;

    vector<uint32_t> values(item_count);
    for (uint32_t &value : values) cin >> value;

    SegmentTree segment_tree(values);
    while (query_count--) {
        int type, left, right;
        cin >> type >> left >> right;
        --left;
        --right;

        if (type == 1) {
            uint32_t mask;
            cin >> mask;
            segment_tree.range_and(left, right, mask);
        } else if (type == 2) {
            uint32_t mask;
            cin >> mask;
            segment_tree.range_or(left, right, mask);
        } else {
            cout << segment_tree.range_maximum(left, right) << '\n';
        }
    }
}
