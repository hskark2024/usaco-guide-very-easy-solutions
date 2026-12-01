#include <iostream>
#include <vector>
using namespace std;

// SPOJ SEQ: Recursive Sequence
//
// A length-k linear recurrence can be advanced by one position with a k by k
// companion matrix. Binary exponentiation then jumps directly to position n,
// even when n is near one billion. The judge asks for modulo 10^9 (not the
// commonly used 10^9+7), so every arithmetic operation uses that exact value.
using int64 = long long;
constexpr int64 MOD = 1'000'000'000LL;

using Matrix = vector<vector<int64>>;

Matrix multiply(const Matrix &left, const Matrix &right) {
    const int size = static_cast<int>(left.size());
    Matrix product(size, vector<int64>(size, 0));

    for (int row = 0; row < size; ++row) {
        for (int middle = 0; middle < size; ++middle) {
            // A zero entry contributes nothing. Skipping it is especially
            // helpful while the companion matrix is still sparse.
            if (left[row][middle] == 0) continue;

            for (int column = 0; column < size; ++column) {
                product[row][column] =
                    (product[row][column] +
                     left[row][middle] * right[middle][column]) % MOD;
            }
        }
    }
    return product;
}

Matrix power(Matrix base, int64 exponent) {
    const int size = static_cast<int>(base.size());
    Matrix result(size, vector<int64>(size, 0));

    // The identity matrix represents making zero recurrence steps.
    for (int index = 0; index < size; ++index) result[index][index] = 1;

    while (exponent > 0) {
        // Include this power of two exactly when its exponent bit is set.
        if (exponent & 1LL) result = multiply(result, base);

        // After squaring, base advances 1, 2, 4, 8, ... recurrence steps.
        base = multiply(base, base);
        exponent >>= 1LL;
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int test_count;
    cin >> test_count;

    while (test_count--) {
        int order;
        cin >> order;

        vector<int64> initial(order);
        vector<int64> coefficient(order);
        for (int64 &value : initial) cin >> value;
        for (int64 &value : coefficient) cin >> value;

        int64 target;
        cin >> target;

        // The first k terms are supplied directly. This branch also avoids a
        // negative matrix exponent when target is inside the initial prefix.
        if (target <= order) {
            cout << initial[target - 1] % MOD << '\n';
            continue;
        }

        Matrix transition(order, vector<int64>(order, 0));

        // State order is [a(t), a(t-1), ..., a(t-k+1)]. The first row applies
        // the given recurrence to compute the next value.
        for (int column = 0; column < order; ++column) {
            transition[0][column] = coefficient[column] % MOD;
        }

        // Every remaining row shifts one older value down by one position.
        for (int row = 1; row < order; ++row) {
            transition[row][row - 1] = 1;
        }

        const Matrix jump = power(transition, target - order);

        // The starting state at time k is [b(k), b(k-1), ..., b(1)]. Only
        // row zero is needed because it produces the requested a(target).
        int64 answer = 0;
        for (int column = 0; column < order; ++column) {
            answer = (answer +
                      jump[0][column] * initial[order - 1 - column]) % MOD;
        }
        cout << answer << '\n';
    }
    return 0;
}
