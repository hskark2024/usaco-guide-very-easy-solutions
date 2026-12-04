#include <iostream>
#include <vector>

using namespace std;

// CSES - SOS Bit Problem
//
// The values are below 2^20.  Two subset transforms let every requested count
// be answered by one table lookup.

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    constexpr int BITS = 20;
    constexpr int MASK_COUNT = 1 << BITS;
    constexpr int ALL_BITS = MASK_COUNT - 1;

    int value_count;
    cin >> value_count;

    vector<int> values(value_count);
    vector<int> exact_frequency(MASK_COUNT, 0);
    for (int &value : values) {
        cin >> value;
        ++exact_frequency[value];
    }

    // submask_count[x] will count input values y whose set bits are a subset
    // of x, which is exactly the condition (x | y) == x.
    vector<int> submask_count = exact_frequency;
    for (int bit = 0; bit < BITS; ++bit) {
        for (int mask = 0; mask < MASK_COUNT; ++mask) {
            if (mask & (1 << bit)) {
                submask_count[mask] += submask_count[mask ^ (1 << bit)];
            }
        }
    }

    // supermask_count[x] will count input values y that contain every set bit
    // of x, which is exactly the condition (x & y) == x.
    vector<int> supermask_count = exact_frequency;
    for (int bit = 0; bit < BITS; ++bit) {
        for (int mask = 0; mask < MASK_COUNT; ++mask) {
            if ((mask & (1 << bit)) == 0) {
                supermask_count[mask] +=
                    supermask_count[mask | (1 << bit)];
            }
        }
    }

    for (int x : values) {
        const int contained_in_x = submask_count[x];
        const int containing_x = supermask_count[x];

        // x & y == 0 precisely when y uses only bits absent from x.  Those y
        // values are submasks of the 20-bit complement of x.
        const int disjoint_from_x = submask_count[ALL_BITS ^ x];
        const int intersects_x = value_count - disjoint_from_x;

        cout << contained_in_x << ' ' << containing_x << ' ' << intersects_x
             << '\n';
    }

    return 0;
}
