#include <cstdint>
#include <iostream>
#include <string>

using namespace std;

// CSES 2072 - Cut and Paste
//
// An implicit treap is a randomized balanced tree whose in-order traversal is
// the current string.  We never store explicit position keys: the size of a
// left subtree tells us the position of its root character.
struct Node {
    char character;
    uint64_t priority;
    int size = 1;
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

// Split the first prefix_size characters into first; all remaining characters
// go into second.  Expected recursion depth is logarithmic because priorities
// are pseudorandom and form the treap's heap order.
void split(Node* root, int prefix_size, Node*& first, Node*& second) {
    if (root == nullptr) {
        first = second = nullptr;
        return;
    }

    if (subtree_size(root->left) >= prefix_size) {
        split(root->left, prefix_size, first, root->left);
        second = root;
        recalculate(second);
    } else {
        split(
            root->right,
            prefix_size - subtree_size(root->left) - 1,
            root->right,
            second
        );
        first = root;
        recalculate(first);
    }
}

Node* merge(Node* first, Node* second) {
    if (first == nullptr) {
        return second;
    }
    if (second == nullptr) {
        return first;
    }

    if (first->priority > second->priority) {
        first->right = merge(first->right, second);
        recalculate(first);
        return first;
    }

    second->left = merge(first, second->left);
    recalculate(second);
    return second;
}

uint64_t next_random() {
    // A fixed seed makes local tests reproducible.  SplitMix64 has strong bit
    // mixing, avoiding the long chains that simple increasing priorities make.
    static uint64_t state = 0x9e3779b97f4a7c15ULL;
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

        // CSES positions are inclusive and one-based.  First isolate
        // [left,right] as middle, then join the outside pieces and append it.
        Node* through_right;
        Node* after_right;
        split(root, right, through_right, after_right);

        Node* before_left;
        Node* middle;
        split(through_right, left - 1, before_left, middle);

        root = merge(merge(before_left, after_right), middle);
    }

    // Iterative in-order traversal also remains safe if an extremely unlikely
    // priority pattern creates a deeper-than-usual final treap.
    string answer;
    answer.reserve(length);
    Node* current = root;
    Node* stack[200005];
    int stack_size = 0;
    while (current != nullptr || stack_size > 0) {
        while (current != nullptr) {
            stack[stack_size++] = current;
            current = current->left;
        }
        current = stack[--stack_size];
        answer.push_back(current->character);
        current = current->right;
    }

    cout << answer << '\n';
}
