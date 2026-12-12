#include <iostream>
#include <limits>
#include <queue>
#include <tuple>
#include <vector>

using namespace std;

struct Edge {
	int from;
	int to;
	int weight;
};

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int node_count, edge_count, query_count, source;
	while (cin >> node_count >> edge_count >> query_count >> source) {
		if (node_count == 0 && edge_count == 0 && query_count == 0 && source == 0) {
			break;
		}

		vector<Edge> edges;
		edges.reserve(edge_count);
		vector<vector<int>> outgoing(node_count);
		for (int edge_index = 0; edge_index < edge_count; ++edge_index) {
			int from, to, weight;
			cin >> from >> to >> weight;
			edges.push_back({from, to, weight});
			outgoing[from].push_back(to);
		}

		// INF is comfortably above every finite simple-path answer.  Using a
		// 64-bit type also keeps repeated relaxations around negative cycles safe.
		const long long INF = numeric_limits<long long>::max() / 4;
		vector<long long> distance(node_count, INF);
		distance[source] = 0;

		// After pass k, Bellman-Ford has considered every source path using at
		// most k edges.  A finite shortest path without repeated vertices needs
		// at most n-1 edges.
		for (int pass = 1; pass < node_count; ++pass) {
			bool changed = false;
			for (const Edge &edge : edges) {
				if (distance[edge.from] == INF) {
					continue;  // The source cannot reach this edge yet.
				}
				const long long candidate = distance[edge.from] + edge.weight;
				if (candidate < distance[edge.to]) {
					distance[edge.to] = candidate;
					changed = true;
				}
			}
			if (!changed) {
				break;  // All finite answers have stabilized.
			}
		}

		// Any still-relaxable reachable edge proves that its destination can be
		// made arbitrarily cheap.  Every vertex reachable from such a destination
		// also has answer -Infinity, so spread the mark with a graph traversal.
		queue<int> frontier;
		vector<bool> negative_infinity(node_count, false);
		for (const Edge &edge : edges) {
			if (distance[edge.from] != INF &&
			    distance[edge.from] + edge.weight < distance[edge.to]) {
				frontier.push(edge.to);
			}
		}

		while (!frontier.empty()) {
			const int node = frontier.front();
			frontier.pop();
			if (negative_infinity[node]) {
				continue;
			}
			negative_infinity[node] = true;
			for (const int next : outgoing[node]) {
				if (!negative_infinity[next]) {
					frontier.push(next);
				}
			}
		}

		for (int query = 0; query < query_count; ++query) {
			int target;
			cin >> target;
			if (negative_infinity[target]) {
				cout << "-Infinity\n";
			} else if (distance[target] == INF) {
				cout << "Impossible\n";
			} else {
				cout << distance[target] << '\n';
			}
		}
		cout << '\n';
	}
}
