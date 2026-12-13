#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int crossing_count, street_count;
	cin >> crossing_count >> street_count;

	// Store an edge ID beside each endpoint.  An undirected street appears in
	// two adjacency lists, so the shared ID is how we consume it exactly once.
	vector<vector<pair<int, int>>> graph(crossing_count + 1);
	vector<int> degree(crossing_count + 1, 0);
	for (int edge_id = 0; edge_id < street_count; ++edge_id) {
		int first, second;
		cin >> first >> second;
		graph[first].push_back({second, edge_id});
		graph[second].push_back({first, edge_id});
		++degree[first];
		++degree[second];
	}

	// Entering an intermediate crossing uses one street and leaving uses a
	// second.  Since the route also ends where it starts, every degree must be
	// even.  This quick check also makes the Euler-circuit condition explicit.
	for (int crossing = 1; crossing <= crossing_count; ++crossing) {
		if (degree[crossing] % 2 != 0) {
			cout << "IMPOSSIBLE\n";
			return 0;
		}
	}

	vector<bool> used(street_count, false);
	vector<int> next_edge(crossing_count + 1, 0);
	vector<int> stack{1};
	vector<int> reversed_route;
	reversed_route.reserve(street_count + 1);

	// Iterative Hierholzer: keep taking an unused street.  When a crossing has
	// none left, its remaining suffix is finished, so move it to the answer.
	while (!stack.empty()) {
		const int crossing = stack.back();
		auto &pointer = next_edge[crossing];
		while (pointer < static_cast<int>(graph[crossing].size()) &&
		       used[graph[crossing][pointer].second]) {
			++pointer;
		}

		if (pointer == static_cast<int>(graph[crossing].size())) {
			reversed_route.push_back(crossing);
			stack.pop_back();
		} else {
			const auto [neighbor, edge_id] = graph[crossing][pointer++];
			if (!used[edge_id]) {
				used[edge_id] = true;
				stack.push_back(neighbor);
			}
		}
	}

	// Even degrees are insufficient if some streets lie in a component not
	// containing the post office.  A route of m+1 vertices certifies that every
	// one of the m streets was reached and consumed.
	if (static_cast<int>(reversed_route.size()) != street_count + 1) {
		cout << "IMPOSSIBLE\n";
		return 0;
	}

	reverse(reversed_route.begin(), reversed_route.end());
	for (const int crossing : reversed_route) {
		cout << crossing << ' ';
	}
	cout << '\n';
}
