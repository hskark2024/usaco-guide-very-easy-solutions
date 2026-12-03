#include <algorithm>
#include <bitset>
#include <cmath>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// TOKI TROC #15 - Tzaph and Number Line
//
// For targets at most 1000, the official lemma lets us cap a larger board at
// 1001.  A table of 1002-by-1002 bits is tiny and keeps every layer needed for
// reconstruction.
constexpr int SMALL_LIMIT = 1001;
constexpr int BIT_COUNT = SMALL_LIMIT + 1;  // positions 0..1001

static string reconstruct_small(int maximum_position, int target) {
    const int limit = min(maximum_position, SMALL_LIMIT);

    bitset<BIT_COUNT> valid_positions;
    for (int position = 1; position <= limit; ++position) {
        valid_positions.set(position);
    }

    // layer[step][position] says that position is reachable after exactly
    // `step` moves.  Only layer zero may contain position zero.
    vector<bitset<BIT_COUNT>> layer(BIT_COUNT);
    layer[0].set(0);

    int finishing_step = -1;
    for (int step = 1; step < BIT_COUNT; ++step) {
        const int distance = 2 * step - 1;

        // Left and right moves for every current position happen with two
        // whole-bitset shifts.  The mask enforces the allowed interval [1,N].
        layer[step] = ((layer[step - 1] << distance)
                       | (layer[step - 1] >> distance))
                      & valid_positions;

        if (layer[step].test(target)) {
            finishing_step = step;
            break;
        }

        // An empty layer can never create a later nonempty layer.
        if (layer[step].none()) {
            break;
        }
    }

    if (finishing_step == -1) {
        return "";
    }

    // Recover one predecessor from the previous layer at each step.
    string moves;
    int position = target;
    for (int step = finishing_step; step >= 1; --step) {
        const int distance = 2 * step - 1;

        // Prefer an R predecessor for deterministic output.
        if (position - distance >= 0
            && layer[step - 1].test(position - distance)) {
            moves.push_back('R');
            position -= distance;
        } else {
            // If R was impossible, the DP invariant guarantees this L
            // predecessor exists.
            moves.push_back('L');
            position += distance;
        }
    }

    reverse(moves.begin(), moves.end());
    return moves;
}

static string construct_large(int target) {
    // Choose the largest square x^2 <= target with matching parity.  Matching
    // parity makes (target - x^2) / 2 an integer.
    int x = static_cast<int>(sqrt(static_cast<long double>(target)));
    while (1LL * x * x > target || (x & 1) != (target & 1)) {
        --x;
    }

    // R for steps 1..x reaches 1+3+...+(2x-1) = x^2.
    string moves(x, 'R');

    // At the following steps, each LR pair has net displacement +2:
    // -(2s-1) + (2(s+1)-1) = 2.
    const int pairs = (target - x * x) / 2;
    for (int repeat = 0; repeat < pairs; ++repeat) {
        moves += "LR";
    }

    return moves;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int maximum_position, target;
    cin >> maximum_position >> target;

    string moves;
    if (target <= 1000) {
        moves = reconstruct_small(maximum_position, target);
    } else {
        // Here N >= M > 1000.  The official construction keeps every left
        // intermediate positive and every right intermediate at most M, so it
        // automatically stays inside [1,N].
        moves = construct_large(target);
    }

    if (moves.empty()) {
        // Target 0 is forbidden, so an empty string always means impossible.
        cout << "NO\n";
    } else {
        cout << "YES\n" << moves << '\n';
    }
}
