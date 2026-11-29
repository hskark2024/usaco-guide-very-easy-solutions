#include <array>
#include <cstdint>
#include <iostream>
using namespace std;

// CSES 1722: Fibonacci Numbers
//
// The Fibonacci transition is linear:
//   [F(n+1)]   [1 1] [F(n)]
//   [ F(n) ] = [1 0] [F(n-1)].
// Raising that 2x2 matrix to the nth power therefore reveals F(n).  Binary
// exponentiation handles exponents as large as 10^18 in about 60 iterations.
using int64 = long long;
constexpr int64 MOD = 1'000'000'007;

struct Matrix {
    array<array<int64, 2>, 2> cell{};
};

Matrix multiply(const Matrix &left, const Matrix &right) {
    Matrix product;
    for (int row = 0; row < 2; ++row) {
        for (int middle = 0; middle < 2; ++middle) {
            for (int column = 0; column < 2; ++column) {
                // Each factor is below MOD, so the product fits in int64.
                product.cell[row][column] =
                    (product.cell[row][column] +
                     left.cell[row][middle] * right.cell[middle][column]) % MOD;
            }
        }
    }
    return product;
}

Matrix power(Matrix base, unsigned long long exponent) {
    // The identity matrix represents applying zero transitions.
    Matrix result{{{{1, 0}, {0, 1}}}};

    while (exponent > 0) {
        // A set bit means this power of two belongs in the answer.
        if (exponent & 1ULL) result = multiply(result, base);

        // Squaring advances from M^(2^b) to M^(2^(b+1)).
        base = multiply(base, base);
        exponent >>= 1ULL;
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    unsigned long long index;
    cin >> index;

    const Matrix transition{{{{1, 1}, {1, 0}}}};
    const Matrix result = power(transition, index);

    // M^n has F(n) in row 0, column 1.  This also handles n=0 because the
    // identity matrix has zero in that position.
    cout << result.cell[0][1] << '\n';
    return 0;
}
