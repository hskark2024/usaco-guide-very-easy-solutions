#include <algorithm>
#include <cstdint>
#include <functional>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

// SPOJ MOMOS: FEASTOFPIGS
//
// A momo is eaten exactly when its zero-based index is divisible by at least
// one hunger value.  The input has two intentionally different regimes:
//   * for N <= 1,000,000, mark multiples directly (K may be 100);
//   * otherwise K <= 20, so inclusion-exclusion over hunger subsets is fast.
// Redundant hunger values are removed first in both regimes.
using int64 = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int64 momo_count;
    int pig_count;
    cin >> momo_count >> pig_count;

    vector<int64> hunger(pig_count);
    for (int64 &value : hunger) cin >> value;
    sort(hunger.begin(), hunger.end());
    hunger.erase(unique(hunger.begin(), hunger.end()), hunger.end());

    // If a smaller hunger divides a larger one, every multiple of the larger
    // value is already eaten by the smaller-hunger pig.  Keeping only minimal
    // divisors reduces both the marking work and the subset count.
    vector<int64> essential;
    for (int64 value : hunger) {
        bool redundant = false;
        for (int64 divisor : essential) {
            if (value % divisor == 0) {
                redundant = true;
                break;
            }
        }
        if (!redundant) essential.push_back(value);
    }

    if (momo_count <= 1'000'000) {
        vector<unsigned char> eaten(static_cast<size_t>(momo_count), false);

        // Index zero is a multiple of every positive integer.  Each loop also
        // touches zero, so no special case is needed here.
        for (int64 step : essential) {
            for (int64 index = 0; index < momo_count; index += step) {
                eaten[static_cast<size_t>(index)] = true;
            }
        }

        int64 eaten_count = 0;
        for (unsigned char flag : eaten) eaten_count += flag;
        cout << momo_count - eaten_count << '\n';
        return 0;
    }

    // In this branch the statement guarantees at most 20 pigs.  For a subset
    // with LCM L, the divisible indices are 0,L,2L,... below N, giving
    // 1 + floor((N-1)/L) indices.  Inclusion-exclusion unions those sets.
    int64 eaten_count = 0;
    const int64 positive_limit = momo_count - 1;

    function<void(int, int64, int)> enumerate_subsets =
        [&](int first, int64 current_lcm, int chosen) {
            for (int index = first;
                 index < static_cast<int>(essential.size());
                 ++index) {
                const int64 value = essential[index];
                const int64 common = gcd(current_lcm, value);
                const int64 reduced = current_lcm / common;

                // Cap an LCM larger than N-1 at N.  Such a subset still eats
                // index zero, but it has no positive multiple in the range.
                int64 next_lcm;
                if (reduced > positive_limit / value) {
                    next_lcm = momo_count;
                } else {
                    next_lcm = reduced * value;
                }

                const int64 divisible = 1 + positive_limit / next_lcm;
                if (chosen % 2 == 0) {
                    eaten_count += divisible;  // new subset size is odd
                } else {
                    eaten_count -= divisible;  // new subset size is even
                }

                enumerate_subsets(index + 1, next_lcm, chosen + 1);
            }
        };

    enumerate_subsets(0, 1, 0);
    cout << momo_count - eaten_count << '\n';
    return 0;
}
