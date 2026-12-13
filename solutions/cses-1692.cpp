#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int substring_length;
	cin >> substring_length;

	// A node is the last n-1 bits we have written.  Appending 0 or 1 creates
	// one length-n string, so every possible string is exactly one directed
	// edge of this graph.  There are 2^(n-1) nodes and two outgoing edges each.
	const int node_count = 1 << (substring_length - 1);
	const int node_mask = node_count - 1;

	// next_bit[v] is both an adjacency pointer and an edge-used marker:
	// 0 means neither outgoing edge was used, 1 means only bit 0 was used,
	// and 2 means both were used.  This avoids building an explicit edge list.
	vector<int> next_bit(node_count, 0);

	// Hierholzer's algorithm keeps walking unused edges.  A vertex is added to
	// the final Euler tour only when it has no edge left.  We also save the bit
	// on each stack edge, because those edge labels are the answer we need.
	vector<int> node_stack{0};
	vector<char> incoming_bit;
	string reversed_edge_labels;
	reversed_edge_labels.reserve(1 << substring_length);

	while (!node_stack.empty()) {
		const int node = node_stack.back();
		if (next_bit[node] < 2) {
			const int bit = next_bit[node]++;
			// Mask after adding the bit.  That order also handles n=1, where the
			// suffix has zero bits and both labeled loops return to node zero.
			const int next_node = ((node << 1) | bit) & node_mask;
			node_stack.push_back(next_node);
			incoming_bit.push_back(static_cast<char>('0' + bit));
		} else {
			// Backtracking records the tour in reverse order.  The bottom stack
			// vertex has no incoming edge, so it contributes no bit.
			node_stack.pop_back();
			if (!incoming_bit.empty()) {
				reversed_edge_labels.push_back(incoming_bit.back());
				incoming_bit.pop_back();
			}
		}
	}

	reverse(reversed_edge_labels.begin(), reversed_edge_labels.end());

	// The Euler tour supplies one new bit per length-n substring.  Its starting
	// node contributes the first n-1 zeroes.  Total length is 2^n+n-1, which is
	// the smallest possible because 2^n distinct windows must all appear.
	cout << string(substring_length - 1, '0') << reversed_edge_labels << '\n';
}
