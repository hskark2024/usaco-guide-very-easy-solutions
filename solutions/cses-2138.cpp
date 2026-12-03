#include <bitset>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

// CSES 2138 - Reachable Nodes
//
// A row contains one bit for every possible destination.  50,000 squared
// bits use about 298 MiB, which fits under this problem's 512 MiB limit.
// Keeping the table global places it in static storage instead of on the
// much smaller call stack.
constexpr int MAX_N = 50'000;
static bitset<MAX_N> reachable[MAX_N];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int node_count, edge_count;
    cin >> node_count >> edge_count;

    vector<vector<int>> graph(node_count);
    vector<int> indegree(node_count, 0);

    for (int edge = 0; edge < edge_count; ++edge) {
        int from, to;
        cin >> from >> to;
        --from;
        --to;
        graph[from].push_back(to);
        ++indegree[to];
    }

    // Kahn's algorithm gives a topological order.  The statement guarantees
    // a DAG, so every vertex will appear in this order exactly once.
    queue<int> ready;
    for (int node = 0; node < node_count; ++node) {
        if (indegree[node] == 0) {
            ready.push(node);
        }
    }

    vector<int> order;
    order.reserve(node_count);

    while (!ready.empty()) {
        const int node = ready.front();
        ready.pop();
        order.push_back(node);

        for (const int next : graph[node]) {
            if (--indegree[next] == 0) {
                ready.push(next);
            }
        }
    }

    // A node always reaches itself, even when it has no outgoing edges.
    for (int node = 0; node < node_count; ++node) {
        reachable[node].set(node);
    }

    // Process sinks before their predecessors.  If node -> next, then every
    // destination reachable from next is also reachable from node.  Bitset OR
    // performs all of those Boolean DP transitions 64-ish bits at a time.
    for (int index = node_count - 1; index >= 0; --index) {
        const int node = order[index];
        for (const int next : graph[node]) {
            reachable[node] |= reachable[next];
        }
    }

    for (int node = 0; node < node_count; ++node) {
        if (node != 0) {
            cout << ' ';
        }
        cout << reachable[node].count();
    }
    cout << '\n';
}
