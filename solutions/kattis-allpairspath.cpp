#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int node_count, edge_count, query_count;
	while (cin >> node_count >> edge_count >> query_count) {
		if (node_count == 0 && edge_count == 0 && query_count == 0) {
			break;
		}

		const long long INF = numeric_limits<long long>::max() / 4;
		const long long NEGATIVE_LIMIT = -INF;
		vector<vector<long long>> distance(
			node_count, vector<long long>(node_count, INF)
		);
		for (int node = 0; node < node_count; ++node) {
			distance[node][node] = 0;
		}

		for (int edge = 0; edge < edge_count; ++edge) {
			int from, to, weight;
			cin >> from >> to >> weight;
			// Parallel edges are allowed; only the lightest one can help a path.
			distance[from][to] = min(distance[from][to], static_cast<long long>(weight));
		}

		// After phase k, distance[i][j] is the best walk whose intermediate
		// vertices come only from 0..k.  Unreachable halves must not be added.
		for (int middle = 0; middle < node_count; ++middle) {
			for (int from = 0; from < node_count; ++from) {
				if (distance[from][middle] == INF) {
					continue;
				}
				for (int to = 0; to < node_count; ++to) {
					if (distance[middle][to] == INF) {
						continue;
					}
					// A reachable negative cycle may make the numeric values fall very
					// quickly.  Clamping prevents overflow without changing any answer.
					const __int128 sum =
						static_cast<__int128>(distance[from][middle]) +
						distance[middle][to];
					const long long candidate = static_cast<long long>(
						max(sum, static_cast<__int128>(NEGATIVE_LIMIT))
					);
					distance[from][to] = min(distance[from][to], candidate);
				}
			}
		}

		// A query (u,v) is -Infinity exactly when u can reach a vertex k on a
		// negative cycle and k can then reach v.  distance[k][k] < 0 identifies
		// those cycle gateways after Floyd-Warshall.
		vector<vector<bool>> negative_infinity(
			node_count, vector<bool>(node_count, false)
		);
		for (int cycle_node = 0; cycle_node < node_count; ++cycle_node) {
			if (distance[cycle_node][cycle_node] >= 0) {
				continue;
			}
			for (int from = 0; from < node_count; ++from) {
				if (distance[from][cycle_node] == INF) {
					continue;
				}
				for (int to = 0; to < node_count; ++to) {
					if (distance[cycle_node][to] != INF) {
						negative_infinity[from][to] = true;
					}
				}
			}
		}

		for (int query = 0; query < query_count; ++query) {
			int from, to;
			cin >> from >> to;
			if (negative_infinity[from][to]) {
				cout << "-Infinity\n";
			} else if (distance[from][to] == INF) {
				cout << "Impossible\n";
			} else {
				cout << distance[from][to] << '\n';
			}
		}
		cout << '\n';
	}
}
