#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

using namespace std;

// Codeforces 1197E - Culture Code
//
// Sort dolls by inner volume.  Let dp[i] describe the cheapest maximal chain
// that starts with doll i, together with the number of ways to achieve that
// cost.  Any next doll j must satisfy inner[j] >= outer[i], so all candidates
// occupy one suffix of the sorted array.
//
// We need a suffix range minimum, but equal minima must add their counts.  A
// segment tree whose node is (minimum extra space, number of ways) supports
// both operations in O(log n).

namespace {

constexpr int MOD = 1'000'000'007;
constexpr long long INF = numeric_limits<long long>::max() / 4;

struct Doll {
    long long outer;
    long long inner;
};

struct State {
    long long extra = INF;
    int ways = 0;
};

State combine(const State &left, const State &right) {
    if (left.extra < right.extra) {
        return left;
    }
    if (right.extra < left.extra) {
        return right;
    }
    if (left.extra == INF) {
        return {INF, 0};
    }
    return {left.extra, (left.ways + right.ways) % MOD};
}

class MinimumCountTree {
public:
    explicit MinimumCountTree(int item_count) {
        size_ = 1;
        while (size_ < item_count) {
            size_ *= 2;
        }
        tree_.assign(2 * size_, State{});
    }

    void set_value(int position, State value) {
        int node = position + size_;
        tree_[node] = value;
        for (node /= 2; node >= 1; node /= 2) {
            tree_[node] = combine(tree_[2 * node], tree_[2 * node + 1]);
        }
    }

    State query(int query_left, int query_right) const {
        // Query the half-open interval [query_left, query_right).
        State left_answer;
        State right_answer;
        for (
            query_left += size_, query_right += size_;
            query_left < query_right;
            query_left /= 2, query_right /= 2
        ) {
            if (query_left & 1) {
                left_answer = combine(left_answer, tree_[query_left++]);
            }
            if (query_right & 1) {
                right_answer = combine(tree_[--query_right], right_answer);
            }
        }
        return combine(left_answer, right_answer);
    }

private:
    int size_ = 1;
    vector<State> tree_;
};

}  // namespace

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int doll_count;
    cin >> doll_count;

    vector<Doll> dolls(doll_count);
    for (Doll &doll : dolls) {
        cin >> doll.outer >> doll.inner;
    }

    sort(dolls.begin(), dolls.end(), [](const Doll &left, const Doll &right) {
        if (left.inner != right.inner) {
            return left.inner < right.inner;
        }
        return left.outer < right.outer;
    });

    MinimumCountTree tree(doll_count);

    // Process from large inner volumes to small ones so every possible outer
    // doll already has a completed DP state when we handle the current doll.
    for (int index = doll_count - 1; index >= 0; --index) {
        const Doll &current = dolls[index];

        // All dolls at positions [next, n) have enough inner space to contain
        // current.  Because outer > inner, next is always strictly after index.
        const int next = static_cast<int>(lower_bound(
            dolls.begin(),
            dolls.end(),
            current.outer,
            [](const Doll &doll, long long needed_inner) {
                return doll.inner < needed_inner;
            }
        ) - dolls.begin());

        State current_state;
        if (next == doll_count) {
            // No doll can surround current, so a maximal chain must end here.
            current_state = {current.inner, 1};
        } else {
            const State best_outer_chain = tree.query(next, doll_count);

            // Placing current inside the first doll of that chain changes the
            // extra space by inner[current] - outer[current].
            current_state = {
                best_outer_chain.extra + current.inner - current.outer,
                best_outer_chain.ways,
            };
        }

        tree.set_value(index, current_state);
    }

    // Taking the best starting doll also enforces maximality on the inside:
    // if another doll could be inserted there, doing so would strictly lower
    // the extra space because every doll has inner < outer.
    cout << tree.query(0, doll_count).ways << '\n';
    return 0;
}
