#include <algorithm>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int room_count, tunnel_count;
	cin >> room_count >> tunnel_count;
	vector<long long> coins(room_count);
	for (long long &value : coins) {
		cin >> value;
	}

	vector<vector<int>> graph(room_count), reverse_graph(room_count);
	vector<pair<int, int>> edges;
	edges.reserve(tunnel_count);
	for (int edge = 0; edge < tunnel_count; ++edge) {
		int from, to;
		cin >> from >> to;
		--from;
		--to;
		graph[from].push_back(to);
		reverse_graph[to].push_back(from);
		edges.push_back({from, to});
	}

	// First Kosaraju pass: compute postorder without using the process call
	// stack.  A long directed path reaches the official recursion danger zone.
	vector<char> visited(room_count, false);
	vector<int> finish_order;
	finish_order.reserve(room_count);
	for (int start = 0; start < room_count; ++start) {
		if (visited[start]) {
			continue;
		}
		visited[start] = true;
		vector<pair<int, int>> stack{{start, 0}};
		while (!stack.empty()) {
			int vertex = stack.back().first;
			int &next_edge = stack.back().second;
			if (next_edge < static_cast<int>(graph[vertex].size())) {
				int neighbor = graph[vertex][next_edge++];
				if (!visited[neighbor]) {
					visited[neighbor] = true;
					stack.push_back({neighbor, 0});
				}
			} else {
				finish_order.push_back(vertex);
				stack.pop_back();
			}
		}
	}

	// Second pass: every flood fill on reversed edges is one SCC.  Once the
	// collector enters an SCC, it can visit every room there and take every coin.
	vector<int> component(room_count, -1);
	int component_count = 0;
	for (auto iterator = finish_order.rbegin(); iterator != finish_order.rend();
	     ++iterator) {
		int start = *iterator;
		if (component[start] != -1) {
			continue;
		}
		vector<int> stack{start};
		component[start] = component_count;
		while (!stack.empty()) {
			int vertex = stack.back();
			stack.pop_back();
			for (int neighbor : reverse_graph[vertex]) {
				if (component[neighbor] == -1) {
					component[neighbor] = component_count;
					stack.push_back(neighbor);
				}
			}
		}
		++component_count;
	}

	vector<long long> component_coins(component_count, 0);
	for (int room = 0; room < room_count; ++room) {
		component_coins[component[room]] += coins[room];
	}

	// Contracting all SCCs removes every directed cycle, leaving a DAG.  Parallel
	// condensation edges are harmless: they repeat the same max relaxation.
	vector<vector<int>> dag(component_count);
	vector<int> indegree(component_count, 0);
	for (const auto [from, to] : edges) {
		int from_component = component[from];
		int to_component = component[to];
		if (from_component != to_component) {
			dag[from_component].push_back(to_component);
			++indegree[to_component];
		}
	}

	queue<int> ready;
	vector<long long> best = component_coins;
	for (int id = 0; id < component_count; ++id) {
		if (indegree[id] == 0) {
			ready.push(id);
		}
	}

	long long answer = 0;
	while (!ready.empty()) {
		int current = ready.front();
		ready.pop();
		answer = max(answer, best[current]);
		for (int next : dag[current]) {
			// Arriving at next lets us collect its entire component exactly once.
			best[next] = max(best[next], best[current] + component_coins[next]);
			if (--indegree[next] == 0) {
				ready.push(next);
			}
		}
	}

	cout << answer << '\n';
}
