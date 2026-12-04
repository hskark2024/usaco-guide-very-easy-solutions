#include <iostream>
#include <string>
#include <vector>

using namespace std;

// USACO 2023 February Platinum - Problem Setting
//
// A problem's mask contains the test-solvers who rated it hard.  A valid
// sequence can only move from a mask to one of its supermasks.  We group equal
// masks, count all nonempty ordered selections inside each group, and use an
// online SOS DP to sum the ways ending at proper submasks.

namespace {

constexpr int MOD = 1'000'000'007;

int add_mod(int left, int right) {
    const int sum = left + right;
    return sum >= MOD ? sum - MOD : sum;
}

}  // namespace

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int problem_count, solver_count;
    cin >> problem_count >> solver_count;

    // Reading by solver is the input's natural layout.  We build one hard-mask
    // per problem column; bit s is 1 exactly when solver s wrote H.
    vector<int> hard_mask(problem_count, 0);
    for (int solver = 0; solver < solver_count; ++solver) {
        string ratings;
        cin >> ratings;
        for (int problem = 0; problem < problem_count; ++problem) {
            if (ratings[problem] == 'H') {
                hard_mask[problem] |= 1 << solver;
            }
        }
    }

    const int mask_count = 1 << solver_count;
    vector<int> frequency(mask_count, 0);
    for (int mask : hard_mask) {
        ++frequency[mask];
    }

    // order_count[x] counts ordered selections of a possibly empty subset of
    // x distinct problems:
    //   order_count[0] = 1
    //   order_count[x] = 1 + x * order_count[x-1].
    // Choose the first item in x ways, then append any ordered selection of
    // the remaining x-1 items.  Subtracting one later removes the empty choice.
    vector<int> order_count(problem_count + 1, 1);
    for (int amount = 1; amount <= problem_count; ++amount) {
        order_count[amount] =
            (1LL + 1LL * amount * order_count[amount - 1]) % MOD;
    }

    // ways[mask] counts valid nonempty sequences whose final mask is exactly
    // mask.  Processing masks numerically works because every proper submask
    // is numerically smaller.
    vector<int> ways(mask_count, 0);

    // partial[mask][bit_count] is a compact, incrementally built SOS table.
    // It sums ways[submask] for submasks obtained from mask by optionally
    // clearing only bit positions below bit_count.
    //
    // A flat vector avoids the per-row allocation overhead of vector<vector>.
    const size_t row_width = static_cast<size_t>(solver_count);
    vector<int> partial(static_cast<size_t>(mask_count) * row_width, 0);

    int answer = 0;
    for (int mask = 0; mask < mask_count; ++mask) {
        // Partition all proper submasks by their highest bit that differs from
        // mask.  Once that highest bit is cleared, lower set bits may vary; the
        // already-built partial row gives exactly that sum.
        int prefixes = 1;  // Also allow the sequence to start at this mask.
        for (int bit = solver_count - 1; bit >= 0; --bit) {
            if (mask & (1 << bit)) {
                const int smaller_mask = mask ^ (1 << bit);
                prefixes = add_mod(
                    prefixes,
                    partial[static_cast<size_t>(smaller_mask) * row_width + bit]
                );
            }
        }

        const int nonempty_orders =
            (order_count[frequency[mask]] + MOD - 1) % MOD;
        ways[mask] = static_cast<int>(1LL * prefixes * nonempty_orders % MOD);
        answer = add_mod(answer, ways[mask]);

        // Build this mask's SOS row now that ways[mask] is known.  Future
        // supermasks can safely query it.
        const size_t row_start = static_cast<size_t>(mask) * row_width;
        partial[row_start] = ways[mask];
        for (int bit = 0; bit + 1 < solver_count; ++bit) {
            int value = partial[row_start + bit];
            if (mask & (1 << bit)) {
                const int without_bit = mask ^ (1 << bit);
                value = add_mod(
                    value,
                    partial[static_cast<size_t>(without_bit) * row_width + bit]
                );
            }
            partial[row_start + bit + 1] = value;
        }
    }

    cout << answer << '\n';
    return 0;
}
