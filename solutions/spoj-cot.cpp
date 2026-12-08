#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

using namespace std;

// SPOJ COT - Count on a tree
//
// root[v] stores the frequency table of compressed weights on the path
// root-node ... v.  The table is a persistent segment tree: adding v's weight
// copies only one node per tree level and shares every untouched subtree.
struct PersistentNode {
    int left = 0;
    int right = 0;
    int count = 0;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int node_count, query_count;
    cin >> node_count >> query_count;

    vector<int> weight(node_count + 1);
    vector<int> compressed_values;
    compressed_values.reserve(node_count);
    for (int node = 1; node <= node_count; ++node) {
        cin >> weight[node];
        compressed_values.push_back(weight[node]);
    }

    // Compression changes large or negative weights into the compact interval
    // [0, distinct_count).  We still keep compressed_values to translate the
    // kth index back to the original weight at the end of each query.
    sort(compressed_values.begin(), compressed_values.end());
    compressed_values.erase(
        unique(compressed_values.begin(), compressed_values.end()),
        compressed_values.end()
    );
    const int distinct_count = static_cast<int>(compressed_values.size());

    vector<vector<int>> graph(node_count + 1);
    for (int edge = 1; edge < node_count; ++edge) {
        int first, second;
        cin >> first >> second;
        graph[first].push_back(second);
        graph[second].push_back(first);
    }

    // LOG = 17 is not enough for exactly 100000 nodes because ancestors are
    // indexed from bit 0.  Compute the number of columns rather than relying
    // on a fragile hard-coded constant.
    int log = 1;
    while ((1 << log) <= node_count) {
        ++log;
    }

    vector<vector<int>> ancestor(log, vector<int>(node_count + 1, 0));
    vector<int> depth(node_count + 1, 0);
    vector<int> traversal_order;
    traversal_order.reserve(node_count);

    // An iterative DFS avoids depending on the process stack for a chain of
    // 100000 vertices.  A parent is assigned before its child is pushed, so
    // traversal_order always places parents before children.
    vector<int> stack = {1};
    ancestor[0][1] = 0;
    while (!stack.empty()) {
        const int node = stack.back();
        stack.pop_back();
        traversal_order.push_back(node);

        for (const int next : graph[node]) {
            if (next == ancestor[0][node]) {
                continue;
            }
            ancestor[0][next] = node;
            depth[next] = depth[node] + 1;
            stack.push_back(next);
        }
    }

    for (int bit = 1; bit < log; ++bit) {
        for (int node = 1; node <= node_count; ++node) {
            ancestor[bit][node] = ancestor[bit - 1][ancestor[bit - 1][node]];
        }
    }

    vector<PersistentNode> tree(1);  // index 0 is the all-zero null node
    tree.reserve(static_cast<size_t>(node_count) * (log + 1) + 1);

    // Add one compressed value to a previous version.  The lambda receives
    // itself explicitly so the recursive routine remains local to main.
    const auto add_value = [&](auto&& self, int previous, int low, int high,
                               int position) -> int {
        const int current = static_cast<int>(tree.size());
        tree.push_back(tree[previous]);
        ++tree[current].count;

        if (high - low == 1) {
            return current;
        }

        const int middle = low + (high - low) / 2;
        if (position < middle) {
            tree[current].left = self(
                self, tree[previous].left, low, middle, position
            );
        } else {
            tree[current].right = self(
                self, tree[previous].right, middle, high, position
            );
        }
        return current;
    };

    vector<int> root(node_count + 1, 0);
    for (const int node : traversal_order) {
        const int compressed_weight = static_cast<int>(lower_bound(
            compressed_values.begin(), compressed_values.end(), weight[node]
        ) - compressed_values.begin());
        root[node] = add_value(
            add_value, root[ancestor[0][node]], 0, distinct_count,
            compressed_weight
        );
    }

    const auto lowest_common_ancestor = [&](int first, int second) {
        if (depth[first] < depth[second]) {
            swap(first, second);
        }

        int difference = depth[first] - depth[second];
        for (int bit = 0; bit < log; ++bit) {
            if ((difference >> bit) & 1) {
                first = ancestor[bit][first];
            }
        }

        if (first == second) {
            return first;
        }

        for (int bit = log - 1; bit >= 0; --bit) {
            if (ancestor[bit][first] != ancestor[bit][second]) {
                first = ancestor[bit][first];
                second = ancestor[bit][second];
            }
        }
        return ancestor[0][first];
    };

    // Four versions describe the path multiset:
    //   prefix(u) + prefix(v) - prefix(lca) - prefix(parent(lca)).
    // Descend toward the child containing the kth remaining element.
    const auto kth_on_path = [&](int root_u, int root_v, int root_lca,
                                 int root_before_lca, int kth) {
        int low = 0;
        int high = distinct_count;
        while (high - low > 1) {
            const int left_count =
                tree[tree[root_u].left].count + tree[tree[root_v].left].count
                - tree[tree[root_lca].left].count
                - tree[tree[root_before_lca].left].count;

            const int middle = low + (high - low) / 2;
            if (kth <= left_count) {
                root_u = tree[root_u].left;
                root_v = tree[root_v].left;
                root_lca = tree[root_lca].left;
                root_before_lca = tree[root_before_lca].left;
                high = middle;
            } else {
                kth -= left_count;
                root_u = tree[root_u].right;
                root_v = tree[root_v].right;
                root_lca = tree[root_lca].right;
                root_before_lca = tree[root_before_lca].right;
                low = middle;
            }
        }
        return low;
    };

    while (query_count--) {
        int first, second, kth;
        cin >> first >> second >> kth;
        const int lca = lowest_common_ancestor(first, second);
        const int compressed_answer = kth_on_path(
            root[first], root[second], root[lca], root[ancestor[0][lca]], kth
        );
        cout << compressed_values[compressed_answer] << '\n';
    }
}
