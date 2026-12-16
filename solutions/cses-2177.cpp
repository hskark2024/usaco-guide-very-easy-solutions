#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int vertex_count, edge_count;
	cin >> vertex_count >> edge_count;
	vector<vector<pair<int, int>>> graph(vertex_count);
	for (int edge_id = 0; edge_id < edge_count; ++edge_id) {
		int first, second;
		cin >> first >> second;
		--first;
		--second;
		graph[first].push_back({second, edge_id});
		graph[second].push_back({first, edge_id});
	}

	vector<int> entry(vertex_count, -1), low(vertex_count, -1);
	vector<int> parent(vertex_count, -1), parent_edge(vertex_count, -1);
	vector<int> next_edge(vertex_count, 0);
	vector<pair<int, int>> direction(edge_count, {-1, -1});
	bool found_bridge = false;
	int timer = 0;
	int connected_components = 0;

	// Robbins' theorem says that an undirected graph has a strongly connected
	// orientation exactly when it is connected and has no bridge.  This
	// iterative Tarjan traversal checks both conditions and chooses directions:
	// tree edges point down the DFS tree and back edges point to ancestors.
	for (int root = 0; root < vertex_count; ++root) {
		if (entry[root] != -1) {
			continue;
		}
		++connected_components;
		vector<int> dfs_stack{root};
		entry[root] = low[root] = timer++;

		while (!dfs_stack.empty()) {
			const int vertex = dfs_stack.back();
			if (next_edge[vertex] < static_cast<int>(graph[vertex].size())) {
				const auto [neighbor, edge_id] =
					graph[vertex][next_edge[vertex]++];
				if (edge_id == parent_edge[vertex]) {
					continue;
				}

				if (entry[neighbor] == -1) {
					// This edge discovers a child, so direct it away from the root.
					direction[edge_id] = {vertex, neighbor};
					parent[neighbor] = vertex;
					parent_edge[neighbor] = edge_id;
					entry[neighbor] = low[neighbor] = timer++;
					dfs_stack.push_back(neighbor);
				} else {
					// Only the first endpoint to claim an edge chooses its direction.
					// When this is a back edge, the deeper endpoint therefore points
					// toward the ancestor and closes a directed cycle.
					if (direction[edge_id].first == -1) {
						direction[edge_id] = {vertex, neighbor};
					}
					low[vertex] = min(low[vertex], entry[neighbor]);
				}
			} else {
				dfs_stack.pop_back();
				if (parent[vertex] != -1) {
					const int above = parent[vertex];
					low[above] = min(low[above], low[vertex]);
					if (low[vertex] > entry[above]) {
						found_bridge = true;
					}
				}
			}
		}
	}

	if (connected_components != 1 || found_bridge) {
		cout << "IMPOSSIBLE\n";
		return 0;
	}

	// Every edge belongs to a directed cycle under this orientation.  Following
	// tree paths downward and one or more back edges upward gives mutual
	// reachability throughout the single DFS tree.
	for (const auto [from, to] : direction) {
		cout << from + 1 << ' ' << to + 1 << '\n';
	}
}
