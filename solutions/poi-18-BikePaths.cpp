#include <algorithm>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int intersection_count, path_count;
	cin >> intersection_count >> path_count;
	vector<vector<int>> graph(intersection_count), reverse_graph(intersection_count);
	vector<pair<int, int>> edges;
	edges.reserve(path_count);
	for (int edge = 0; edge < path_count; ++edge) {
		int from, to;
		cin >> from >> to;
		--from;
		--to;
		graph[from].push_back(to);
		reverse_graph[to].push_back(from);
		edges.push_back({from, to});
	}

	// Find a finishing order with an iterative DFS.  The graph can contain a
	// 50,000-vertex directed chain, so recursive DFS is unnecessarily risky.
	vector<char> visited(intersection_count, false);
	vector<int> finish_order;
	finish_order.reserve(intersection_count);
	for (int start = 0; start < intersection_count; ++start) {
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

	// Kosaraju's reverse pass groups intersections with identical reachability
	// outside the group: all vertices in one SCC can first visit the whole SCC.
	vector<int> component(intersection_count, -1);
	vector<int> component_size;
	for (auto iterator = finish_order.rbegin(); iterator != finish_order.rend();
	     ++iterator) {
		int start = *iterator;
		if (component[start] != -1) {
			continue;
		}
		int id = static_cast<int>(component_size.size());
		component_size.push_back(0);
		component[start] = id;
		vector<int> stack{start};
		while (!stack.empty()) {
			int vertex = stack.back();
			stack.pop_back();
			++component_size[id];
			for (int neighbor : reverse_graph[vertex]) {
				if (component[neighbor] == -1) {
					component[neighbor] = id;
					stack.push_back(neighbor);
				}
			}
		}
	}

	const int component_count = static_cast<int>(component_size.size());
	vector<vector<int>> dag(component_count);
	vector<int> indegree(component_count, 0);
	for (const auto [from, to] : edges) {
		int source = component[from];
		int destination = component[to];
		if (source != destination) {
			dag[source].push_back(destination);
			++indegree[destination];
		}
	}

	// Obtain a topological order of the SCC DAG.  The fairness promise means
	// there is at most one directed path between any two different components.
	// Consequently, the reachable sets below two outgoing neighbors are
	// disjoint; adding their sizes cannot double-count a later component.
	queue<int> ready;
	for (int id = 0; id < component_count; ++id) {
		if (indegree[id] == 0) {
			ready.push(id);
		}
	}
	vector<int> topological_order;
	topological_order.reserve(component_count);
	while (!ready.empty()) {
		int current = ready.front();
		ready.pop();
		topological_order.push_back(current);
		for (int next : dag[current]) {
			if (--indegree[next] == 0) {
				ready.push(next);
			}
		}
	}

	vector<int> reachable = component_size;
	for (auto iterator = topological_order.rbegin();
	     iterator != topological_order.rend(); ++iterator) {
		int current = *iterator;
		for (int next : dag[current]) {
			reachable[current] += reachable[next];
		}
	}

	for (int intersection = 0; intersection < intersection_count; ++intersection) {
		// The problem asks for other intersections, so exclude the start itself.
		cout << reachable[component[intersection]] - 1 << '\n';
	}
}
