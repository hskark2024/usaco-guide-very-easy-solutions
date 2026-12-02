#include <iostream>
#include <vector>
using namespace std;

// Codeforces 691E: Xor-sequences
//
// Think of every INPUT POSITION as a state. Positions stay distinct even when
// they contain equal values, exactly as the statement requires. There is a
// directed transition i -> j when popcount(a[i] XOR a[j]) is divisible by 3.
// A valid length-k sequence is therefore a walk of k-1 transitions.
using int64 = long long;
constexpr int64 MOD = 1'000'000'007LL;

struct Matrix {
    int size;
    vector<vector<int64>> cell;

    explicit Matrix(int n, bool identity = false)
        : size(n), cell(n, vector<int64>(n, 0)) {
        if (identity) {
            // One empty walk starts and ends at every state.
            for (int state = 0; state < n; ++state) cell[state][state] = 1;
        }
    }
};

Matrix multiply(const Matrix &left, const Matrix &right) {
    Matrix product(left.size);
    // The i-k-j order reuses one row of right contiguously.
    for (int from = 0; from < left.size; ++from) {
        for (int middle = 0; middle < left.size; ++middle) {
            if (left.cell[from][middle] == 0) continue;
            for (int to = 0; to < left.size; ++to) {
                product.cell[from][to] =
                    (product.cell[from][to] +
                     left.cell[from][middle] * right.cell[middle][to]) % MOD;
            }
        }
    }
    return product;
}

Matrix power(Matrix base, unsigned long long exponent) {
    Matrix result(base.size, true);
    while (exponent > 0) {
        // A set bit appends this 1, 2, 4, 8, ... transition block.
        if (exponent & 1ULL) result = multiply(result, base);
        // Squaring doubles the number of transitions represented by base.
        base = multiply(base, base);
        exponent >>= 1ULL;
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int value_count;
    unsigned long long sequence_length;
    cin >> value_count >> sequence_length;

    vector<unsigned long long> values(value_count);
    for (auto &value : values) cin >> value;

    Matrix transition(value_count);
    for (int from = 0; from < value_count; ++from) {
        for (int to = 0; to < value_count; ++to) {
            const int different_bits =
                __builtin_popcountll(values[from] ^ values[to]);
            // Zero is a multiple of three, so equal values may be adjacent.
            if (different_bits % 3 == 0) transition.cell[from][to] = 1;
        }
    }

    // Choosing the first position takes no transition. Each entry counts one
    // ordered pair of start/end states after the remaining k-1 choices.
    const Matrix walks = power(transition, sequence_length - 1);
    int64 answer = 0;
    for (const auto &row : walks.cell) {
        for (const int64 count : row) answer = (answer + count) % MOD;
    }

    cout << answer << '\n';
    return 0;
}
