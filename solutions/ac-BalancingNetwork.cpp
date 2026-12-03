#include <bitset>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// AtCoder AGC041 E - Balancing Network, T = 1 subtask
//
// possible[start][finish] is true when SOME setting of the already processed
// suffix can send a token from `start` to `finish`.  There are 50,000 rows of
// 50,000 bits, or about 298 MiB, which fits the original 1024 MiB limit.
constexpr int MAX_N = 50'000;
static bitset<MAX_N> possible[MAX_N];

struct Balancer {
    int upper;
    int lower;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int wire_count, balancer_count, task_type;
    cin >> wire_count >> balancer_count >> task_type;

    vector<Balancer> balancers(balancer_count);
    for (Balancer &balancer : balancers) {
        cin >> balancer.upper >> balancer.lower;
        --balancer.upper;
        --balancer.lower;
    }

    // This repository entry intentionally solves the Easy T=1 subtask named
    // by USACO Guide.  It does not claim the separate T=2 subtask.
    if (task_type != 1) {
        cout << -1 << '\n';
        return 0;
    }

    // With no balancers in the suffix, a token finishes on its start wire.
    for (int wire = 0; wire < wire_count; ++wire) {
        possible[wire].set(wire);
    }

    // Add balancers from right to left.  At (x,y), we may point y -> x or
    // x -> y.  Therefore either starting endpoint can use every destination
    // that was possible from x OR from y in the old suffix.
    for (int index = balancer_count - 1; index >= 0; --index) {
        const int upper = balancers[index].upper;
        const int lower = balancers[index].lower;

        possible[upper] |= possible[lower];
        possible[lower] = possible[upper];
    }

    // A uniform destination must be possible from every starting wire.
    // Intersecting all rows finds every candidate destination simultaneously.
    bitset<MAX_N> common_destination;
    common_destination.set();
    for (int wire = 0; wire < wire_count; ++wire) {
        common_destination &= possible[wire];
    }

    int destination = -1;
    for (int wire = 0; wire < wire_count; ++wire) {
        if (common_destination.test(wire)) {
            destination = wire;
            break;
        }
    }

    if (destination == -1) {
        cout << -1 << '\n';
        return 0;
    }

    // Re-run the right-to-left reasoning for this one destination, now also
    // recording a single shared setting.  can_finish[i] describes whether a
    // token on wire i can reach `destination` through the current suffix.
    vector<char> can_finish(wire_count, false);
    can_finish[destination] = true;
    string answer(balancer_count, '^');

    for (int index = balancer_count - 1; index >= 0; --index) {
        const int upper = balancers[index].upper;
        const int lower = balancers[index].lower;
        const bool upper_works = can_finish[upper];
        const bool lower_works = can_finish[lower];

        if (upper_works && !lower_works) {
            // '^' sends a token from the lower wire up to the working suffix.
            answer[index] = '^';
        } else if (!upper_works && lower_works) {
            // 'v' sends a token from the upper wire down to the working suffix.
            answer[index] = 'v';
        } else {
            // When both endpoints agree, either direction preserves the fact
            // that both can (or both cannot yet) reach the target.
            answer[index] = '^';
        }

        const bool either_works = upper_works || lower_works;
        can_finish[upper] = either_works;
        can_finish[lower] = either_works;
    }

    // The common-destination intersection guarantees every entry is true now.
    cout << answer << '\n';
}
