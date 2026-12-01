#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;

// CSES 1724: Graph Paths II
//
// This is matrix exponentiation over the min-plus semiring. Multiplication
// replaces ordinary multiplication with addition (joining path costs) and
// ordinary addition with minimum (choosing the cheapest middle vertex).
using int64 = long long;
constexpr int64 INF = 4'000'000'000'000'000'000LL;

struct Matrix {
    int size;
    vector<vector<int64>> cost;

    explicit Matrix(int n, bool identity = false)
        : size(n), cost(n, vector<int64>(n, INF)) {
        if (identity) {
            // In min-plus arithmetic, a zero-edge path costs zero only when
            // its starting and ending vertices are the same.
            for (int vertex = 0; vertex < n; ++vertex) {
                cost[vertex][vertex] = 0;
            }
        }
    }
};

Matrix multiply(const Matrix &left, const Matrix &right) {
    Matrix product(left.size);

    for (int from = 0; from < left.size; ++from) {
        for (int middle = 0; middle < left.size; ++middle) {
            if (left.cost[from][middle] == INF) continue;

            for (int to = 0; to < left.size; ++to) {
                if (right.cost[middle][to] == INF) continue;

                // Both finite terms are bounded by a valid k-edge path cost,
                // so their sum remains safely below the chosen INF sentinel.
                product.cost[from][to] = min(
                    product.cost[from][to],
                    left.cost[from][middle] + right.cost[middle][to]
                );
            }
        }
    }
    return product;
}

Matrix power(Matrix base, long long exponent) {
    Matrix result(base.size, true);

    while (exponent > 0) {
        // Select the current exact-length block when its bit is present.
        if (exponent & 1LL) result = multiply(result, base);

        // Squaring joins two optimal blocks of equal edge count.
        base = multiply(base, base);
        exponent >>= 1LL;
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int node_count, edge_count;
    long long required_edges;
    cin >> node_count >> edge_count >> required_edges;

    Matrix adjacency(node_count);
    for (int edge = 0; edge < edge_count; ++edge) {
        int from, to;
        int64 weight;
        cin >> from >> to >> weight;
        --from;
        --to;

        // Only the cheapest parallel edge can help any minimum-cost walk.
        adjacency.cost[from][to] = min(adjacency.cost[from][to], weight);
    }

    const Matrix exact_cost = power(adjacency, required_edges);
    const int64 answer = exact_cost.cost[0][node_count - 1];
    cout << (answer == INF ? -1 : answer) << '\n';
    return 0;
}
