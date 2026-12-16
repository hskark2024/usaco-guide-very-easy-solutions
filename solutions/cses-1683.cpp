#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int planet_count, route_count;
	cin >> planet_count >> route_count;
	vector<vector<int>> graph(planet_count), reverse_graph(planet_count);
	for (int edge = 0; edge < route_count; ++edge) {
		int from, to;
		cin >> from >> to;
		--from;
		--to;
		graph[from].push_back(to);
		reverse_graph[to].push_back(from);
	}

	// Kosaraju's first pass records vertices when every outgoing edge has
	// already been explored.  The explicit (vertex, next-edge) stack exactly
	// simulates recursive DFS while remaining safe on a 100,000-vertex chain.
	vector<char> visited(planet_count, false);
	vector<int> finish_order;
	finish_order.reserve(planet_count);
	for (int start = 0; start < planet_count; ++start) {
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

	// Processing the reverse graph in decreasing finish time grows precisely
	// one strongly connected component at a time.  No reverse-graph edge can
	// escape into an unassigned component during this flood fill.
	vector<int> kingdom(planet_count, -1);
	int kingdom_count = 0;
	for (auto iterator = finish_order.rbegin(); iterator != finish_order.rend();
	     ++iterator) {
		int start = *iterator;
		if (kingdom[start] != -1) {
			continue;
		}
		vector<int> stack{start};
		kingdom[start] = kingdom_count;
		while (!stack.empty()) {
			int vertex = stack.back();
			stack.pop_back();
			for (int neighbor : reverse_graph[vertex]) {
				if (kingdom[neighbor] == -1) {
					kingdom[neighbor] = kingdom_count;
					stack.push_back(neighbor);
				}
			}
		}
		++kingdom_count;
	}

	cout << kingdom_count << '\n';
	for (int planet = 0; planet < planet_count; ++planet) {
		cout << kingdom[planet] + 1
		     << (planet + 1 == planet_count ? '\n' : ' ');
	}
}
