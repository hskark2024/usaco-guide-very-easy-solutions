#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

struct Edge {
	int from;
	int to;
	long long weight;
};

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int node_count, edge_count;
	cin >> node_count >> edge_count;

	vector<Edge> edges(edge_count);
	for (Edge &edge : edges) {
		cin >> edge.from >> edge.to >> edge.weight;
	}

	// Setting every distance to zero is equivalent to adding a new super-source
	// with a zero-weight edge to every vertex.  That makes negative cycles in
	// disconnected components visible too; a single real source would miss them.
	vector<long long> distance(node_count + 1, 0);
	vector<int> parent(node_count + 1, -1);
	int last_updated = -1;

	// A graph without a negative cycle stabilizes within n-1 passes.  Therefore,
	// an update on pass n is a certificate that some negative cycle exists.
	for (int pass = 1; pass <= node_count; ++pass) {
		last_updated = -1;
		for (const Edge &edge : edges) {
			const long long candidate = distance[edge.from] + edge.weight;
			if (candidate < distance[edge.to]) {
				distance[edge.to] = candidate;
				parent[edge.to] = edge.from;
				last_updated = edge.to;
			}
		}
	}

	if (last_updated == -1) {
		cout << "NO\n";
		return 0;
	}

	// The last updated vertex might only be downstream from the cycle.  Moving
	// through n parents must enter the repeated part of its predecessor walk.
	int on_cycle = last_updated;
	for (int step = 0; step < node_count; ++step) {
		on_cycle = parent[on_cycle];
	}

	// Parent pointers point opposite the edge direction.  Collect one full loop,
	// include the starting vertex twice, then reverse to print directed order.
	vector<int> cycle;
	for (int node = on_cycle;; node = parent[node]) {
		cycle.push_back(node);
		if (node == on_cycle && cycle.size() > 1) {
			break;
		}
	}
	reverse(cycle.begin(), cycle.end());

	cout << "YES\n";
	for (const int node : cycle) {
		cout << node << ' ';
	}
	cout << '\n';
}
