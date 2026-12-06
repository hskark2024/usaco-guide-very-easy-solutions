#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

using namespace std;

constexpr int INF = numeric_limits<int>::max() / 4;

struct Node {
    int left_child = 0;
    int right_child = 0;
    int minimum = INF;
};

class PersistentMinimumTree {
  public:
    explicit PersistentMinimumTree(int size) : size_(size) {
        // There are at most N successful insertions and each creates at most
        // ceil(log2 N)+1 nodes. Reserving is important at N = 500,000.
        nodes_.reserve(static_cast<size_t>(size) * 21 + 1);
        nodes_.push_back(Node{});  // Null node: every untouched value is INF.
    }

    int set_value(int old_root, int position, int value) {
        return set_value(old_root, 1, size_, position, value);
    }

    int range_minimum(int root, int query_left, int query_right) const {
        return range_minimum(root, 1, size_, query_left, query_right);
    }

  private:
    int size_;
    vector<Node> nodes_;

    int clone_node(int old_node) {
        nodes_.push_back(nodes_[old_node]);
        return static_cast<int>(nodes_.size()) - 1;
    }

    int node_minimum(int node) const {
        return node == 0 ? INF : nodes_[node].minimum;
    }

    int set_value(int old_node, int left, int right, int position, int value) {
        const int new_node = clone_node(old_node);
        if (left == right) {
            nodes_[new_node].minimum = value;
            return new_node;
        }

        const int middle = (left + right) / 2;
        if (position <= middle) {
            nodes_[new_node].left_child =
                set_value(nodes_[old_node].left_child, left, middle, position,
                          value);
        } else {
            nodes_[new_node].right_child =
                set_value(nodes_[old_node].right_child, middle + 1, right,
                          position, value);
        }

        nodes_[new_node].minimum =
            min(node_minimum(nodes_[new_node].left_child),
                node_minimum(nodes_[new_node].right_child));
        return new_node;
    }

    int range_minimum(int node, int left, int right, int query_left,
                      int query_right) const {
        if (node == 0 || query_right < left || right < query_left) return INF;
        if (query_left <= left && right <= query_right) {
            return nodes_[node].minimum;
        }

        const int middle = (left + right) / 2;
        return min(range_minimum(nodes_[node].left_child, left, middle,
                                 query_left, query_right),
                   range_minimum(nodes_[node].right_child, middle + 1, right,
                                 query_left, query_right));
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int item_count, query_count;
    cin >> item_count >> query_count;

    vector<int> values(item_count + 1);
    vector<int> compressed;
    compressed.reserve(item_count);
    for (int index = 1; index <= item_count; ++index) {
        cin >> values[index];
        compressed.push_back(values[index]);
    }

    // Compression turns arbitrary values into compact last-occurrence keys.
    sort(compressed.begin(), compressed.end());
    compressed.erase(unique(compressed.begin(), compressed.end()),
                     compressed.end());
    vector<int> last_position(compressed.size(), 0);

    PersistentMinimumTree tree(item_count);
    vector<int> roots(item_count + 1, 0);

    for (int right = 1; right <= item_count; ++right) {
        const int value_id =
            lower_bound(compressed.begin(), compressed.end(), values[right]) -
            compressed.begin();
        const int previous = last_position[value_id];

        roots[right] = roots[right - 1];
        if (previous != 0) {
            // Store the adjacent equal pair at its earlier endpoint. Equal
            // pairs farther apart can never beat adjacent equal occurrences.
            roots[right] =
                tree.set_value(roots[right], previous, right - previous);
        }
        last_position[value_id] = right;
    }

    while (query_count--) {
        int left, right;
        cin >> left >> right;

        // Version right contains exactly the adjacent equal pairs whose later
        // endpoint is at most right. Requiring the earlier endpoint >= left
        // leaves exactly the pairs wholly inside [left, right].
        const int answer = tree.range_minimum(roots[right], left, right);
        cout << (answer == INF ? -1 : answer) << '\n';
    }
}
