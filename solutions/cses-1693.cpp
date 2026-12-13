#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int level_count, teleporter_count;
	cin >> level_count >> teleporter_count;

	vector<vector<int>> graph(level_count + 1);
	vector<int> in_degree(level_count + 1, 0);
	vector<int> out_degree(level_count + 1, 0);
	for (int edge = 0; edge < teleporter_count; ++edge) {
		int from, to;
		cin >> from >> to;
		graph[from].push_back(to);
		++out_degree[from];
		++in_degree[to];
	}

	// In a directed Euler path, every middle visit pairs one incoming edge with
	// one outgoing edge.  Level 1 has one extra departure, and level n has one
	// extra arrival, because those are the required start and finish.
	bool degrees_are_valid = out_degree[1] == in_degree[1] + 1;
	degrees_are_valid &= in_degree[level_count] == out_degree[level_count] + 1;
	for (int level = 2; level < level_count; ++level) {
		degrees_are_valid &= in_degree[level] == out_degree[level];
	}
	if (!degrees_are_valid) {
		cout << "IMPOSSIBLE\n";
		return 0;
	}

	// Each directed teleporter occurs once in exactly one adjacency list, so an
	// index per vertex is enough to mark used edges.  No separate edge IDs are
	// needed here (unlike the undirected Mail Delivery problem).
	vector<int> next_edge(level_count + 1, 0);
	vector<int> stack{1};
	vector<int> reversed_path;
	reversed_path.reserve(teleporter_count + 1);

	// Hierholzer first builds trails and then splices cycles automatically while
	// backtracking.  Recording exhausted vertices therefore produces reverse
	// Euler order, which we reverse once at the end.
	while (!stack.empty()) {
		const int level = stack.back();
		if (next_edge[level] < static_cast<int>(graph[level].size())) {
			stack.push_back(graph[level][next_edge[level]++]);
		} else {
			reversed_path.push_back(level);
			stack.pop_back();
		}
	}

	reverse(reversed_path.begin(), reversed_path.end());

	// Degree equations do not rule out a disconnected group of teleporters.
	// Length m+1 proves every edge was used; endpoint checks enforce the game's
	// required direction even if malformed input somehow passed earlier tests.
	if (static_cast<int>(reversed_path.size()) != teleporter_count + 1 ||
	    reversed_path.front() != 1 || reversed_path.back() != level_count) {
		cout << "IMPOSSIBLE\n";
		return 0;
	}

	for (const int level : reversed_path) {
		cout << level << ' ';
	}
	cout << '\n';
}
