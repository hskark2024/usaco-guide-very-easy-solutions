#include <bitset>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

// CSES 1706: School Excursion
//
// Equality wishes propagate along paths, so each connected component must
// choose one attraction as a whole. Possible zoo sizes are therefore exactly
// the subset sums of the component sizes.
constexpr int MAX_CHILDREN = 100'000;

struct DisjointSetUnion {
    vector<int> parent;
    vector<int> component_size;

    explicit DisjointSetUnion(int n) : parent(n), component_size(n, 1) {
        iota(parent.begin(), parent.end(), 0);
    }

    int find(int child) {
        // Path compression makes future root lookups almost constant-time.
        if (parent[child] != child) parent[child] = find(parent[child]);
        return parent[child];
    }

    void unite(int first, int second) {
        first = find(first);
        second = find(second);
        if (first == second) return;

        // Attach the smaller tree beneath the larger tree.
        if (component_size[first] < component_size[second]) swap(first, second);
        parent[second] = first;
        component_size[first] += component_size[second];
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int child_count, wish_count;
    cin >> child_count >> wish_count;

    DisjointSetUnion dsu(child_count);
    for (int wish = 0; wish < wish_count; ++wish) {
        int first, second;
        cin >> first >> second;
        dsu.unite(first - 1, second - 1);
    }

    // Equal component sizes are interchangeable. Count them so binary
    // grouping can replace 13 identical components by blocks of 1, 2, 4, 6.
    // This greatly reduces shifts when the graph has many isolated vertices.
    vector<int> frequency(child_count + 1, 0);
    for (int child = 0; child < child_count; ++child) {
        if (dsu.find(child) == child) {
            ++frequency[dsu.component_size[child]];
        }
    }

    bitset<MAX_CHILDREN + 1> possible;
    possible[0] = true;  // Choosing no component gives a total of zero.

    for (int size = 1; size <= child_count; ++size) {
        int remaining = frequency[size];
        for (int block = 1; remaining > 0; block <<= 1) {
            const int take = min(block, remaining);
            const int added_children = size * take;

            // Existing sums skip this block; shifted sums choose it.
            possible |= possible << added_children;
            remaining -= take;
        }
    }

    // The string is one-indexed: character 1 describes one child and
    // character n describes sending every child to the zoo.
    for (int group_size = 1; group_size <= child_count; ++group_size) {
        cout << (possible[group_size] ? '1' : '0');
    }
    cout << '\n';
    return 0;
}
