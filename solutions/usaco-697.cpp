#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>

using namespace std;

using int64 = long long;
using real = long double;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int floor_count;
    int64 cow_count;
    cin >> floor_count >> cow_count;

    vector<int64> work(floor_count);
    int64 maximum_work = 0;
    for (int64 &amount : work) {
        cin >> amount;
        maximum_work = max(maximum_work, amount);
    }

    // Every floor first receives one required cow.  The remaining cows are
    // extra improvements that we must distribute.
    const int64 required_extras = cow_count - floor_count;

    if (required_extras == 0) {
        real total = 0;
        for (int64 amount : work) {
            total += static_cast<real>(amount);
        }
        cout << llroundl(total) << '\n';
        return 0;
    }

    // Adding the (j+1)-st cow to a floor that currently has j cows saves
    //
    //     a/j - a/(j+1) = a / (j(j+1)).
    //
    // For a threshold lambda, this helper counts how many savings are at
    // least lambda.  We cap the total because the binary-search predicate only
    // cares whether the count reaches required_extras.
    auto count_improvements = [&](real lambda) -> int64 {
        int64 total = 0;

        for (int64 amount : work) {
            // Solve j(j+1) <= a/lambda for j.  Here j is exactly the number of
            // extra cows assigned to this floor.
            const real root =
                (sqrtl(1.0L + 4.0L * static_cast<real>(amount) / lambda) -
                 1.0L) /
                2.0L;

            int64 extras;
            if (root >= static_cast<real>(required_extras)) {
                extras = required_extras;
            } else {
                // A tiny upward nudge prevents an exact integer root from
                // falling just below that integer because of roundoff.
                extras = static_cast<int64>(floorl(root + 1e-18L));
            }

            total += extras;
            if (total >= required_extras) {
                return required_extras;
            }
        }

        return total;
    };

    // The largest first-cow-to-second-cow saving is at most maximum_work/2,
    // so maximum_work+1 is certainly above every useful threshold.
    real low = 0.0L;
    real high = static_cast<real>(maximum_work) + 1.0L;

    // Two hundred iterations are inexpensive (N <= 1e5) and give far more
    // precision than the problem's guaranteed distance from a half-integer.
    for (int iteration = 0; iteration < 200; ++iteration) {
        const real middle = (low + high) / 2.0L;
        if (count_improvements(middle) >= required_extras) {
            low = middle;
        } else {
            high = middle;
        }
    }

    // Use the converged boundary.  Depending on floating-point tie direction,
    // the implied allocation may include all or none of several equal boundary
    // improvements.  The Lagrangian correction below is valid from either side.
    int64 selected_extras = 0;
    real total_time = 0.0L;

    for (int64 amount : work) {
        const real root =
            (sqrtl(1.0L + 4.0L * static_cast<real>(amount) / high) - 1.0L) /
            2.0L;
        const int64 extras = min<int64>(
            required_extras,
            static_cast<int64>(floorl(root + 1e-18L))
        );

        selected_extras += extras;
        total_time += static_cast<real>(amount) /
                      static_cast<real>(extras + 1);
    }

    // Lagrangian correction: move from the implied count to the required count
    // at the threshold value.  The difference may be positive or negative.
    total_time -=
        static_cast<real>(required_extras - selected_extras) * high;

    cout << llroundl(total_time) << '\n';
}
