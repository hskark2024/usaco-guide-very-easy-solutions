#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

namespace {

constexpr int ALPHABET_SIZE = 62;
constexpr int STATE_COUNT = ALPHABET_SIZE * ALPHABET_SIZE;

int encode_character(char value) {
	if ('0' <= value && value <= '9') {
		return value - '0';
	}
	if ('A' <= value && value <= 'Z') {
		return 10 + value - 'A';
	}
	return 36 + value - 'a';
}

char decode_character(int value) {
	if (value < 10) {
		return static_cast<char>('0' + value);
	}
	if (value < 36) {
		return static_cast<char>('A' + value - 10);
	}
	return static_cast<char>('a' + value - 36);
}

int encode_pair(char first, char second) {
	return encode_character(first) * ALPHABET_SIZE + encode_character(second);
}

}  // namespace

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int fragment_count;
	cin >> fragment_count;

	// A fragment xyz becomes a directed edge xy -> yz.  Then arranging every
	// fragment once is precisely the problem of finding a directed Euler trail.
	vector<vector<int>> graph(STATE_COUNT);
	vector<int> in_degree(STATE_COUNT, 0);
	vector<int> out_degree(STATE_COUNT, 0);
	for (int index = 0; index < fragment_count; ++index) {
		string fragment;
		cin >> fragment;
		const int from = encode_pair(fragment[0], fragment[1]);
		const int to = encode_pair(fragment[1], fragment[2]);
		graph[from].push_back(to);
		++out_degree[from];
		++in_degree[to];
	}

	// A directed Euler trail has either one start with out=in+1 and one end
	// with in=out+1, or every used vertex is balanced (an Euler circuit).
	int start = -1;
	int end = -1;
	bool degree_pattern_is_valid = true;
	for (int state = 0; state < STATE_COUNT; ++state) {
		const int difference = out_degree[state] - in_degree[state];
		if (difference == 1) {
			if (start != -1) {
				degree_pattern_is_valid = false;
			}
			start = state;
		} else if (difference == -1) {
			if (end != -1) {
				degree_pattern_is_valid = false;
			}
			end = state;
		} else if (difference != 0) {
			degree_pattern_is_valid = false;
		}
	}

	// Exactly one unbalanced endpoint without the other is also impossible.
	if ((start == -1) != (end == -1)) {
		degree_pattern_is_valid = false;
	}
	if (!degree_pattern_is_valid) {
		cout << "NO\n";
		return 0;
	}

	// A circuit may begin at any state that owns an edge.  At least one edge
	// exists because the statement guarantees fragment_count >= 1.
	if (start == -1) {
		for (int state = 0; state < STATE_COUNT; ++state) {
			if (!graph[state].empty()) {
				start = state;
				break;
			}
		}
	}

	// Iterative Hierholzer consumes each stored edge once.  Popping from the
	// adjacency vectors is safe even when identical fragments create parallel
	// edges, because every vector entry represents a separate paper fragment.
	vector<int> stack{start};
	vector<int> reversed_route;
	reversed_route.reserve(fragment_count + 1);
	while (!stack.empty()) {
		const int state = stack.back();
		if (!graph[state].empty()) {
			const int next_state = graph[state].back();
			graph[state].pop_back();
			stack.push_back(next_state);
		} else {
			reversed_route.push_back(state);
			stack.pop_back();
		}
	}

	// Degree conditions alone do not rule out a disconnected group of edges.
	// Using all n edges must produce exactly n+1 states, so this size check is
	// the final connectivity certificate.
	if (static_cast<int>(reversed_route.size()) != fragment_count + 1) {
		cout << "NO\n";
		return 0;
	}
	reverse(reversed_route.begin(), reversed_route.end());

	string password;
	password.reserve(fragment_count + 2);
	password.push_back(decode_character(reversed_route[0] / ALPHABET_SIZE));
	password.push_back(decode_character(reversed_route[0] % ALPHABET_SIZE));
	for (int index = 1; index <= fragment_count; ++index) {
		// Consecutive pair-states overlap in one character.  Appending only the
		// second character of each next state rebuilds all length-three windows.
		password.push_back(
			decode_character(reversed_route[index] % ALPHABET_SIZE));
	}

	cout << "YES\n" << password << '\n';
}
