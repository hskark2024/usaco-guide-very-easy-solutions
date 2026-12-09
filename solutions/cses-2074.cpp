#include <algorithm>
#include <cstdint>
#include <iostream>

using namespace std;

// CSES 2074 - Reversals and Sums
//
// This implicit treap represents an array in in-order sequence.  Besides its
// subtree size, each node stores the subtree sum, so an isolated interval can
// answer a sum query without visiting its individual values.
struct Node {
    long long value;
    long long sum;
    uint64_t priority;
    int size = 1;
    bool reverse_pending = false;
    Node* left = nullptr;
    Node* right = nullptr;

    Node(long long value_, uint64_t priority_)
        : value(value_), sum(value_), priority(priority_) {}
};

int subtree_size(const Node* node) {
    return node == nullptr ? 0 : node->size;
}

long long subtree_sum(const Node* node) {
    return node == nullptr ? 0LL : node->sum;
}

// Restore both aggregates whenever a child pointer changes.
void recalculate(Node* node) {
    if (node == nullptr) {
        return;
    }
    node->size = 1 + subtree_size(node->left) + subtree_size(node->right);
    node->sum = node->value + subtree_sum(node->left) + subtree_sum(node->right);
}

// Reversing a whole represented sequence swaps its ends.  We swap this root's
// children now and defer the same work inside them with a lazy flag.
void apply_reverse(Node* node) {
    if (node == nullptr) {
        return;
    }
    swap(node->left, node->right);
    node->reverse_pending = !node->reverse_pending;
}

void push(Node* node) {
    if (node == nullptr || !node->reverse_pending) {
        return;
    }
    apply_reverse(node->left);
    apply_reverse(node->right);
    node->reverse_pending = false;
}

// Split by position: first receives exactly prefix_size array elements.
void split(Node* root, int prefix_size, Node*& first, Node*& second) {
    if (root == nullptr) {
        first = second = nullptr;
        return;
    }

    push(root);
    const int left_size = subtree_size(root->left);
    if (prefix_size <= left_size) {
        split(root->left, prefix_size, first, root->left);
        second = root;
        recalculate(second);
    } else {
        split(root->right, prefix_size - left_size - 1, root->right, second);
        first = root;
        recalculate(first);
    }
}

// Merge two consecutive sequences.  Priorities maintain expected balance;
// in-order sequence order is never changed by this operation.
Node* merge(Node* first, Node* second) {
    if (first == nullptr) {
        return second;
    }
    if (second == nullptr) {
        return first;
    }

    if (first->priority > second->priority) {
        push(first);
        first->right = merge(first->right, second);
        recalculate(first);
        return first;
    }

    push(second);
    second->left = merge(first, second->left);
    recalculate(second);
    return second;
}

uint64_t next_random() {
    static uint64_t state = 0x13198a2e03707344ULL;
    state += 0x9e3779b97f4a7c15ULL;
    uint64_t value = state;
    value = (value ^ (value >> 30)) * 0xbf58476d1ce4e5b9ULL;
    value = (value ^ (value >> 27)) * 0x94d049bb133111ebULL;
    return value ^ (value >> 31);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int length, operation_count;
    cin >> length >> operation_count;

    Node* root = nullptr;
    for (int index = 0; index < length; ++index) {
        long long value;
        cin >> value;
        root = merge(root, new Node(value, next_random()));
    }

    while (operation_count--) {
        int type, left, right;
        cin >> type >> left >> right;

        // Isolate the inclusive interval [left,right] with two positional
        // splits.  Its root now carries the complete interval sum.
        Node* through_right;
        Node* after_right;
        split(root, right, through_right, after_right);

        Node* before_left;
        Node* middle;
        split(through_right, left - 1, before_left, middle);

        if (type == 1) {
            apply_reverse(middle);
        } else {
            // A maximum sum is 200000 * 1e9, so this must be 64-bit.
            cout << subtree_sum(middle) << '\n';
        }

        // Sum queries must also restore the treap; future positions refer to
        // the same complete sequence, not just the queried interval.
        root = merge(merge(before_left, middle), after_right);
    }
}
