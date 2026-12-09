#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

// CSES 2073 - Substring Reversals
//
// The string is stored as the in-order traversal of an implicit treap.  A
// node's position is therefore determined by its left-subtree size instead of
// by an explicit key.  Splitting twice isolates any contiguous substring.
struct Node {
    char character;
    uint64_t priority;
    int size = 1;
    bool reverse_pending = false;
    Node* left = nullptr;
    Node* right = nullptr;

    Node(char character_, uint64_t priority_)
        : character(character_), priority(priority_) {}
};

int subtree_size(const Node* node) {
    return node == nullptr ? 0 : node->size;
}

void recalculate(Node* node) {
    if (node != nullptr) {
        node->size = 1 + subtree_size(node->left) + subtree_size(node->right);
    }
}

// Mark a whole subtree as reversed in O(1).  Swapping the children changes the
// order of the two large pieces immediately.  The flag remembers that each
// child must also be reversed when we later descend into it.
void apply_reverse(Node* node) {
    if (node == nullptr) {
        return;
    }
    swap(node->left, node->right);
    node->reverse_pending = !node->reverse_pending;
}

// Push lazy information before inspecting children.  This is essential in
// split: without it, the stored left subtree might represent the logical right
// side after an earlier reversal.
void push(Node* node) {
    if (node == nullptr || !node->reverse_pending) {
        return;
    }
    apply_reverse(node->left);
    apply_reverse(node->right);
    node->reverse_pending = false;
}

// Put the first prefix_size characters in first and the rest in second.
// Random priorities keep the expected recursion depth logarithmic.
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

// Join two sequences while preserving every item of first before every item
// of second.  The priority heap property chooses the resulting root.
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
    // SplitMix64 gives reproducible, well-mixed priorities for local tests.
    static uint64_t state = 0x243f6a8885a308d3ULL;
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
    string text;
    cin >> length >> operation_count >> text;

    Node* root = nullptr;
    for (const char character : text) {
        root = merge(root, new Node(character, next_random()));
    }

    while (operation_count--) {
        int left, right;
        cin >> left >> right;

        // CSES positions are one-based and inclusive.  Two splits create
        // [before left] [left through right] [after right].
        Node* through_right;
        Node* after_right;
        split(root, right, through_right, after_right);

        Node* before_left;
        Node* middle;
        split(through_right, left - 1, before_left, middle);

        // Reversing the isolated range is only a lazy flag plus one child swap.
        apply_reverse(middle);
        root = merge(merge(before_left, middle), after_right);
    }

    // Iterative in-order traversal avoids relying on process-stack space for
    // output.  push() makes every visited child order match the logical string.
    string answer;
    answer.reserve(length);
    vector<Node*> stack;
    Node* current = root;
    while (current != nullptr || !stack.empty()) {
        while (current != nullptr) {
            push(current);
            stack.push_back(current);
            current = current->left;
        }
        current = stack.back();
        stack.pop_back();
        answer.push_back(current->character);
        current = current->right;
    }

    cout << answer << '\n';
}
