#include <functional>
#include <iostream>
#include <queue>
#include <vector>

using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int day_count;
	cin >> day_count;

	// Every heap entry is a price that can serve as the buy side of a future
	// transaction.  Reinserting a sale price is the important "undo" option:
	// a later sale can replace today's sale without losing earlier profit.
	priority_queue<int, vector<int>, greater<int>> candidate_buys;
	long long maximum_profit = 0;

	for (int day = 0; day < day_count; ++day) {
		int price;
		cin >> price;

		// Doing nothing can be viewed as buying and selling at today's price, so
		// today's price is always a legal future candidate.
		candidate_buys.push(price);

		// Pair today's sale with the cheapest compatible earlier candidate.
		// When both prices are equal, the added profit is zero and the same
		// multiset is restored, so no special branch is necessary.
		const int cheapest = candidate_buys.top();
		candidate_buys.pop();
		maximum_profit += static_cast<long long>(price) - cheapest;

		// Keep the current price once more.  If a later price is better, using
		// this copy changes (price - cheapest) into
		// (price - cheapest) + (later - price) = later - cheapest.
		candidate_buys.push(price);
	}

	cout << maximum_profit << '\n';
}
