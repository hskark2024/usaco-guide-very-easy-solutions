#include <bitset>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// AtCoder ABC258 G: Triangle
//
// For an existing edge (u, v), every vertex adjacent to both endpoints closes
// one triangle. A bitset AND finds all common neighbors a machine word at a
// time instead of checking them individually.
constexpr int MAX_VERTICES = 3000;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int vertex_count;
    cin >> vertex_count;

    vector<string> adjacency_text(vertex_count);
    vector<bitset<MAX_VERTICES>> neighbors(vertex_count);
    for (int vertex = 0; vertex < vertex_count; ++vertex) {
        cin >> adjacency_text[vertex];
        for (int other = 0; other < vertex_count; ++other) {
            if (adjacency_text[vertex][other] == '1') neighbors[vertex].set(other);
        }
    }

    long long triangle_edge_incidences = 0;
    for (int first = 0; first < vertex_count; ++first) {
        for (int second = first + 1; second < vertex_count; ++second) {
            // Only an existing edge can be a side of a triangle.
            if (adjacency_text[first][second] == '0') continue;

            // Each common-neighbor bit closes one triangle around this edge.
            triangle_edge_incidences +=
                (neighbors[first] & neighbors[second]).count();
        }
    }

    // Each triangle is discovered once from each of its three edges.
    cout << triangle_edge_incidences / 3 << '\n';
    return 0;
}
