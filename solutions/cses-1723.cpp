#include <iostream>
#include <vector>
using namespace std;

// CSES 1723: Graph Paths I
//
// If adjacency[u][v] is the number of one-edge choices from u to v, then the
// (u, v) entry of adjacency^k counts all walks from u to v that use exactly k
// edges. Matrix multiplication joins a left walk and a right walk at every
// possible middle vertex.
using int64 = long long;
constexpr int64 MOD = 1'000'000'007LL;

struct Matrix {
    int size;
    vector<vector<int64>> cell;

    explicit Matrix(int n, bool identity = false)
        : size(n), cell(n, vector<int64>(n, 0)) {
        if (identity) {
            // One empty walk goes from each vertex to itself.
            for (int vertex = 0; vertex < n; ++vertex) {
                cell[vertex][vertex] = 1;
            }
        }
    }
};

Matrix multiply(const Matrix &left, const Matrix &right) {
    Matrix product(left.size);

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

Matrix power(Matrix base, long long exponent) {
    Matrix result(base.size, true);

    while (exponent > 0) {
        // A set bit selects this block of 1, 2, 4, ... edges.
        if (exponent & 1LL) result = multiply(result, base);

        // Squaring combines two equally long walk blocks.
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
        cin >> from >> to;
        --from;
        --to;

        // Adding instead of assigning also handles parallel directed edges.
        adjacency.cell[from][to] = (adjacency.cell[from][to] + 1) % MOD;
    }

    const Matrix exact_walks = power(adjacency, required_edges);
    cout << exact_walks.cell[0][node_count - 1] << '\n';
    return 0;
}
