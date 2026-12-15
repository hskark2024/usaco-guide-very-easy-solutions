#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int junction_count, street_count;
	cin >> junction_count >> street_count;

	// Every undirected street is stored twice, but both copies carry the same
	// ID.  That lets the traversal cross a street from either endpoint while
	// still marking the physical street exactly once.
	vector<vector<pair<int, int>>> graph(junction_count + 1);
	vector<int> degree(junction_count + 1, 0);
	for (int edge_id = 0; edge_id < street_count; ++edge_id) {
		int first, second;
		cin >> first >> second;
		graph[first].push_back({second, edge_id});
		graph[second].push_back({first, edge_id});
		++degree[first];
		++degree[second];
	}

	// The statement promises that a cycle decomposition exists.  Such a
	// decomposition gives every junction even degree.  Keep this defensive
	// check so malformed input cannot make the later Euler traversal misleading.
	for (int junction = 1; junction <= junction_count; ++junction) {
		if (degree[junction] % 2 != 0) {
			return 0;
		}
	}

	// Find one Euler circuit containing all streets.  Recursion is avoided
	// because both N and M may be 500,000, which is far beyond a safe call stack.
	vector<bool> used(street_count, false);
	vector<int> next_edge(junction_count + 1, 0);
	vector<int> traversal_stack{1};
	vector<int> reversed_euler;
	reversed_euler.reserve(street_count + 1);

	while (!traversal_stack.empty()) {
		const int junction = traversal_stack.back();
		int &pointer = next_edge[junction];
		while (pointer < static_cast<int>(graph[junction].size()) &&
		       used[graph[junction][pointer].second]) {
			++pointer;
		}

		if (pointer == static_cast<int>(graph[junction].size())) {
			// No unused street remains here, so this vertex belongs next in the
			// reverse of Hierholzer's final circuit.
			reversed_euler.push_back(junction);
			traversal_stack.pop_back();
		} else {
			const auto [neighbor, edge_id] = graph[junction][pointer++];
			if (!used[edge_id]) {
				used[edge_id] = true;
				traversal_stack.push_back(neighbor);
			}
		}
	}

	// Connectivity plus even degrees should make this true.  The size check is
	// an inexpensive certificate that every input street entered the circuit.
	if (static_cast<int>(reversed_euler.size()) != street_count + 1) {
		return 0;
	}
	reverse(reversed_euler.begin(), reversed_euler.end());

	// The Euler circuit may revisit a junction, while each requested postman
	// tour may not.  Maintain the current suffix with no repeated vertices.  A
	// repeated vertex closes a simple cycle: print that suffix, remove its inner
	// vertices, and continue from the shared closing vertex.
	vector<int> simple_path;
	vector<int> position(junction_count + 1, -1);
	simple_path.reserve(junction_count);
	simple_path.push_back(reversed_euler.front());
	position[reversed_euler.front()] = 0;

	for (int index = 1; index <= street_count; ++index) {
		const int junction = reversed_euler[index];
		if (position[junction] == -1) {
			position[junction] = static_cast<int>(simple_path.size());
			simple_path.push_back(junction);
			continue;
		}

		const int cycle_start = position[junction];
		for (int path_index = cycle_start;
		     path_index < static_cast<int>(simple_path.size()); ++path_index) {
			if (path_index > cycle_start) {
				cout << ' ';
			}
			cout << simple_path[path_index];
		}
		cout << '\n';

		// The repeated junction stays as the new suffix endpoint.  Every later
		// vertex is removed from the active-path lookup before shrinking.
		for (int path_index = cycle_start + 1;
		     path_index < static_cast<int>(simple_path.size()); ++path_index) {
			position[simple_path[path_index]] = -1;
		}
		simple_path.resize(cycle_start + 1);
	}
}
