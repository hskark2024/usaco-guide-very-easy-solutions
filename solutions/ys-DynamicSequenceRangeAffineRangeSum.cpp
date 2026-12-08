#include <cstdint>
#include <iostream>
#include <vector>

using namespace std;

// Library Checker - Dynamic Sequence Range Affine Range Sum
//
// This implicit treap supports structural edits and lazy range operations.
// Integer child indices are used instead of pointers so growing the vector can
// never invalidate links between nodes.
constexpr int MODULO = 998244353;

struct Node {
    int left = 0;
    int right = 0;
    uint64_t priority = 0;
    int value = 0;
    int sum = 0;
    int size = 1;

    // Pending affine function f(x) = multiply*x + add.
    int multiply = 1;
    int add = 0;
    bool reversed = false;
};

vector<Node> nodes(1);  // node 0 is a permanent empty subtree

int subtree_size(int node) {
    return node == 0 ? 0 : nodes[node].size;
}

int subtree_sum(int node) {
    return node == 0 ? 0 : nodes[node].sum;
}

void recalculate(int node) {
    if (node == 0) {
        return;
    }
    nodes[node].size = 1 + subtree_size(nodes[node].left)
                         + subtree_size(nodes[node].right);
    nodes[node].sum = static_cast<int>((
        static_cast<int64_t>(subtree_sum(nodes[node].left))
        + nodes[node].value
        + subtree_sum(nodes[node].right)
    ) % MODULO);
}

// Apply g(x)=b*x+c to every value represented by node.  If the node already
// owes its children f(x)=m*x+a, the combined pending function is g(f(x)).
void apply_affine(int node, int b, int c) {
    if (node == 0) {
        return;
    }
    Node& current = nodes[node];
    current.value = static_cast<int>(
        (static_cast<int64_t>(b) * current.value + c) % MODULO
    );
    current.sum = static_cast<int>((
        static_cast<int64_t>(b) * current.sum
        + static_cast<int64_t>(c) * current.size
    ) % MODULO);
    current.multiply = static_cast<int>(
        static_cast<int64_t>(b) * current.multiply % MODULO
    );
    current.add = static_cast<int>(
        (static_cast<int64_t>(b) * current.add + c) % MODULO
    );
}

void apply_reverse(int node) {
    if (node == 0) {
        return;
    }
    swap(nodes[node].left, nodes[node].right);
    nodes[node].reversed = !nodes[node].reversed;
}

void push(int node) {
    if (node == 0) {
        return;
    }
    Node& current = nodes[node];

    if (current.reversed) {
        apply_reverse(current.left);
        apply_reverse(current.right);
        current.reversed = false;
    }
    if (current.multiply != 1 || current.add != 0) {
        apply_affine(current.left, current.multiply, current.add);
        apply_affine(current.right, current.multiply, current.add);
        current.multiply = 1;
        current.add = 0;
    }
}

// Split by element count: first receives exactly prefix_size elements.
void split(int root, int prefix_size, int& first, int& second) {
    if (root == 0) {
        first = second = 0;
        return;
    }
    push(root);

    if (subtree_size(nodes[root].left) >= prefix_size) {
        split(nodes[root].left, prefix_size, first, nodes[root].left);
        second = root;
        recalculate(second);
    } else {
        split(
            nodes[root].right,
            prefix_size - subtree_size(nodes[root].left) - 1,
            nodes[root].right,
            second
        );
        first = root;
        recalculate(first);
    }
}

int merge(int first, int second) {
    if (first == 0) {
        return second;
    }
    if (second == 0) {
        return first;
    }

    if (nodes[first].priority > nodes[second].priority) {
        push(first);
        nodes[first].right = merge(nodes[first].right, second);
        recalculate(first);
        return first;
    }

    push(second);
    nodes[second].left = merge(first, nodes[second].left);
    recalculate(second);
    return second;
}

uint64_t next_random() {
    static uint64_t state = 0x243f6a8885a308d3ULL;
    state += 0x9e3779b97f4a7c15ULL;
    uint64_t value = state;
    value = (value ^ (value >> 30)) * 0xbf58476d1ce4e5b9ULL;
    value = (value ^ (value >> 27)) * 0x94d049bb133111ebULL;
    return value ^ (value >> 31);
}

int make_node(int value) {
    Node node;
    node.priority = next_random();
    node.value = node.sum = value;
    nodes.push_back(node);
    return static_cast<int>(nodes.size()) - 1;
}

// Isolate half-open range [left,right) into middle.  Keeping this repeated
// three-way split pattern explicit makes each query type easy to audit.
void isolate_range(int root, int left, int right,
                   int& before, int& middle, int& after) {
    int through_middle;
    split(root, right, through_middle, after);
    split(through_middle, left, before, middle);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int initial_size, query_count;
    cin >> initial_size >> query_count;
    nodes.reserve(static_cast<size_t>(initial_size) + query_count + 1);

    int root = 0;
    for (int index = 0; index < initial_size; ++index) {
        int value;
        cin >> value;
        root = merge(root, make_node(value));
    }

    while (query_count--) {
        int type;
        cin >> type;

        if (type == 0) {
            int index, value;
            cin >> index >> value;
            int before, after;
            split(root, index, before, after);
            root = merge(merge(before, make_node(value)), after);
        } else if (type == 1) {
            int index;
            cin >> index;
            int before, removed_and_after, removed, after;
            split(root, index, before, removed_and_after);
            split(removed_and_after, 1, removed, after);
            // The removed node is intentionally not recycled.  At most Q
            // insertions occur, so the reserved node pool stays within O(N+Q).
            root = merge(before, after);
        } else {
            int left, right;
            cin >> left >> right;
            int before, middle, after;
            isolate_range(root, left, right, before, middle, after);

            if (type == 2) {
                apply_reverse(middle);
            } else if (type == 3) {
                int multiply, add;
                cin >> multiply >> add;
                apply_affine(middle, multiply, add);
            } else {
                cout << subtree_sum(middle) << '\n';
            }

            root = merge(merge(before, middle), after);
        }
    }
}
