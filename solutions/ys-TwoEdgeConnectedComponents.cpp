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

	// Both adjacency entries of one undirected edge share an ID.  Comparing
	// IDs, rather than endpoints, is essential when parallel edges are present:
	// only the exact DFS-tree edge is skipped at its child.
	vector<vector<pair<int, int>>> graph(vertex_count);
	for (int edge_id = 0; edge_id < edge_count; ++edge_id) {
		int first, second;
		cin >> first >> second;
		graph[first].push_back({second, edge_id});
		graph[second].push_back({first, edge_id});
	}

	// Find every bridge with an iterative version of Tarjan's DFS.  Recursion
	// would be risky on a 200,000-vertex path, so each stack entry is just a
	// vertex whose next adjacency position is stored separately.
	vector<int> entry(vertex_count, -1), low(vertex_count, -1);
	vector<int> parent(vertex_count, -1), parent_edge(vertex_count, -1);
	vector<int> next_edge(vertex_count, 0);
	vector<bool> is_bridge(edge_count, false);
	int timer = 0;

	for (int root = 0; root < vertex_count; ++root) {
		if (entry[root] != -1) {
			continue;
		}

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
					parent[neighbor] = vertex;
					parent_edge[neighbor] = edge_id;
					entry[neighbor] = low[neighbor] = timer++;
					dfs_stack.push_back(neighbor);
				} else {
					// An already discovered endpoint supplies an alternate route.
					// Self-loops and parallel edges are handled naturally here.
					low[vertex] = min(low[vertex], entry[neighbor]);
				}
			} else {
				dfs_stack.pop_back();
				if (parent[vertex] != -1) {
					const int above = parent[vertex];
					low[above] = min(low[above], low[vertex]);
					if (low[vertex] > entry[above]) {
						is_bridge[parent_edge[vertex]] = true;
					}
				}
			}
		}
	}

	// Deleting bridges leaves exactly the maximal groups in which every two
	// vertices still have two edge-disjoint routes between them.
	vector<int> component_of(vertex_count, -1);
	vector<vector<int>> components;
	for (int start = 0; start < vertex_count; ++start) {
		if (component_of[start] != -1) {
			continue;
		}
		const int component_id = static_cast<int>(components.size());
		components.push_back({});
		vector<int> stack{start};
		component_of[start] = component_id;
		while (!stack.empty()) {
			const int vertex = stack.back();
			stack.pop_back();
			components.back().push_back(vertex);
			for (const auto [neighbor, edge_id] : graph[vertex]) {
				if (!is_bridge[edge_id] && component_of[neighbor] == -1) {
					component_of[neighbor] = component_id;
					stack.push_back(neighbor);
				}
			}
		}
	}

	cout << components.size() << '\n';
	for (const vector<int> &component : components) {
		cout << component.size();
		for (const int vertex : component) {
			cout << ' ' << vertex;
		}
		cout << '\n';
	}
}
