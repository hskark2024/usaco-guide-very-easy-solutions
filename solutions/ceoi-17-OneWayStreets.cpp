#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

using namespace std;

struct Edge {
	int first;
	int second;
};

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int city_count, road_count;
	cin >> city_count >> road_count;
	vector<Edge> roads(road_count);
	vector<vector<pair<int, int>>> graph(city_count);
	for (int edge_id = 0; edge_id < road_count; ++edge_id) {
		cin >> roads[edge_id].first >> roads[edge_id].second;
		--roads[edge_id].first;
		--roads[edge_id].second;
		graph[roads[edge_id].first].push_back({roads[edge_id].second, edge_id});
		graph[roads[edge_id].second].push_back({roads[edge_id].first, edge_id});
	}

	// First find all bridges.  Only bridges can have a forced direction: an
	// edge on a cycle can be flipped as part of a suitable strong orientation
	// inside its two-edge-connected component.
	vector<int> entry(city_count, -1), low(city_count, -1);
	vector<int> parent(city_count, -1), parent_edge(city_count, -1);
	vector<int> next_edge(city_count, 0);
	vector<bool> is_bridge(road_count, false);
	int timer = 0;
	for (int root = 0; root < city_count; ++root) {
		if (entry[root] != -1) {
			continue;
		}
		vector<int> dfs_stack{root};
		entry[root] = low[root] = timer++;
		while (!dfs_stack.empty()) {
			const int city = dfs_stack.back();
			if (next_edge[city] < static_cast<int>(graph[city].size())) {
				const auto [neighbor, edge_id] = graph[city][next_edge[city]++];
				if (edge_id == parent_edge[city]) {
					continue;
				}
				if (entry[neighbor] == -1) {
					parent[neighbor] = city;
					parent_edge[neighbor] = edge_id;
					entry[neighbor] = low[neighbor] = timer++;
					dfs_stack.push_back(neighbor);
				} else {
					low[city] = min(low[city], entry[neighbor]);
				}
			} else {
				dfs_stack.pop_back();
				if (parent[city] != -1) {
					const int above = parent[city];
					low[above] = min(low[above], low[city]);
					if (low[city] > entry[above]) {
						is_bridge[parent_edge[city]] = true;
					}
				}
			}
		}
	}

	// Contract all non-bridge roads.  Every remaining road connects two
	// components, and those bridge roads form a forest.
	vector<int> component_of(city_count, -1);
	int component_count = 0;
	for (int start = 0; start < city_count; ++start) {
		if (component_of[start] != -1) {
			continue;
		}
		vector<int> stack{start};
		component_of[start] = component_count;
		while (!stack.empty()) {
			const int city = stack.back();
			stack.pop_back();
			for (const auto [neighbor, edge_id] : graph[city]) {
				if (!is_bridge[edge_id] && component_of[neighbor] == -1) {
					component_of[neighbor] = component_count;
					stack.push_back(neighbor);
				}
			}
		}
		++component_count;
	}

	vector<vector<pair<int, int>>> forest(component_count);
	for (int edge_id = 0; edge_id < road_count; ++edge_id) {
		if (!is_bridge[edge_id]) {
			continue;
		}
		const int first_component = component_of[roads[edge_id].first];
		const int second_component = component_of[roads[edge_id].second];
		forest[first_component].push_back({second_component, edge_id});
		forest[second_component].push_back({first_component, edge_id});
	}

	// Root every tree once.  The order later lets us accumulate path-difference
	// counters bottom-up without another recursive traversal.
	vector<int> tree_parent(component_count, -1);
	vector<int> parent_bridge(component_count, -1);
	vector<int> depth(component_count, 0), tree_root(component_count, -1);
	vector<int> order;
	order.reserve(component_count);
	for (int root = 0; root < component_count; ++root) {
		if (tree_root[root] != -1) {
			continue;
		}
		tree_root[root] = root;
		vector<int> stack{root};
		while (!stack.empty()) {
			const int component = stack.back();
			stack.pop_back();
			order.push_back(component);
			for (const auto [neighbor, edge_id] : forest[component]) {
				if (neighbor == tree_parent[component]) {
					continue;
				}
				tree_parent[neighbor] = component;
				parent_bridge[neighbor] = edge_id;
				depth[neighbor] = depth[component] + 1;
				tree_root[neighbor] = root;
				stack.push_back(neighbor);
			}
		}
	}

	int log = 1;
	while ((1 << log) <= max(1, component_count)) {
		++log;
	}
	vector<vector<int>> jump(log, vector<int>(component_count, -1));
	jump[0] = tree_parent;
	for (int level = 1; level < log; ++level) {
		for (int component = 0; component < component_count; ++component) {
			const int middle = jump[level - 1][component];
			if (middle != -1) {
				jump[level][component] = jump[level - 1][middle];
			}
		}
	}

	auto lowest_common_ancestor = [&](int first, int second) {
		if (depth[first] < depth[second]) {
			swap(first, second);
		}
		int difference = depth[first] - depth[second];
		for (int level = 0; level < log; ++level) {
			if (difference & (1 << level)) {
				first = jump[level][first];
			}
		}
		if (first == second) {
			return first;
		}
		for (int level = log - 1; level >= 0; --level) {
			if (jump[level][first] != jump[level][second]) {
				first = jump[level][first];
				second = jump[level][second];
			}
		}
		return tree_parent[first];
	};

	// A request source -> destination splits at its LCA.  The source half must
	// point upward; the destination half must point downward.  Tree-difference
	// markers combine all 100,000 requests in linear time after O(log n) LCAs.
	vector<long long> upward(component_count, 0), downward(component_count, 0);
	int request_count;
	cin >> request_count;
	for (int request = 0; request < request_count; ++request) {
		int source, destination;
		cin >> source >> destination;
		--source;
		--destination;
		const int from = component_of[source];
		const int to = component_of[destination];
		if (from == to) {
			continue;
		}
		// The statement guarantees feasibility, which also guarantees that both
		// endpoints lie in the same original connected component.
		const int lca = lowest_common_ancestor(from, to);
		++upward[from];
		--upward[lca];
		++downward[to];
		--downward[lca];
	}

	string answer(road_count, 'B');
	for (auto it = order.rbegin(); it != order.rend(); ++it) {
		const int child = *it;
		const int above = tree_parent[child];
		if (above == -1) {
			continue;
		}

		int forced_from = -1;
		if (upward[child] > 0) {
			forced_from = child;
		} else if (downward[child] > 0) {
			forced_from = above;
		}

		if (forced_from != -1) {
			const int edge_id = parent_bridge[child];
			const int input_first_component =
				component_of[roads[edge_id].first];
			answer[edge_id] =
				(input_first_component == forced_from ? 'R' : 'L');
		}

		upward[above] += upward[child];
		downward[above] += downward[child];
	}

	cout << answer << '\n';
}
