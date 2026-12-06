#include <iostream>
#include <vector>

using namespace std;
using int64 = long long;

struct Node {
    int left_child = 0;
    int right_child = 0;
    int64 sum = 0;
};

class PersistentSegmentTree {
  public:
    explicit PersistentSegmentTree(const vector<int64> &values)
        : size_(static_cast<int>(values.size())) {
        // The initial full tree uses fewer than 2N nodes. Every later update
        // adds only one root-to-leaf path.
        nodes_.reserve(2 * size_ + 4);
        nodes_.push_back(Node{});  // Index zero is an unused null node.
        initial_root_ = build(0, size_ - 1, values);
    }

    int initial_root() const { return initial_root_; }

    int assign(int root, int position, int64 value) {
        return assign(root, 0, size_ - 1, position, value);
    }

    int64 range_sum(int root, int query_left, int query_right) const {
        return range_sum(root, 0, size_ - 1, query_left, query_right);
    }

  private:
    int size_;
    int initial_root_ = 0;
    vector<Node> nodes_;

    int make_node(const Node &node) {
        nodes_.push_back(node);
        return static_cast<int>(nodes_.size()) - 1;
    }

    int build(int left, int right, const vector<int64> &values) {
        if (left == right) return make_node(Node{0, 0, values[left]});

        const int middle = (left + right) / 2;
        const int left_child = build(left, middle, values);
        const int right_child = build(middle + 1, right, values);
        return make_node(Node{left_child, right_child,
                              nodes_[left_child].sum +
                                  nodes_[right_child].sum});
    }

    int assign(int old_node, int left, int right, int position, int64 value) {
        if (left == right) {
            // Make a new leaf. The old leaf remains reachable from all older
            // versions, which is exactly what persistence requires.
            return make_node(Node{0, 0, value});
        }

        const int middle = (left + right) / 2;
        int left_child = nodes_[old_node].left_child;
        int right_child = nodes_[old_node].right_child;

        // Copy only the branch containing the updated position. The other
        // child is shared with the old version and must never be mutated.
        if (position <= middle) {
            left_child = assign(left_child, left, middle, position, value);
        } else {
            right_child =
                assign(right_child, middle + 1, right, position, value);
        }

        return make_node(Node{left_child, right_child,
                              nodes_[left_child].sum +
                                  nodes_[right_child].sum});
    }

    int64 range_sum(int node, int left, int right, int query_left,
                    int query_right) const {
        if (query_right < left || right < query_left) return 0;
        if (query_left <= left && right <= query_right) {
            return nodes_[node].sum;
        }

        const int middle = (left + right) / 2;
        return range_sum(nodes_[node].left_child, left, middle, query_left,
                         query_right) +
               range_sum(nodes_[node].right_child, middle + 1, right,
                         query_left, query_right);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int item_count, query_count;
    cin >> item_count >> query_count;

    vector<int64> values(item_count);
    for (int64 &value : values) cin >> value;

    PersistentSegmentTree tree(values);

    // roots[k] is the root of array k. Index zero is unused so the input's
    // one-based version numbers can be used directly.
    vector<int> roots(2, 0);
    roots[1] = tree.initial_root();

    while (query_count--) {
        int type, version;
        cin >> type >> version;

        if (type == 1) {
            int position;
            int64 value;
            cin >> position >> value;
            --position;

            // Updating an array replaces only that version's root. Copies
            // made earlier still point to their unchanged nodes.
            roots[version] = tree.assign(roots[version], position, value);
        } else if (type == 2) {
            int left, right;
            cin >> left >> right;
            --left;
            --right;
            cout << tree.range_sum(roots[version], left, right) << '\n';
        } else {
            // Copying a persistent array is just copying one root index.
            roots.push_back(roots[version]);
        }
    }
}
