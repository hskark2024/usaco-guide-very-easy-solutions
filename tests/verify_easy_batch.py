from bisect import bisect_left, insort
from collections import Counter
from collections import deque
from fractions import Fraction
from functools import lru_cache
from math import atan2, comb, floor, gcd, sqrt
from itertools import combinations, permutations, product
from pathlib import Path
import heapq
import random
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "tests" / "build"
RNG = random.Random(20260903)


def run(stem: str, input_text: str) -> str:
    result = subprocess.run(
        [str(BUILD / stem)],
        input=input_text,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def verify_static_rmq() -> None:
    for _ in range(250):
        n = RNG.randint(1, 35)
        q = RNG.randint(1, 80)
        values = [RNG.randint(0, 100) for _ in range(n)]
        queries = []
        expected = []
        for _ in range(q):
            left = RNG.randrange(n)
            right = RNG.randint(left + 1, n)
            queries.append((left, right))
            expected.append(min(values[left:right]))
        input_text = (
            f"{n} {q}\n"
            + " ".join(map(str, values))
            + "\n"
            + "".join(f"{left} {right}\n" for left, right in queries)
        )
        actual = list(map(int, run("ys-StaticRMQ", input_text).split()))
        assert actual == expected


def verify_angle_sort() -> None:
    for _ in range(250):
        n = RNG.randint(1, 60)
        points = [
            (RNG.randint(-25, 25), RNG.randint(-25, 25)) for _ in range(n)
        ]
        input_text = f"{n}\n" + "".join(f"{x} {y}\n" for x, y in points)
        tokens = list(map(int, run("ys-SortPointsByArgument", input_text).split()))
        actual = list(zip(tokens[::2], tokens[1::2]))
        assert Counter(actual) == Counter(points)
        angles = [0.0 if point == (0, 0) else atan2(point[1], point[0]) for point in actual]
        assert all(a <= b + 1e-12 for a, b in zip(angles, angles[1:]))


def verify_depq() -> None:
    for _ in range(250):
        initial = sorted(RNG.randint(-30, 30) for _ in range(RNG.randint(0, 25)))
        model = initial.copy()
        operations = []
        expected = []
        for _ in range(RNG.randint(1, 100)):
            if not model or RNG.random() < 0.55:
                value = RNG.randint(-30, 30)
                operations.append(f"0 {value}")
                insort(model, value)
            elif RNG.random() < 0.5:
                operations.append("1")
                expected.append(model.pop(0))
            else:
                operations.append("2")
                expected.append(model.pop())
        input_text = (
            f"{len(initial)} {len(operations)}\n"
            + (" ".join(map(str, initial)) + "\n" if initial else "\n")
            + "\n".join(operations)
            + "\n"
        )
        actual = list(map(int, run("ys-DEPQ", input_text).split()))
        assert actual == expected


def verify_binomial_coefficients() -> None:
    queries = [(a, b) for a in range(31) for b in range(a + 1)]
    input_text = str(len(queries)) + "\n" + "".join(
        f"{a} {b}\n" for a, b in queries
    )
    actual = list(map(int, run("cses-1079", input_text).split()))

    expected = []
    for a, b in queries:
        row = [1]
        for _ in range(a):
            row = [1] + [row[i - 1] + row[i] for i in range(1, len(row))] + [1]
        expected.append(row[b])
    assert actual == expected


def verify_distributing_apples() -> None:
    def enumerate_distributions(children: int, apples: int) -> int:
        return sum(
            sum(shares) == apples
            for shares in product(range(apples + 1), repeat=children)
        )

    for children in range(1, 6):
        for apples in range(1, 7):
            actual = int(run("cses-1716", f"{children} {apples}\n"))
            assert actual == enumerate_distributions(children, apples)


def verify_candy_lottery() -> None:
    for children in range(1, 5):
        for maximum in range(1, 7):
            outcomes = list(product(range(1, maximum + 1), repeat=children))
            expected = sum(max(outcome) for outcome in outcomes) / len(outcomes)
            actual = float(run("cses-1727", f"{children} {maximum}\n"))
            assert abs(actual - expected) <= 0.5e-6 + 1e-12


def verify_creating_strings_ii() -> None:
    # These short cases cover one copy, all-equal letters, all-distinct
    # letters, and several independent repeated-frequency groups.
    for letters in ("a", "aaaa", "abcd", "aabb", "aabac", "aabbcc", "aaabbc"):
        expected = len(set(permutations(letters)))
        actual = int(run("cses-1715", letters + "\n"))
        assert actual == expected


def verify_almost_identity_permutations() -> None:
    # Exhaustively generate the entire permutation space for small n. This
    # independently checks the subtle requirement that selected moved slots
    # must form a derangement instead of an arbitrary permutation.
    for n in range(4, 9):
        mismatch_histogram = [0] * (n + 1)
        for permutation in permutations(range(n)):
            mismatches = sum(value != index for index, value in enumerate(permutation))
            mismatch_histogram[mismatches] += 1

        for k in range(1, 5):
            expected = sum(mismatch_histogram[: k + 1])
            actual = int(run("cf-888D", f"{n} {k}\n"))
            assert actual == expected


def verify_close_tuples() -> None:
    # Direct combination enumeration is slow on large arrays but is an ideal
    # oracle for these deterministic small random cases.
    for _ in range(300):
        n = RNG.randint(1, 10)
        tuple_size = RNG.randint(1, n)
        allowed_difference = RNG.randint(1, n)
        values = [RNG.randint(1, n) for _ in range(n)]

        expected = 0
        for picked_indices in combinations(range(n), tuple_size):
            picked_values = [values[index] for index in picked_indices]
            expected += max(picked_values) - min(picked_values) <= allowed_difference

        input_text = (
            f"1\n{n} {tuple_size} {allowed_difference}\n"
            + " ".join(map(str, values))
            + "\n"
        )
        actual = int(run("cf-1462E2", input_text))
        assert actual == expected


def verify_exponentiation_ii() -> None:
    modulus = 1_000_000_007

    # Small exact towers form an independent oracle: Python constructs b^c
    # first, while the C++ solution must reduce that exponent safely.
    queries = [
        (a, b, c)
        for a in range(8)
        for b in range(6)
        for c in range(6)
    ]
    input_text = str(len(queries)) + "\n" + "".join(
        f"{a} {b} {c}\n" for a, b, c in queries
    )
    actual = list(map(int, run("cses-1712", input_text).split()))
    expected = [pow(a, pow(b, c), modulus) for a, b, c in queries]
    assert actual == expected


def verify_santas_bot() -> None:
    modulus = 998_244_353

    for _ in range(250):
        child_count = RNG.randint(1, 7)
        lists = []
        for _ in range(child_count):
            item_count = RNG.randint(1, 6)
            lists.append(RNG.sample(range(1, 9), item_count))

        # Enumerate the three random decisions directly as rational numbers.
        # Each valid (x, y, z) path has probability 1/(n*k_x*n).
        probability = Fraction(0, 1)
        wanted_sets = [set(items) for items in lists]
        for first_child, items in enumerate(lists):
            for item in items:
                for recipient in range(child_count):
                    if item in wanted_sets[recipient]:
                        probability += Fraction(
                            1, child_count * len(lists[first_child]) * child_count
                        )

        expected = (
            probability.numerator
            * pow(probability.denominator, modulus - 2, modulus)
            % modulus
        )
        input_text = str(child_count) + "\n" + "".join(
            f"{len(items)} {' '.join(map(str, items))}\n" for items in lists
        )
        actual = int(run("cf-1279D", input_text))
        assert actual == expected


def verify_and_array() -> None:
    modulus = 1_000_000_007

    def compute_and_array(values: list[int]) -> list[int]:
        result = []
        for length in range(1, len(values) + 1):
            total = 0
            for selected in combinations(values, length):
                current = selected[0]
                for value in selected[1:]:
                    current &= value
                total = (total + current) % modulus
            result.append(total)
        return result

    cases = []
    for _ in range(180):
        n = RNG.randint(1, 8)
        cases.append([RNG.randrange(1 << 7) for _ in range(n)])

    encoded_cases = [compute_and_array(values) for values in cases]
    input_text = str(len(cases)) + "\n" + "".join(
        f"{len(values)}\n{' '.join(map(str, encoded))}\n"
        for values, encoded in zip(cases, encoded_cases)
    )

    output_lines = run("cf-2211D", input_text).strip().splitlines()
    assert len(output_lines) == len(cases)
    for source, expected_b, line in zip(cases, encoded_cases, output_lines):
        reconstructed = list(map(int, line.split()))
        assert len(reconstructed) == len(source)
        assert all(0 <= value < (1 << 29) for value in reconstructed)
        assert compute_and_array(reconstructed) == expected_b


def verify_exponentiation() -> None:
    modulus = 1_000_000_007
    queries = [(a, b) for a in range(13) for b in range(18)]
    queries += [
        (0, 0),
        (0, 1_000_000_000),
        (1_000_000_000, 1_000_000_000),
        (999_999_937, 987_654_321),
    ]
    input_text = str(len(queries)) + "\n" + "".join(
        f"{base} {exponent}\n" for base, exponent in queries
    )
    actual = list(map(int, run("cses-1095", input_text).split()))
    expected = [pow(base, exponent, modulus) for base, exponent in queries]
    assert actual == expected


def verify_counting_divisors() -> None:
    values = list(range(1, 2001))
    input_text = str(len(values)) + "\n" + "\n".join(map(str, values)) + "\n"
    actual = list(map(int, run("cses-1713", input_text).split()))
    expected = [
        sum(value % divisor == 0 for divisor in range(1, value + 1))
        for value in values
    ]
    assert actual == expected


def verify_div_game() -> None:
    def prime_powers_up_to(limit: int) -> list[int]:
        powers = []
        for prime in range(2, limit + 1):
            if any(
                prime % divisor == 0
                for divisor in range(2, int(prime**0.5) + 1)
            ):
                continue
            power = prime
            while power <= limit:
                powers.append(power)
                power *= prime
        return powers

    for original in range(1, 81):
        possible_powers = prime_powers_up_to(original)

        @lru_cache(maxsize=None)
        def brute(current: int, used_mask: int) -> int:
            best = 0
            for index, power in enumerate(possible_powers):
                if used_mask & (1 << index) or current % power != 0:
                    continue
                best = max(
                    best,
                    1 + brute(current // power, used_mask | (1 << index)),
                )
            return best

        actual = int(run("ac-DivGame", f"{original}\n"))
        assert actual == brute(original, 0)


def verify_product_one_modulo_n() -> None:
    for modulus in range(2, 101):
        output = list(map(int, run("cf-1514C", f"{modulus}\n").split()))
        printed_size = output[0]
        selected = output[1:]

        assert printed_size == len(selected)
        assert selected == sorted(set(selected))
        assert all(1 <= value < modulus for value in selected)

        product_modulo_n = 1
        for value in selected:
            product_modulo_n = product_modulo_n * value % modulus
        assert product_modulo_n == 1

        units = [
            value
            for value in range(1, modulus)
            if __import__("math").gcd(value, modulus) == 1
        ]
        all_units_product = 1
        for value in units:
            all_units_product = all_units_product * value % modulus
        expected_size = len(units) - (all_units_product != 1)
        assert printed_size == expected_size

        # For tiny moduli, independently enumerate every subset and prove no
        # larger valid selection exists.
        if modulus <= 12:
            brute_best = 0
            for mask in range(1 << (modulus - 1)):
                product = 1
                picked = 0
                for offset in range(modulus - 1):
                    if mask & (1 << offset):
                        product = product * (offset + 1) % modulus
                        picked += 1
                if product == 1:
                    brute_best = max(brute_best, picked)
            assert printed_size == brute_best


def verify_power_products() -> None:
    def is_perfect_kth_power(value: int, power: int) -> bool:
        candidate = 1
        while candidate**power < value:
            candidate += 1
        return candidate**power == value

    for _ in range(350):
        size = RNG.randint(2, 12)
        power = RNG.randint(2, 6)
        values = [RNG.randint(1, 50) for _ in range(size)]
        expected = sum(
            is_perfect_kth_power(values[left] * values[right], power)
            for left in range(size)
            for right in range(left + 1, size)
        )
        input_text = f"{size} {power}\n" + " ".join(map(str, values)) + "\n"
        actual = int(run("cf-1225D", input_text))
        assert actual == expected


def verify_diluc_and_kaeya() -> None:
    def same_ratio(left: str, right: str) -> bool:
        left_d = left.count("D")
        left_k = len(left) - left_d
        right_d = right.count("D")
        right_k = len(right) - right_d
        return left_d * right_k == left_k * right_d

    def brute_prefix(prefix: str) -> int:
        if len(prefix) == 1:
            return 1
        best = 1
        for cuts in range(1 << (len(prefix) - 1)):
            pieces = []
            start = 0
            for index in range(len(prefix) - 1):
                if cuts & (1 << index):
                    pieces.append(prefix[start : index + 1])
                    start = index + 1
            pieces.append(prefix[start:])
            if all(same_ratio(pieces[0], piece) for piece in pieces[1:]):
                best = max(best, len(pieces))
        return best

    cases = [
        "".join(RNG.choice("DK") for _ in range(RNG.randint(1, 10)))
        for _ in range(220)
    ]
    input_text = str(len(cases)) + "\n" + "".join(
        f"{len(case)}\n{case}\n" for case in cases
    )
    output_lines = run("cf-1536C", input_text).strip().splitlines()
    assert len(output_lines) == len(cases)
    for case, output_line in zip(cases, output_lines):
        actual = list(map(int, output_line.split()))
        expected = [brute_prefix(case[:end]) for end in range(1, len(case) + 1)]
        assert actual == expected


def verify_euler_totient() -> None:
    # GCD enumeration is deliberately independent of the sieve formula used by
    # the solution.  It checks every candidate for each small n directly.
    values = list(range(1, 501))
    input_text = str(len(values)) + "\n" + "\n".join(map(str, values)) + "\n"
    actual = list(map(int, run("spoj-etm", input_text).split()))
    expected = [
        sum(gcd(candidate, value) == 1 for candidate in range(1, value + 1))
        for value in values
    ]
    assert actual == expected


def verify_permutation_rounds() -> None:
    def first_reset_round(permutation: list[int]) -> int:
        # Move each labeled element according to the permutation until the full
        # arrangement returns.  This simulates the statement rather than using
        # cycle lengths or an LCM, which makes it a useful independent oracle.
        positions = list(range(len(permutation)))
        rounds = 0
        while True:
            positions = [permutation[position] for position in positions]
            rounds += 1
            if positions == list(range(len(permutation))):
                return rounds

    for size in range(1, 9):
        cases = []
        if size <= 7:
            # Full enumeration is affordable through seven positions.
            cases.extend(permutations(range(size)))
        else:
            # Eight factorial cases would dominate the suite, so use a fixed
            # random sample plus identity and one full cycle.
            cases.extend([tuple(range(size)), tuple(range(1, size)) + (0,)])
            for _ in range(300):
                values = list(range(size))
                RNG.shuffle(values)
                cases.append(tuple(values))

        for permutation in cases:
            input_text = (
                f"{size}\n"
                + " ".join(str(destination + 1) for destination in permutation)
                + "\n"
            )
            actual = int(run("cses-3398", input_text))
            assert actual == first_reset_round(list(permutation))


def verify_playing_with_gcd() -> None:
    limits = list(range(0, 181))
    input_text = str(len(limits)) + "\n" + "\n".join(map(str, limits)) + "\n"
    output_lines = run("spoj-najpwg", input_text).strip().splitlines()
    assert len(output_lines) == len(limits)

    for case_number, (limit, line) in enumerate(zip(limits, output_lines), 1):
        expected = sum(
            gcd(left, right) > 1
            for right in range(1, limit + 1)
            for left in range(1, right + 1)
        )
        assert line == f"Case {case_number}: {expected}"


def verify_frog_one() -> None:
    def enumerate_routes(heights: list[int]) -> int:
        # Enumerate both legal next jumps recursively.  Unlike the submitted
        # bottom-up recurrence, this oracle explores complete routes directly.
        @lru_cache(maxsize=None)
        def brute(stone: int) -> int:
            if stone == len(heights) - 1:
                return 0
            answers = []
            for jump in (1, 2):
                destination = stone + jump
                if destination < len(heights):
                    answers.append(
                        abs(heights[stone] - heights[destination])
                        + brute(destination)
                    )
            return min(answers)

        return brute(0)

    cases = [
        [10, 10],
        [10, 100, 10],
        [10, 30, 40, 20],
        [30, 10, 60, 10, 60, 50],
    ]
    for _ in range(240):
        size = RNG.randint(2, 14)
        cases.append([RNG.randint(1, 50) for _ in range(size)])

    for heights in cases:
        input_text = f"{len(heights)}\n{' '.join(map(str, heights))}\n"
        actual = int(run("ac-frog1", input_text))
        assert actual == enumerate_routes(heights)


def verify_mortal_kombat_tower() -> None:
    def enumerate_sessions(bosses: list[int]) -> int:
        # Recursive enumeration independently tries every sequence of session
        # sizes.  The Boolean says whether the friend owns the next session.
        @lru_cache(maxsize=None)
        def brute(defeated: int, friend_turn: bool) -> int:
            if defeated == len(bosses):
                return 0
            best = len(bosses) + 1
            for take in (1, 2):
                if defeated + take > len(bosses):
                    continue
                cost = sum(bosses[defeated : defeated + take]) if friend_turn else 0
                best = min(best, cost + brute(defeated + take, not friend_turn))
            return best

        return brute(0, True)

    cases = [[0], [1], [1, 1, 1, 1, 1, 1], [1, 0, 1, 1, 0, 1, 1, 1]]
    for _ in range(350):
        size = RNG.randint(1, 15)
        cases.append([RNG.randint(0, 1) for _ in range(size)])

    input_text = str(len(cases)) + "\n" + "".join(
        f"{len(case)}\n{' '.join(map(str, case))}\n" for case in cases
    )
    actual = list(map(int, run("cf-1418C", input_text).split()))
    expected = [enumerate_sessions(case) for case in cases]
    assert actual == expected


def verify_increasing_frequency() -> None:
    def enumerate_operations(values: list[int], target: int) -> int:
        # Only shifts that map some present value to the target can improve the
        # count; k = 0 preserves the baseline.  Exhaust every such shift and
        # every nonempty segment for an independent small-case oracle.
        shifts = {0, *(target - value for value in values)}
        best = values.count(target)
        for left in range(len(values)):
            for right in range(left, len(values)):
                for shift in shifts:
                    candidate = sum(
                        value + shift * (left <= index <= right) == target
                        for index, value in enumerate(values)
                    )
                    best = max(best, candidate)
        return best

    cases = [
        ([9, 9, 9, 9, 9, 9], 9),
        ([6, 2, 6], 2),
        ([1, 5, 5, 1], 5),
        ([2, 7, 7, 2], 4),
    ]
    for _ in range(260):
        size = RNG.randint(1, 10)
        target = RNG.randint(1, 6)
        cases.append(([RNG.randint(1, 6) for _ in range(size)], target))

    for values, target in cases:
        input_text = f"{len(values)} {target}\n{' '.join(map(str, values))}\n"
        actual = int(run("cf-1082E", input_text))
        assert actual == enumerate_operations(values, target)


def verify_hoof_paper_scissors_gold() -> None:
    def score_plan(opponent: list[int], bessie: tuple[int, ...]) -> int:
        # With H=0, P=1, S=2, Bessie's gesture wins exactly when it is one
        # cyclic step ahead of Farmer John's gesture.
        return sum((mine - theirs) % 3 == 1 for mine, theirs in zip(bessie, opponent))

    def brute_match(opponent: list[int], switch_limit: int) -> int:
        # Enumerating every gesture string is intentionally independent of the
        # submitted DP.  It directly filters plans by their adjacent changes.
        best = 0
        for bessie in product(range(3), repeat=len(opponent)):
            switches = sum(
                bessie[index] != bessie[index - 1]
                for index in range(1, len(bessie))
            )
            if switches <= switch_limit:
                best = max(best, score_plan(opponent, bessie))
        return best

    cases = [
        ([1, 1, 0, 1, 2], 1),
        ([0], 0),
        ([0, 1, 2, 0], 0),
        ([0, 1, 2, 0], 3),
    ]
    for _ in range(180):
        size = RNG.randint(1, 8)
        cases.append(
            ([RNG.randrange(3) for _ in range(size)], RNG.randint(0, min(4, size - 1)))
        )

    gesture_text = "HPS"
    for opponent, switch_limit in cases:
        input_text = (
            f"{len(opponent)} {switch_limit}\n"
            + "".join(f"{gesture_text[gesture]}\n" for gesture in opponent)
        )
        actual = int(run("usaco-694", input_text))
        assert actual == brute_match(opponent, switch_limit)


def verify_time_is_mooney() -> None:
    def exact_day_oracle(
        city_count: int,
        roads: list[tuple[int, int]],
        rewards: list[int],
        coefficient: int,
    ) -> int:
        # Random rewards are at most 6 and C is at least 1.  Thus every route
        # longer than day 6 has upper bound 6*t-t^2 <= 0, so checking through
        # day 7 covers every possible positive answer for this oracle domain.
        unreachable = -10**9
        dp = [[unreachable] * city_count for _ in range(8)]
        dp[0][0] = 0
        answer = 0
        for day in range(1, 8):
            for start, destination in roads:
                if dp[day - 1][start] != unreachable:
                    dp[day][destination] = max(
                        dp[day][destination],
                        dp[day - 1][start] + rewards[destination],
                    )
            if dp[day][0] != unreachable:
                answer = max(answer, dp[day][0] - coefficient * day * day)
        return answer

    cases = [
        (3, [(0, 1), (1, 2), (2, 0)], [0, 10, 20], 1, 24),
        (2, [(0, 1)], [0, 6], 1, 0),
        (2, [(0, 1), (1, 0)], [0, 1], 10, 0),
    ]

    for city_count, roads, rewards, coefficient, expected in cases:
        input_text = (
            f"{city_count} {len(roads)} {coefficient}\n"
            + " ".join(map(str, rewards))
            + "\n"
            + "".join(f"{start + 1} {destination + 1}\n" for start, destination in roads)
        )
        assert int(run("usaco-993", input_text)) == expected

    for _ in range(260):
        city_count = RNG.randint(2, 6)
        rewards = [0] + [RNG.randint(0, 6) for _ in range(city_count - 1)]
        coefficient = RNG.randint(1, 5)
        roads = [
            (start, destination)
            for start in range(city_count)
            for destination in range(city_count)
            if start != destination and RNG.random() < 0.34
        ]
        if not roads:
            roads.append((0, 1))

        input_text = (
            f"{city_count} {len(roads)} {coefficient}\n"
            + " ".join(map(str, rewards))
            + "\n"
            + "".join(f"{start + 1} {destination + 1}\n" for start, destination in roads)
        )
        actual = int(run("usaco-993", input_text))
        expected = exact_day_oracle(city_count, roads, rewards, coefficient)
        assert actual == expected


def verify_coin_combinations_one() -> None:
    def enumerate_sequences(coins: tuple[int, ...], remaining: int) -> int:
        # This oracle literally branches on the next coin in the sequence.
        # It does not share the executable's bottom-up table or loop ordering.
        if remaining == 0:
            return 1
        return sum(
            enumerate_sequences(coins, remaining - coin)
            for coin in coins
            if coin <= remaining
        )

    cases = [
        ((2, 3, 5), 9),
        ((1, 2), 4),
        ((4, 6), 5),
        ((3,), 12),
    ]
    for _ in range(240):
        coin_count = RNG.randint(1, 5)
        coins = tuple(sorted(RNG.sample(range(1, 9), coin_count)))
        target = RNG.randint(1, 14)
        cases.append((coins, target))

    for coins, target in cases:
        input_text = f"{len(coins)} {target}\n{' '.join(map(str, coins))}\n"
        actual = int(run("cses-1635", input_text))
        expected = enumerate_sequences(coins, target)
        assert actual == expected


def verify_coin_combinations_two() -> None:
    def enumerate_coin_counts(coins: tuple[int, ...], target: int) -> int:
        # A Cartesian product over copy counts represents every multiset once,
        # independently of the solution's incremental dynamic programming.
        choices = [range(target // coin + 1) for coin in coins]
        return sum(
            sum(count * coin for count, coin in zip(counts, coins)) == target
            for counts in product(*choices)
        )

    cases = [
        ((2, 3, 5), 9),
        ((1, 2), 4),
        ((4, 6), 5),
        ((3, 10), 9),
    ]
    for _ in range(240):
        coin_count = RNG.randint(1, 5)
        coins = tuple(sorted(RNG.sample(range(1, 9), coin_count)))
        target = RNG.randint(1, 18)
        cases.append((coins, target))

    for coins, target in cases:
        input_text = f"{len(coins)} {target}\n{' '.join(map(str, coins))}\n"
        actual = int(run("cses-1636", input_text))
        expected = enumerate_coin_counts(coins, target)
        assert actual == expected


def verify_subset_sum_queries() -> None:
    # Enumerate physical-ball subsets after each valid query. Equal values
    # retain separate positions, matching the judge's distinguishability.
    modulus = 998_244_353
    for _ in range(250):
        target = RNG.randint(1, 15)
        balls = []
        queries = []
        expected = []
        for _ in range(RNG.randint(15, 45)):
            if balls and (len(balls) >= 10 or RNG.random() < 0.45):
                index = RNG.randrange(len(balls))
                value = balls.pop(index)
                queries.append(f"- {value}")
            else:
                value = RNG.randint(1, 20)
                balls.append(value)
                queries.append(f"+ {value}")
            expected.append(sum(
                sum(value for index, value in enumerate(balls) if mask >> index & 1)
                == target
                for mask in range(1 << len(balls))
            ) % modulus)
        input_text = f"{len(queries)} {target}\n" + "\n".join(queries) + "\n"
        actual = list(map(int, run("ac-subsetSumQueries", input_text).split()))
        assert actual == expected

    # Large duplicate multiplicities force modular wraparound in both
    # addition and subtraction. The oracle uses exact binomial coefficients.
    from math import comb
    target = 35
    queries = ["+ 1"] * 80 + ["- 1"] * 80
    counts = list(range(1, 81)) + list(range(79, -1, -1))
    expected = [comb(count, target) % modulus if count >= target else 0 for count in counts]
    actual = list(map(int, run(
        "ac-subsetSumQueries", f"{len(queries)} {target}\n" + "\n".join(queries) + "\n"
    ).split()))
    assert actual == expected


def verify_book_shop() -> None:
    cases = [([4, 8, 5, 3], [5, 12, 8, 1], 10), ([6], [100], 5),
             ([2], [7], 6), ([3, 3, 3], [4, 8, 5], 6)]
    for _ in range(300):
        n = RNG.randint(1, 12)
        cases.append(([RNG.randint(1, 15) for _ in range(n)],
                      [RNG.randint(1, 30) for _ in range(n)], RNG.randint(1, 35)))
    for prices, pages, budget in cases:
        # Enumerating sets of book indices does not use a knapsack recurrence.
        expected = max(
            sum(pages[i] for i in range(len(prices)) if mask >> i & 1)
            for mask in range(1 << len(prices))
            if sum(prices[i] for i in range(len(prices)) if mask >> i & 1) <= budget
        )
        input_text = (f"{len(prices)} {budget}\n" + " ".join(map(str, prices))
                      + "\n" + " ".join(map(str, pages)) + "\n")
        assert int(run("cses-1158", input_text)) == expected


def verify_money_sums() -> None:
    cases = [[4, 2, 5, 2], [7], [2, 2, 2], [1, 2, 4, 8], [5, 10]]
    for _ in range(300):
        cases.append([RNG.randint(1, 20) for _ in range(RNG.randint(1, 12))])
    for coins in cases:
        expected = sorted({
            sum(value for i, value in enumerate(coins) if mask >> i & 1)
            for mask in range(1, 1 << len(coins))
        })
        tokens = list(map(int, run(
            "cses-1745", f"{len(coins)}\n" + " ".join(map(str, coins)) + "\n"
        ).split()))
        assert tokens[0] == len(expected)
        assert tokens[1:] == expected



def verify_two_sets_ii() -> None:
    modulus = 1_000_000_007
    for n in range(1, 21):
        total = n * (n + 1) // 2
        # Enumerate subsets of ALL numbers, then pair each subset with its
        # complement. This oracle does not use the solution's pinned-N DP.
        sums = [0]
        for value in range(1, n + 1):
            sums += [subtotal + value for subtotal in sums]
        expected = sums.count(total // 2) // 2 if total % 2 == 0 else 0
        assert int(run("cses-1093", f"{n}\n")) == expected

    for n in (31, 64, 100, 500):
        total = n * (n + 1) // 2
        target = total // 2
        # Separate immutable rows include N, counting both orientations;
        # use a modular inverse to remove the symmetry at the end.
        counts = [1] + [0] * target
        for value in range(1, n + 1):
            previous = counts
            counts = [
                (previous[s] + (previous[s-value] if s >= value else 0)) % modulus
                for s in range(target + 1)
            ]
        expected = counts[target] * pow(2, modulus - 2, modulus) % modulus
        assert int(run("cses-1093", f"{n}\n")) == expected


def verify_values_you_can_make() -> None:
    cases = [([2, 3], 5), ([25, 25, 50], 50), ([1, 500], 1),
             ([5], 5), ([1, 1, 1], 2), ([5, 6, 1, 10, 12, 2], 18)]
    for _ in range(160):
        coins = [RNG.randint(1, 12) for _ in range(RNG.randint(1, 9))]
        # Select one nonempty subset to ensure a legal payable target.
        mask = RNG.randint(1, (1 << len(coins)) - 1)
        target = sum(v for i, v in enumerate(coins) if mask >> i & 1)
        cases.append((coins, target))

    for coins, target in cases:
        expected = set()
        # Explicit ternary roles: unused, payment-only, payment-and-marked.
        # Enumerating complete assignments is independent of bitset DP.
        for roles in product(range(3), repeat=len(coins)):
            payment = sum(v for v, role in zip(coins, roles) if role != 0)
            if payment == target:
                expected.add(sum(v for v, role in zip(coins, roles) if role == 2))
        tokens = list(map(int, run(
            "cf-687C", f"{len(coins)} {target}\n" + " ".join(map(str, coins)) + "\n"
        ).split()))
        assert tokens == [len(expected)] + sorted(expected)

    for coins, expected in (([1] * 500, list(range(501))),
                            ([500] * 500, [0, 500])):
        tokens = list(map(int, run(
            "cf-687C", "500 500\n" + " ".join(map(str, coins)) + "\n"
        ).split()))
        assert tokens == [len(expected)] + expected


def verify_glass_half_spilled() -> None:
    cases = [[(6, 5), (6, 5), (10, 2)], [(1, 0)], [(1, 1)],
             [(10, 0), (1, 1)], [(1, 1), (1, 1)],
             [(100, 0)] * 4, [(3, 3)] * 5]
    # All legal one- and two-glass cases up to capacity three.
    glasses = [(a, b) for a in range(1, 4) for b in range(a + 1)]
    cases.extend([list(pair) for pair in product(glasses, repeat=2)])
    for _ in range(180):
        capacities = [RNG.randint(1, 12) for _ in range(RNG.randint(1, 10))]
        cases.append([(a, RNG.randint(0, a)) for a in capacities])
    for items in cases:
        n = len(items)
        total = sum(b for a, b in items)
        expected = [Fraction(0) for _ in range(n)]
        # Explicitly enumerate selections; no count/capacity DP compression.
        for mask in range(1, 1 << n):
            chosen = [items[i] for i in range(n) if mask >> i & 1]
            capacity = sum(a for a, b in chosen)
            water = sum(b for a, b in chosen)
            retained = min(Fraction(capacity), Fraction(total + water, 2))
            expected[len(chosen) - 1] = max(expected[len(chosen) - 1], retained)
        actual = list(map(float, run('cf-1458B', str(n) + '\n' + ''.join(
            f'{a} {b}\n' for a, b in items)).split()))
        assert len(actual) == n
        assert all(abs(a - float(e)) < 1e-9 for a, e in zip(actual, expected))
        assert all(a <= b for a, b in zip(actual, actual[1:]))
        assert actual[-1] == total
    # Max N and max total capacity: exact closed-form uniform answers.
    for b in (0, 37, 100):
        actual = list(map(float, run('cf-1458B', '100\n' + f'100 {b}\n' * 100).split()))
        assert actual == [min(100 * k, (100 * b + k * b) / 2) for k in range(1, 101)]


def verify_fruit_feast() -> None:
    def bfs(limit, a, b):
        # Queue traversal explores the original legal moves, in arbitrary
        # order, including the downward water edge; independent of two passes.
        seen = {(0, False)}
        pending = deque(seen)
        while pending:
            fullness, drank = pending.popleft()
            moves = [(fullness + a, drank), (fullness + b, drank)]
            if not drank: moves.append((fullness // 2, True))
            for state in moves:
                if state[0] <= limit and state not in seen:
                    seen.add(state)
                    pending.append(state)
        return max(f for f, drank in seen)
    cases = [(t, a, b) for t in range(1, 13)
             for a in range(1, t + 1) for b in range(1, t + 1)]
    cases += [(8, 5, 6), (15, 10, 10), (10, 7, 7), (1, 1, 1)]
    for _ in range(160):
        t = RNG.randint(1, 180)
        cases.append((t, RNG.randint(1, t), RNG.randint(1, t)))
    for t, a, b in cases:
        assert int(run('usaco-574', f'{t} {a} {b}\n')) == bfs(t, a, b)
    # Large fruit sizes keep a direct enumeration oracle small at maximum T.
    for t, a, b in [(5000000, 1111111, 2222223), (5000000, 1, 5000000)]:
        if a == 1:
            expected = t
        else:
            plain = {i*a + j*b for i in range(t//a + 1)
                     for j in range(t//b + 1) if i*a + j*b <= t}
            expected = max(plain)
            for seed in plain:
                for extra in plain:
                    if seed//2 + extra <= t:
                        expected = max(expected, seed//2 + extra)
        assert int(run('usaco-574', f'{t} {a} {b}\n')) == expected
    # Also exercise the required feast.in/feast.out interface in isolation.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)
        (path / 'feast.in').write_text('8 5 6\n')
        subprocess.run([str(BUILD / 'usaco-574')], cwd=folder, check=True)
        assert (path / 'feast.out').read_text() == '8\n'


def verify_grid_paths() -> None:
    def enumerate_routes(grid):
        n = len(grid)
        if grid[0][0] == '*' or grid[-1][-1] == '*':
            return 0
        # Choose which of the 2n-2 steps are downward. This enumerates routes
        # directly instead of repeating the submitted cell recurrence.
        total = 0
        for down_steps in combinations(range(2 * n - 2), n - 1):
            down_steps = set(down_steps)
            row = column = 0
            legal = True
            for step in range(2 * n - 2):
                if step in down_steps:
                    row += 1
                else:
                    column += 1
                if grid[row][column] == '*':
                    legal = False
                    break
            total += legal
        return total

    cases = [['.'], ['*'], ['..', '..'], ['.*', '..'],
             ['...', '***', '...'], ['....', '.*..', '...*', '*...']]
    for _ in range(220):
        n = RNG.randint(1, 7)
        cases.append([
            ''.join('*' if RNG.random() < 0.30 else '.' for _ in range(n))
            for _ in range(n)
        ])
    for grid in cases:
        expected = enumerate_routes(grid) % 1_000_000_007
        actual = int(run('cses-1638', str(len(grid)) + '\n' + '\n'.join(grid) + '\n'))
        assert actual == expected

    # Exercise all one million cells without requiring a large integer oracle:
    # a fully trapped second row makes the destination unreachable.
    n = 1000
    grid = ['.' * n, '*' * n] + ['.' * n] * (n - 2)
    assert int(run('cses-1638', f'{n}\n' + '\n'.join(grid) + '\n')) == 0


def verify_array_description() -> None:
    modulus = 1_000_000_007

    def enumerate_arrays(description, maximum):
        return sum(
            all(given == 0 or given == value
                for given, value in zip(description, candidate))
            and all(abs(left - right) <= 1
                    for left, right in zip(candidate, candidate[1:]))
            for candidate in product(range(1, maximum + 1), repeat=len(description))
        ) % modulus

    cases = [([0], 1), ([0], 5), ([2, 0, 2], 5), ([1, 3], 3),
             ([0, 0, 0], 2), ([1, 1, 1, 1], 1)]
    for _ in range(260):
        n = RNG.randint(1, 7)
        maximum = RNG.randint(1, 5)
        description = [
            0 if RNG.random() < 0.55 else RNG.randint(1, maximum)
            for _ in range(n)
        ]
        cases.append((description, maximum))
    for description, maximum in cases:
        expected = enumerate_arrays(description, maximum)
        actual = int(run(
            'cses-1746',
            f'{len(description)} {maximum}\n' + ' '.join(map(str, description)) + '\n',
        ))
        assert actual == expected

    # Maximum n and m with a unique fixed array checks bounds and runtime.
    n, maximum = 100_000, 100
    fixed = ' '.join(['50'] * n)
    assert int(run('cses-1746', f'{n} {maximum}\n{fixed}\n')) == 1


def verify_edit_distance() -> None:
    alphabet = 'ABC'

    def graph_distance(source, target):
        # Breadth-first search treats whole strings as graph vertices. It uses
        # the allowed edits themselves, not the prefix-table recurrence.
        max_length = max(len(source), len(target)) + 1
        pending = deque([(source, 0)])
        seen = {source}
        while pending:
            text, distance = pending.popleft()
            if text == target:
                return distance
            neighbors = set()
            for index in range(len(text)):
                neighbors.add(text[:index] + text[index + 1:])
                for letter in alphabet:
                    neighbors.add(text[:index] + letter + text[index + 1:])
            if len(text) < max_length:
                for index in range(len(text) + 1):
                    for letter in alphabet:
                        neighbors.add(text[:index] + letter + text[index:])
            for neighbor in neighbors:
                if len(neighbor) <= max_length and neighbor not in seen:
                    seen.add(neighbor)
                    pending.append((neighbor, distance + 1))
        raise AssertionError('target should always be reachable')

    known_cases = [('A', 'A', 0), ('A', 'B', 1), ('AB', 'A', 1),
                   ('A', 'AB', 1), ('LOVE', 'MOVIE', 2),
                   ('AAAA', 'BBBB', 4), ('ABCA', 'CABA', 2)]
    for first, second, expected in known_cases:
        assert int(run('cses-1639', f'{first}\n{second}\n')) == expected
        assert int(run('cses-1639', f'{second}\n{first}\n')) == expected

    cases = []
    for _ in range(90):
        first = ''.join(RNG.choice(alphabet) for _ in range(RNG.randint(1, 4)))
        second = ''.join(RNG.choice(alphabet) for _ in range(RNG.randint(1, 4)))
        cases.append((first, second))
    for first, second in cases:
        expected = graph_distance(first, second)
        assert int(run('cses-1639', f'{first}\n{second}\n')) == expected
        assert int(run('cses-1639', f'{second}\n{first}\n')) == expected

    # Both dimensions at the maximum; the answer is obvious but forces all
    # 25 million DP cells to be processed.
    first = 'A' * 5000
    second = 'A' * 4999 + 'B'
    assert int(run('cses-1639', f'{first}\n{second}\n')) == 1


def verify_longest_common_subsequence() -> None:
    def is_subsequence(candidate, text):
        position = 0
        for character in text:
            if position < len(candidate) and candidate[position] == character:
                position += 1
        return position == len(candidate)

    def enumerate_subsequences(first, second):
        # Enumerate selections from the shorter input directly.  This oracle
        # does not reuse the solution's prefix-grid recurrence.
        if len(first) > len(second):
            first, second = second, first
        best = 0
        for mask in range(1 << len(first)):
            candidate = ''.join(
                character for index, character in enumerate(first)
                if mask & (1 << index)
            )
            if len(candidate) > best and is_subsequence(candidate, second):
                best = len(candidate)
        return best

    known_cases = [
        ('abcde', 'ace', 3),
        ('abc', 'abc', 3),
        ('abc', 'def', 0),
        ('aaaa', 'aa', 2),
        ('a', 'z', 0),
    ]
    for first, second, expected in known_cases:
        assert int(run('lc-LongestCommonSubsequence', f'{first}\n{second}\n')) == expected
        assert int(run('lc-LongestCommonSubsequence', f'{second}\n{first}\n')) == expected

    alphabet = 'abcd'
    for _ in range(260):
        first = ''.join(RNG.choice(alphabet) for _ in range(RNG.randint(1, 10)))
        second = ''.join(RNG.choice(alphabet) for _ in range(RNG.randint(1, 10)))
        expected = enumerate_subsequences(first, second)
        assert int(run('lc-LongestCommonSubsequence', f'{first}\n{second}\n')) == expected

    # Both official dimensions at their maximum exercise one million cells.
    first = 'a' * 500 + 'b' * 500
    second = 'a' * 500 + 'c' * 500
    assert int(run('lc-LongestCommonSubsequence', f'{first}\n{second}\n')) == 500


def verify_cow_checklist() -> None:
    def distance(first, second):
        return (first[0] - second[0]) ** 2 + (first[1] - second[1]) ** 2

    def enumerate_interleavings(holsteins, guernseys):
        if len(holsteins) == 1:
            route = holsteins + guernseys + holsteins
            return sum(distance(left, right) for left, right in zip(route, route[1:]))

        # Choose the G positions among all middle visits.  H1 and HH are fixed
        # at the ends, while both breed orders are then forced automatically.
        middle_length = len(holsteins) + len(guernseys) - 2
        best = None
        for g_positions in combinations(range(middle_length), len(guernseys)):
            g_positions = set(g_positions)
            route = [holsteins[0]]
            next_h = 1
            next_g = 0
            for position in range(middle_length):
                if position in g_positions:
                    route.append(guernseys[next_g])
                    next_g += 1
                else:
                    route.append(holsteins[next_h])
                    next_h += 1
            route.append(holsteins[-1])
            energy = sum(distance(left, right) for left, right in zip(route, route[1:]))
            best = energy if best is None else min(best, energy)
        return best

    cases = [
        ([(0, 0)], [(3, 4)]),
        ([(0, 0), (2, 0)], [(1, 0)]),
        ([(0, 0), (0, 0)], [(0, 0), (0, 0)]),
        ([(0, 0), (1, 0), (2, 0)], [(0, 3), (1, 3)]),
    ]
    for _ in range(220):
        h = RNG.randint(1, 6)
        g = RNG.randint(1, 5)
        holsteins = [(RNG.randint(0, 8), RNG.randint(0, 8)) for _ in range(h)]
        guernseys = [(RNG.randint(0, 8), RNG.randint(0, 8)) for _ in range(g)]
        cases.append((holsteins, guernseys))

    for holsteins, guernseys in cases:
        expected = enumerate_interleavings(holsteins, guernseys)
        input_text = (
            f'{len(holsteins)} {len(guernseys)}\n'
            + ''.join(f'{x} {y}\n' for x, y in holsteins)
            + ''.join(f'{x} {y}\n' for x, y in guernseys)
        )
        assert int(run('usaco-670', input_text)) == expected

    # Maximum dimensions with coincident coordinates exercise the full table.
    points = '0 0\n' * 2000
    assert int(run('usaco-670', f'1000 1000\n{points}')) == 0

    # Exercise the original file interface in a clean temporary directory.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)
        (path / 'checklist.in').write_text(
            '3 2\n0 0\n1 0\n2 0\n0 3\n1 3\n'
        )
        subprocess.run([str(BUILD / 'usaco-670')], cwd=folder, check=True)
        assert (path / 'checklist.out').read_text() == '20\n'


def verify_radio_contact() -> None:
    deltas = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)}

    def positions(start, path):
        result = [start]
        x, y = start
        for move in path:
            dx, dy = deltas[move]
            x += dx
            y += dy
            result.append((x, y))
        return result

    def enumerate_schedules(farmer_start, bessie_start, farmer_path, bessie_path):
        farmer = positions(farmer_start, farmer_path)
        bessie = positions(bessie_start, bessie_path)
        best = None

        # This recursively lists actual timing schedules.  It is exponential
        # and therefore independent from the polynomial rolling DP program.
        def search(i, j, energy):
            nonlocal best
            if best is not None and energy >= best:
                return
            if i == len(farmer_path) and j == len(bessie_path):
                best = energy if best is None else min(best, energy)
                return
            for move_farmer, move_bessie in ((1, 0), (0, 1), (1, 1)):
                ni, nj = i + move_farmer, j + move_bessie
                if ni > len(farmer_path) or nj > len(bessie_path):
                    continue
                dx = farmer[ni][0] - bessie[nj][0]
                dy = farmer[ni][1] - bessie[nj][1]
                search(ni, nj, energy + dx * dx + dy * dy)

        search(0, 0, 0)
        return best

    cases = [
        ((0, 0), (0, 0), 'N', 'N'),
        ((0, 0), (2, 0), 'E', 'W'),
        ((3, 0), (5, 0), 'NN', 'NWWWWWN'),
        ((4, 4), (0, 0), 'SW', 'NE'),
    ]
    moves = 'NSEW'
    for _ in range(180):
        farmer_path = ''.join(RNG.choice(moves) for _ in range(RNG.randint(1, 5)))
        bessie_path = ''.join(RNG.choice(moves) for _ in range(RNG.randint(1, 5)))
        cases.append((
            (RNG.randint(-5, 5), RNG.randint(-5, 5)),
            (RNG.randint(-5, 5), RNG.randint(-5, 5)),
            farmer_path,
            bessie_path,
        ))

    for farmer_start, bessie_start, farmer_path, bessie_path in cases:
        expected = enumerate_schedules(
            farmer_start, bessie_start, farmer_path, bessie_path
        )
        input_text = (
            f'{len(farmer_path)} {len(bessie_path)}\n'
            f'{farmer_start[0]} {farmer_start[1]}\n'
            f'{bessie_start[0]} {bessie_start[1]}\n'
            f'{farmer_path}\n{bessie_path}\n'
        )
        assert int(run('usaco-598', input_text)) == expected

    # Maximum lengths: they start together and follow the same route, so all
    # diagonal steps cost zero while still filling the full million-cell grid.
    path = 'E' * 1000
    assert int(run('usaco-598', f'1000 1000\n0 0\n0 0\n{path}\n{path}\n')) == 0

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)
        (path / 'radio.in').write_text('2 7\n3 0\n5 0\nNN\nNWWWWWN\n')
        subprocess.run([str(BUILD / 'usaco-598')], cwd=folder, check=True)
        assert (path / 'radio.out').read_text() == '28\n'


def verify_no_cross() -> None:
    def enumerate_upper_subsequences(upper, lower):
        # This oracle explicitly lists every subsequence chosen on the upper
        # side.  For one fixed choice, greedily taking the earliest compatible
        # lower endpoint decides whether a noncrossing matching exists.  It is
        # intentionally different from the solution's prefix-grid recurrence.
        best = 0
        for mask in range(1 << len(upper)):
            chosen = [
                upper[index]
                for index in range(len(upper))
                if mask & (1 << index)
            ]
            lower_index = 0
            for breed in chosen:
                while (
                    lower_index < len(lower)
                    and abs(breed - lower[lower_index]) > 4
                ):
                    lower_index += 1
                if lower_index == len(lower):
                    break
                lower_index += 1
            else:
                best = max(best, len(chosen))
        return best

    cases = [
        ([1], [1]),
        ([1], [6]),
        ([1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1]),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ]
    for size in range(1, 9):
        base = list(range(1, size + 1))
        for _ in range(35):
            upper = RNG.sample(base, size)
            lower = RNG.sample(base, size)
            cases.append((upper, lower))

    for upper, lower in cases:
        expected = enumerate_upper_subsequences(upper, lower)
        input_text = (
            f'{len(upper)}\n'
            + ''.join(f'{value}\n' for value in upper)
            + ''.join(f'{value}\n' for value in lower)
        )
        assert int(run('usaco-718', input_text)) == expected

    # The maximum-size identical ordering must match every endpoint while
    # forcing the implementation to fill the complete million-state grid.
    ordering = ''.join(f'{value}\n' for value in range(1, 1001))
    assert int(run('usaco-718', f'1000\n{ordering}{ordering}')) == 1000

    # Exercise the historical USACO file interface in an isolated directory.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)
        (path / 'nocross.in').write_text(
            '6\n1\n2\n3\n4\n5\n6\n6\n5\n4\n3\n2\n1\n'
        )
        subprocess.run([str(BUILD / 'usaco-718')], cwd=folder, check=True)
        assert (path / 'nocross.out').read_text() == '5\n'


def verify_increasing_subsequence() -> None:
    def enumerate_subsequences(values):
        # Enumerating every mask is practical only for tiny arrays, but it is
        # a direct definition-based oracle for the strictly increasing rule.
        best = 0
        for mask in range(1 << len(values)):
            chosen = [
                value for index, value in enumerate(values)
                if mask & (1 << index)
            ]
            if all(left < right for left, right in zip(chosen, chosen[1:])):
                best = max(best, len(chosen))
        return best

    cases = [
        [7, 3, 5, 3, 6, 2, 9, 8],
        [1],
        [4, 4, 4, 4],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
    ]
    for _ in range(260):
        cases.append([RNG.randint(-8, 8) for _ in range(RNG.randint(1, 12))])

    for values in cases:
        expected = enumerate_subsequences(values)
        input_text = f'{len(values)}\n' + ' '.join(map(str, values)) + '\n'
        assert int(run('cses-1145', input_text)) == expected

    increasing = list(range(200000))
    input_text = '200000\n' + ' '.join(map(str, increasing)) + '\n'
    assert int(run('cses-1145', input_text)) == 200000


def verify_towers() -> None:
    @lru_cache(maxsize=None)
    def minimum_tower_count(remaining, tops):
        # Towers are interchangeable, so sorting their exposed tops collapses
        # symmetric states while still trying every legal placement.
        if not remaining:
            return len(tops)
        cube = remaining[0]
        answers = []
        tried_top_values = set()
        for index, top in enumerate(tops):
            if top > cube and top not in tried_top_values:
                tried_top_values.add(top)
                changed = list(tops)
                changed[index] = cube
                answers.append(
                    minimum_tower_count(remaining[1:], tuple(sorted(changed)))
                )
        answers.append(
            minimum_tower_count(remaining[1:], tuple(sorted(tops + (cube,))))
        )
        return min(answers)

    cases = [
        [3, 8, 2, 1, 5],
        [1],
        [4, 4, 4, 4],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
    ]
    for _ in range(220):
        cases.append([RNG.randint(1, 8) for _ in range(RNG.randint(1, 9))])

    for cubes in cases:
        minimum_tower_count.cache_clear()
        expected = minimum_tower_count(tuple(cubes), tuple())
        input_text = f'{len(cubes)}\n' + ' '.join(map(str, cubes)) + '\n'
        assert int(run('cses-1073', input_text)) == expected

    # Equal cubes cannot share a tower, so this also stresses maximum input.
    input_text = '200000\n' + ' '.join(['7'] * 200000) + '\n'
    assert int(run('cses-1073', input_text)) == 200000


def verify_consecutive_subsequence() -> None:
    def brute_best_length(values):
        best = 0
        for mask in range(1, 1 << len(values)):
            chosen = [
                values[index]
                for index in range(len(values))
                if mask & (1 << index)
            ]
            if all(right == left + 1 for left, right in zip(chosen, chosen[1:])):
                best = max(best, len(chosen))
        return best

    cases = [
        [3, 3, 4, 7, 5, 6, 8],
        [1],
        [5, 5, 5, 5],
        [10, 9, 8, 7],
        [1, 2, 3, 4, 5],
        [5, 5, 6, 6, 7],
    ]
    for _ in range(260):
        cases.append([
            RNG.randint(1, 12) for _ in range(RNG.randint(1, 12))
        ])

    for values in cases:
        tokens = list(map(int, run(
            'cf-977F',
            f'{len(values)}\n' + ' '.join(map(str, values)) + '\n',
        ).split()))
        reported_length = tokens[0]
        reported_indices = [index - 1 for index in tokens[1:]]

        assert reported_length == brute_best_length(values)
        assert len(reported_indices) == reported_length
        assert all(
            left < right
            for left, right in zip(reported_indices, reported_indices[1:])
        )
        assert all(0 <= index < len(values) for index in reported_indices)
        chosen = [values[index] for index in reported_indices]
        assert all(
            right == left + 1 for left, right in zip(chosen, chosen[1:])
        )

    # The full-size consecutive array checks linear scaling and a parent chain
    # that includes every input position.
    values = list(range(1, 200001))
    tokens = list(map(int, run(
        'cf-977F',
        '200000\n' + ' '.join(map(str, values)) + '\n',
    ).split()))
    assert tokens[0] == 200000
    assert tokens[1:] == values


def verify_hamiltonian_flights() -> None:
    def brute_route_count(city_count, multiplicity):
        answer = 0
        middle = range(1, city_count - 1)
        for ordering in permutations(middle):
            route = (0,) + ordering + (city_count - 1,)
            choices = 1
            for start, finish in zip(route, route[1:]):
                choices *= multiplicity[start][finish]
            answer += choices
        return answer % 1_000_000_007

    cases = []
    for city_count in range(2, 9):
        for _ in range(35):
            multiplicity = [
                [0] * city_count for _ in range(city_count)
            ]
            for start in range(city_count):
                for finish in range(city_count):
                    if start != finish and RNG.random() < 0.3:
                        multiplicity[start][finish] = RNG.randint(1, 2)
            cases.append((city_count, multiplicity))

    for city_count, multiplicity in cases:
        edges = []
        for start in range(city_count):
            for finish in range(city_count):
                edges.extend(
                    [(start + 1, finish + 1)] * multiplicity[start][finish]
                )
        input_text = (
            f'{city_count} {len(edges)}\n'
            + ''.join(f'{start} {finish}\n' for start, finish in edges)
        )
        actual = int(run('cses-1690', input_text))
        assert actual == brute_route_count(city_count, multiplicity)

    # At maximum N, a single forward chain has exactly one Hamiltonian route.
    chain_edges = ''.join(f'{city} {city + 1}\n' for city in range(1, 20))
    assert int(run('cses-1690', f'20 19\n{chain_edges}')) == 1


def verify_close_group_partition() -> None:
    def brute_partition_count(vertex_count, neighbor_masks):
        best = vertex_count
        groups = []

        def search(vertex):
            nonlocal best
            if len(groups) >= best:
                return
            if vertex == vertex_count:
                best = len(groups)
                return

            vertex_bit = 1 << vertex
            for group_index, group in enumerate(groups):
                if neighbor_masks[vertex] & group == group:
                    groups[group_index] |= vertex_bit
                    search(vertex + 1)
                    groups[group_index] ^= vertex_bit

            groups.append(vertex_bit)
            search(vertex + 1)
            groups.pop()

        search(0)
        return best

    cases = []
    for vertex_count in range(1, 10):
        for _ in range(30):
            neighbor_masks = [0] * vertex_count
            for first in range(vertex_count):
                for second in range(first + 1, vertex_count):
                    if RNG.random() < 0.45:
                        neighbor_masks[first] |= 1 << second
                        neighbor_masks[second] |= 1 << first
            cases.append((vertex_count, neighbor_masks))

    for vertex_count, neighbor_masks in cases:
        edges = []
        for first in range(vertex_count):
            for second in range(first + 1, vertex_count):
                if neighbor_masks[first] & (1 << second):
                    edges.append((first + 1, second + 1))
        input_text = (
            f'{vertex_count} {len(edges)}\n'
            + ''.join(f'{first} {second}\n' for first, second in edges)
        )
        actual = int(run('ac-CloseGroup', input_text))
        assert actual == brute_partition_count(vertex_count, neighbor_masks)

    # The largest empty graph forces every vertex to remain a singleton.
    assert int(run('ac-CloseGroup', '18 0\n')) == 18


def verify_matching() -> None:
    def brute_count(compatibility):
        size = len(compatibility)
        return sum(
            all(compatibility[man][woman] for man, woman in enumerate(order))
            for order in permutations(range(size))
        ) % 1_000_000_007

    cases = [
        [[1]],
        [[0]],
        [[1, 0], [0, 1]],
        [[1, 1], [1, 1]],
        [[0, 1, 1], [1, 0, 1], [1, 1, 1]],
    ]
    for size in range(1, 9):
        for _ in range(28):
            cases.append([
                [int(RNG.random() < 0.58) for _ in range(size)]
                for _ in range(size)
            ])

    for compatibility in cases:
        size = len(compatibility)
        input_text = (
            f'{size}\n'
            + ''.join(' '.join(map(str, row)) + '\n' for row in compatibility)
        )
        assert int(run('ac-matching', input_text)) == brute_count(compatibility)

    # Maximum N with only one legal perfect matching exercises allocation and
    # traversal of all 2^21 masks without making the oracle expensive.
    identity_rows = []
    for row in range(21):
        identity_rows.append(' '.join(
            '1' if row == column else '0' for column in range(21)
        ))
    assert int(run('ac-matching', '21\n' + '\n'.join(identity_rows) + '\n')) == 1


def verify_grouping() -> None:
    def brute_best(affinity):
        size = len(affinity)
        groups = []
        best = 0

        # Groups are created in canonical order: the first rabbit of a new
        # group is always the next unassigned rabbit.  This lists each set
        # partition once and is independent of subset-DP transitions.
        def search(rabbit, score):
            nonlocal best
            if rabbit == size:
                best = max(best, score)
                return

            for group in groups:
                gain = sum(affinity[rabbit][member] for member in group)
                group.append(rabbit)
                search(rabbit + 1, score + gain)
                group.pop()

            groups.append([rabbit])
            search(rabbit + 1, score)
            groups.pop()

        search(0, 0)
        return best

    cases = [
        [[0]],
        [[0, -10], [-10, 0]],
        [[0, 10, 20], [10, 0, -100], [20, -100, 0]],
    ]
    for size in range(2, 9):
        for _ in range(26):
            affinity = [[0] * size for _ in range(size)]
            for first in range(size):
                for second in range(first + 1, size):
                    value = RNG.randint(-12, 12)
                    affinity[first][second] = value
                    affinity[second][first] = value
            cases.append(affinity)

    for affinity in cases:
        size = len(affinity)
        input_text = (
            f'{size}\n'
            + ''.join(' '.join(map(str, row)) + '\n' for row in affinity)
        )
        assert int(run('ac-grouping', input_text)) == brute_best(affinity)

    # All positive edges make the full N=16 set optimal.  Billion-sized edge
    # weights also ensure the implementation truly uses 64-bit totals.
    rows = []
    for first in range(16):
        rows.append(' '.join(
            '0' if first == second else '1000000000'
            for second in range(16)
        ))
    expected = 1_000_000_000 * 16 * 15 // 2
    assert int(run('ac-grouping', '16\n' + '\n'.join(rows) + '\n')) == expected


def verify_team_building() -> None:
    def brute_best(candidates, position_count, audience_count):
        best = 0
        people = range(len(candidates))
        for players in permutations(people, position_count):
            player_set = set(players)
            player_score = sum(
                candidates[person][1][position]
                for position, person in enumerate(players)
            )
            audience_values = sorted(
                (
                    candidates[person][0]
                    for person in people
                    if person not in player_set
                ),
                reverse=True,
            )
            best = max(
                best,
                player_score + sum(audience_values[:audience_count]),
            )
        return best

    cases = [
        ([(1, [18]), (16, [19]), (10, [13]), (3, [15])], 1, 2),
        ([(100, [1000]), (99, [1]), (98, [1])], 1, 1),
    ]
    for _ in range(210):
        size = RNG.randint(2, 8)
        position_count = RNG.randint(1, min(3, size - 1))
        audience_count = RNG.randint(1, size - position_count)
        candidates = [
            (
                RNG.randint(1, 30),
                [RNG.randint(1, 45) for _ in range(position_count)],
            )
            for _ in range(size)
        ]
        cases.append((candidates, position_count, audience_count))

    for candidates, position_count, audience_count in cases:
        input_text = (
            f'{len(candidates)} {position_count} {audience_count}\n'
            + ' '.join(str(candidate[0]) for candidate in candidates)
            + '\n'
            + ''.join(
                ' '.join(map(str, candidate[1])) + '\n'
                for candidate in candidates
            )
        )
        assert int(run('cf-1316E', input_text)) == brute_best(
            candidates,
            position_count,
            audience_count,
        )

    # Everyone scores one in every role, so selecting all 100,000 people gives
    # a simple exact answer while stressing the largest N and P dimensions.
    size = 100_000
    position_count = 7
    audience_count = size - position_count
    input_text = (
        f'{size} {position_count} {audience_count}\n'
        + ' '.join(['1'] * size)
        + '\n'
        + ('1 1 1 1 1 1 1\n' * size)
    )
    assert int(run('cf-1316E', input_text)) == size


def verify_guard_mark() -> None:
    def brute_best_safety(cows, required_height):
        best = -1
        cow_indices = range(len(cows))

        # Enumerate a bottom-to-top sequence directly.  Every possible subset
        # and every ordering of that subset appears exactly once.
        for stack_size in range(1, len(cows) + 1):
            for order in permutations(cow_indices, stack_size):
                if sum(cows[index][0] for index in order) < required_height:
                    continue

                weight_above = 0
                stack_safety = 10**30
                stable = True
                for index in reversed(order):
                    _, weight, strength = cows[index]
                    margin = strength - weight_above
                    if margin < 0:
                        stable = False
                        break
                    stack_safety = min(stack_safety, margin)
                    weight_above += weight

                if stable:
                    best = max(best, stack_safety)
        return best

    cases = [
        ([(10, 5, 0)], 10),
        ([(4, 8, 2)], 5),
        ([(9, 4, 1), (3, 3, 5), (5, 5, 10), (4, 4, 5)], 10),
        ([(1_000_000_000, 1_000_000_000, 1_000_000_000)], 1_000_000_000),
    ]
    for size in range(1, 8):
        for _ in range(18):
            cows = [
                (
                    RNG.randint(1, 10),
                    RNG.randint(1, 10),
                    RNG.randint(0, 30),
                )
                for _ in range(size)
            ]
            required_height = RNG.randint(1, sum(cow[0] for cow in cows) + 5)
            cases.append((cows, required_height))

    for cows, required_height in cases:
        input_text = (
            f'{len(cows)} {required_height}\n'
            + ''.join(f'{height} {weight} {strength}\n'
                      for height, weight, strength in cows)
        )
        expected = brute_best_safety(cows, required_height)
        actual = run('usaco-494', input_text).strip()
        if expected < 0:
            assert actual == 'Mark is too tall'
        else:
            assert int(actual) == expected

    # All twenty cows are required.  Equal unit weights and strength twenty
    # make every ordering stable with a final safety factor of one.
    full_input = '20 20\n' + ('1 1 20\n' * 20)
    assert int(run('usaco-494', full_input)) == 1


def verify_moovie_mooving() -> None:
    def brute_minimum_movies(durations, schedules, target):
        movie_count = len(durations)
        best = movie_count + 1
        seen = set()

        # This oracle explores actual viewing orders and every compatible
        # showing.  It does not use the solution's latest-showtime shortcut.
        def search(current_time, used_mask):
            nonlocal best
            state = (current_time, used_mask)
            if state in seen:
                return
            seen.add(state)

            used_count = bin(used_mask).count('1')
            if current_time >= target:
                best = min(best, used_count)
                return
            if used_count >= best:
                return

            for movie in range(movie_count):
                movie_bit = 1 << movie
                if used_mask & movie_bit:
                    continue
                for start_time in schedules[movie]:
                    finish_time = start_time + durations[movie]
                    if start_time <= current_time < finish_time:
                        search(finish_time, used_mask | movie_bit)

        search(0, 0)
        return -1 if best == movie_count + 1 else best

    cases = [
        ([10], [[0]], 10),
        ([10], [[1]], 10),
        ([10, 10], [[0], [10]], 20),
        ([8, 8], [[0], [7]], 15),
        ([5, 5], [[0], [6]], 10),
        ([50, 40, 30, 20], [[15, 30, 55], [0, 65], [20, 90], [0]], 100),
    ]
    for size in range(1, 8):
        for _ in range(24):
            durations = [RNG.randint(2, 10) for _ in range(size)]
            schedules = []
            for _movie in range(size):
                possible_starts = list(range(0, 23))
                RNG.shuffle(possible_starts)
                showing_count = RNG.randint(1, 5)
                schedules.append(sorted(possible_starts[:showing_count]))
            target = RNG.randint(1, 25)
            cases.append((durations, schedules, target))

    for durations, schedules, target in cases:
        input_text = f'{len(durations)} {target}\n'
        for duration, starts in zip(durations, schedules):
            input_text += (
                f'{duration} {len(starts)} '
                + ' '.join(map(str, starts))
                + '\n'
            )
        actual = int(run('usaco-515', input_text))
        assert actual == brute_minimum_movies(durations, schedules, target)

    # A twenty-movie chain checks the maximum subset allocation and an answer
    # that requires every available movie.
    chain = ''.join(f'1 1 {start}\n' for start in range(20))
    assert int(run('usaco-515', f'20 20\n{chain}')) == 20


def verify_space_jazz() -> None:
    def brute_minimum_insertions(notes):
        @lru_cache(maxsize=None)
        def maximum_existing_pairs(left, right):
            if left > right:
                return 0

            # Leave the first observed note unmatched; an inserted copy can
            # eventually pair with it.  Or match it with any equal observed
            # note and recurse into the two noncrossing regions.
            best = maximum_existing_pairs(left + 1, right)
            for partner in range(left + 1, right + 1):
                if notes[left] == notes[partner]:
                    best = max(
                        best,
                        1
                        + maximum_existing_pairs(left + 1, partner - 1)
                        + maximum_existing_pairs(partner + 1, right),
                    )
            return best

        pair_count = maximum_existing_pairs(0, len(notes) - 1)
        # Every matched observed pair saves the two insertions that those two
        # notes would otherwise need individually.
        return len(notes) - 2 * pair_count

    cases = [
        'a',
        'aa',
        'ab',
        'abba',
        'aagog',
        'ababa',
        'abcabc',
    ]
    alphabet = 'abcd'
    for length in range(1, 11):
        for _ in range(32):
            cases.append(''.join(RNG.choice(alphabet) for _ in range(length)))

    for notes in cases:
        expected = brute_minimum_insertions(notes)
        assert int(run('sapo-15-SpaceJazz', notes + '\n')) == expected

    # The maximum-length equal string is already fully pairable and also
    # checks the cubic loop's largest allocation and boundary indexing.
    assert int(run('sapo-15-SpaceJazz', 'a' * 500 + '\n')) == 0


def verify_modern_art_three() -> None:
    def brute_minimum_strokes(target):
        @lru_cache(maxsize=None)
        def remove_last_strokes(state):
            if not any(state):
                return 0

            best = len(state)
            for left in range(len(state)):
                for right in range(left, len(state)):
                    visible = {
                        state[index]
                        for index in range(left, right + 1)
                        if state[index] != 0
                    }
                    # In reverse, a valid last stroke may span cells already
                    # erased by later strokes, but every still-visible cell it
                    # covers must show one common color.
                    if len(visible) != 1:
                        continue
                    next_state = list(state)
                    for index in range(left, right + 1):
                        if next_state[index] != 0:
                            next_state[index] = 0
                    best = min(
                        best,
                        1 + remove_last_strokes(tuple(next_state)),
                    )
            return best

        return remove_last_strokes(tuple(target))

    cases = [
        [1],
        [1, 1, 1],
        [1, 2, 3, 4],
        [1, 2, 1],
        [1, 2, 3, 2, 1],
        [1, 2, 3, 4, 1, 4, 3, 2, 1, 6],
    ]
    for length in range(1, 9):
        for _ in range(28):
            cases.append([RNG.randint(1, 4) for _ in range(length)])

    for colors in cases:
        expected = brute_minimum_strokes(colors)
        input_text = f'{len(colors)}\n' + ' '.join(map(str, colors)) + '\n'
        assert int(run('usaco-1114', input_text)) == expected

    # The two maximum-size extremes force opposite answers and exercise the
    # complete DP table without making the independent oracle expensive.
    assert int(run('usaco-1114', '300\n' + ' '.join(['7'] * 300) + '\n')) == 1
    distinct = ' '.join(map(str, range(1, 301)))
    assert int(run('usaco-1114', f'300\n{distinct}\n')) == 300


def random_tree(node_count: int):
    """Generate a uniformly parent-attached labeled tree for small oracles."""
    return [
        (vertex, RNG.randrange(vertex))
        for vertex in range(1, node_count)
    ]


def tree_input(node_count: int, edges) -> str:
    return (
        f'{node_count}\n'
        + ''.join(f'{first + 1} {second + 1}\n' for first, second in edges)
    )


def verify_tree_matching() -> None:
    def brute_maximum_matching(node_count, edges):
        best = 0
        # Directly enumerate edge subsets.  A subset is a matching exactly
        # when no endpoint has appeared before.
        for mask in range(1 << len(edges)):
            used = [False] * node_count
            chosen = 0
            valid = True
            for index, (first, second) in enumerate(edges):
                if not (mask >> index & 1):
                    continue
                if used[first] or used[second]:
                    valid = False
                    break
                used[first] = used[second] = True
                chosen += 1
            if valid:
                best = max(best, chosen)
        return best

    for node_count in range(1, 11):
        for _ in range(45):
            edges = random_tree(node_count)
            expected = brute_maximum_matching(node_count, edges)
            actual = int(run('cses-1130', tree_input(node_count, edges)))
            assert actual == expected

    # A maximum-size chain checks both the answer and the nonrecursive design.
    node_count = 200_000
    edges_text = ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, node_count))
    assert int(run('cses-1130', f'{node_count}\n{edges_text}')) == node_count // 2


def verify_independent_set() -> None:
    def brute_count(node_count, edges):
        valid_count = 0
        # A set bit means black.  Reject a mask if any edge has two set bits.
        for mask in range(1 << node_count):
            if all(not (mask >> first & 1 and mask >> second & 1)
                   for first, second in edges):
                valid_count += 1
        return valid_count

    for node_count in range(1, 13):
        for _ in range(36):
            edges = random_tree(node_count)
            expected = brute_count(node_count, edges)
            actual = int(run('ac-IndependentSet', tree_input(node_count, edges)))
            assert actual == expected

    node_count = 100_000
    edges_text = ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, node_count))
    # For a path, independent sets follow Fibonacci: f(n)=f(n-1)+f(n-2).
    before_previous, previous = 1, 2
    for _ in range(2, node_count + 1):
        before_previous, previous = previous, (before_previous + previous) % 1_000_000_007
    assert int(run('ac-IndependentSet', f'{node_count}\n{edges_text}')) == previous


def verify_barn_painting() -> None:
    def brute_count(node_count, edges, fixed):
        valid_count = 0
        # Enumerate all three-color assignments and filter the two constraints
        # directly, independently of the solution's rooted-tree recurrence.
        for colors in product(range(3), repeat=node_count):
            if any(colors[vertex] != color for vertex, color in fixed.items()):
                continue
            if any(colors[first] == colors[second] for first, second in edges):
                continue
            valid_count += 1
        return valid_count

    for node_count in range(1, 9):
        for _ in range(32):
            edges = random_tree(node_count)
            fixed = {
                vertex: RNG.randrange(3)
                for vertex in range(node_count)
                if RNG.random() < 0.40
            }
            expected = brute_count(node_count, edges, fixed)
            input_text = (
                f'{node_count} {len(fixed)}\n'
                + ''.join(f'{first + 1} {second + 1}\n' for first, second in edges)
                + ''.join(f'{vertex + 1} {color + 1}\n' for vertex, color in fixed.items())
            )
            assert int(run('usaco-766', input_text)) == expected

    # Equal fixed colors on one edge make a tiny impossible instance.
    assert int(run('usaco-766', '2 2\n1 2\n1 1\n2 1\n')) == 0

    # With no fixed colors, every tree has 3 * 2^(N-1) valid paintings.
    node_count = 100_000
    edges_text = ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, node_count))
    expected = 3 * pow(2, node_count - 1, 1_000_000_007) % 1_000_000_007
    assert int(run('usaco-766', f'{node_count} 0\n{edges_text}')) == expected


def verify_tree_distances_one() -> None:
    def brute_eccentricities(node_count, edges):
        graph = [[] for _ in range(node_count)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)

        answers = []
        # A fresh BFS from every source is deliberately different from the
        # solution's two rerooting passes and is tiny enough for random cases.
        for source in range(node_count):
            distance = [-1] * node_count
            distance[source] = 0
            queue = deque([source])
            while queue:
                vertex = queue.popleft()
                for next_vertex in graph[vertex]:
                    if distance[next_vertex] != -1:
                        continue
                    distance[next_vertex] = distance[vertex] + 1
                    queue.append(next_vertex)
            answers.append(max(distance))
        return answers

    for node_count in range(1, 18):
        for _ in range(40):
            edges = random_tree(node_count)
            expected = brute_eccentricities(node_count, edges)
            actual = list(map(int, run('cses-1132', tree_input(node_count, edges)).split()))
            assert actual == expected

    # On a path, the farthest endpoint is easy to identify at every index.
    node_count = 200_000
    edges_text = ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, node_count))
    actual = list(map(int, run('cses-1132', f'{node_count}\n{edges_text}').split()))
    expected = [max(vertex, node_count - 1 - vertex) for vertex in range(node_count)]
    assert actual == expected


def verify_tree_painting() -> None:
    def brute_best_game(node_count, edges):
        graph = [[] for _ in range(node_count)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)
        full_mask = (1 << node_count) - 1

        @lru_cache(maxsize=None)
        def best_from(black_mask):
            if black_mask == full_mask:
                return 0

            if black_mask == 0:
                choices = range(node_count)
            else:
                choices = [
                    vertex
                    for vertex in range(node_count)
                    if not (black_mask >> vertex & 1)
                    and any(black_mask >> neighbor & 1 for neighbor in graph[vertex])
                ]

            best = 0
            for chosen in choices:
                # Measure the chosen vertex's white component before painting
                # it, directly following the game rule rather than reroot DP.
                component = 0
                seen = 1 << chosen
                queue = deque([chosen])
                while queue:
                    vertex = queue.popleft()
                    component += 1
                    for next_vertex in graph[vertex]:
                        if black_mask >> next_vertex & 1 or seen >> next_vertex & 1:
                            continue
                        seen |= 1 << next_vertex
                        queue.append(next_vertex)
                best = max(
                    best,
                    component + best_from(black_mask | (1 << chosen)),
                )
            return best

        return best_from(0)

    for node_count in range(2, 10):
        for _ in range(35):
            edges = random_tree(node_count)
            expected = brute_best_game(node_count, edges)
            actual = int(run('cf-1187E', tree_input(node_count, edges)))
            assert actual == expected

    # An endpoint is optimal on a path, producing N + (N-1) + ... + 1.
    node_count = 200_000
    edges_text = ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, node_count))
    expected = node_count * (node_count + 1) // 2
    assert int(run('cf-1187E', f'{node_count}\n{edges_text}')) == expected


def verify_subtree_queries() -> None:
    def subtree_vertices(node_count, edges):
        graph = [[] for _ in range(node_count)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)

        parent = [-1] * node_count
        children = [[] for _ in range(node_count)]
        order = [0]
        for vertex in order:
            for next_vertex in graph[vertex]:
                if next_vertex == parent[vertex]:
                    continue
                parent[next_vertex] = vertex
                children[vertex].append(next_vertex)
                order.append(next_vertex)

        result = []
        # Explicitly walk down from every root. This tiny oracle does not use
        # an Euler tour or any range-sum data structure.
        for root in range(node_count):
            members = []
            pending = [root]
            while pending:
                vertex = pending.pop()
                members.append(vertex)
                pending.extend(children[vertex])
            result.append(members)
        return result

    for node_count in range(1, 19):
        for _ in range(35):
            edges = random_tree(node_count)
            members = subtree_vertices(node_count, edges)
            values = [RNG.randint(1, 50) for _ in range(node_count)]
            initial_values = values.copy()
            operations = []
            expected = []
            for _ in range(75):
                vertex = RNG.randrange(node_count)
                if RNG.random() < 0.48:
                    new_value = RNG.randint(1, 10**9)
                    values[vertex] = new_value
                    operations.append(f'1 {vertex + 1} {new_value}')
                else:
                    operations.append(f'2 {vertex + 1}')
                    expected.append(sum(values[item] for item in members[vertex]))

            input_text = (
                f'{node_count} {len(operations)}\n'
                + ' '.join(map(str, initial_values)) + '\n'
                + ''.join(f'{first + 1} {second + 1}\n' for first, second in edges)
                + '\n'.join(operations) + '\n'
            )
            actual = list(map(int, run('cses-1137', input_text).split()))
            assert actual == expected

    # A maximum-depth tree catches recursive DFS implementations and checks
    # that 64-bit subtree sums survive the largest values.
    node_count = 200_000
    edges_text = ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, node_count))
    input_text = (
        f'{node_count} 3\n'
        + ' '.join(['1000000000'] * node_count) + '\n'
        + edges_text
        + f'2 1\n1 {node_count} 1\n2 1\n'
    )
    assert list(map(int, run('cses-1137', input_text).split())) == [
        200_000_000_000_000,
        199_999_000_000_001,
    ]


def verify_distinct_colors() -> None:
    def brute_answers(node_count, colors, edges):
        graph = [[] for _ in range(node_count)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)

        parent = [-1] * node_count
        children = [[] for _ in range(node_count)]
        order = [0]
        for vertex in order:
            for next_vertex in graph[vertex]:
                if next_vertex == parent[vertex]:
                    continue
                parent[next_vertex] = vertex
                children[vertex].append(next_vertex)
                order.append(next_vertex)

        answers = []
        # Build the color set of each subtree from scratch. This intentionally
        # shares neither the Euler flattening nor the Fenwick invariant.
        for root in range(node_count):
            seen_colors = set()
            pending = [root]
            while pending:
                vertex = pending.pop()
                seen_colors.add(colors[vertex])
                pending.extend(children[vertex])
            answers.append(len(seen_colors))
        return answers

    for node_count in range(1, 24):
        for _ in range(45):
            edges = random_tree(node_count)
            colors = [RNG.randint(1, 9) for _ in range(node_count)]
            expected = brute_answers(node_count, colors, edges)
            input_text = (
                f'{node_count}\n' + ' '.join(map(str, colors)) + '\n'
                + ''.join(f'{first + 1} {second + 1}\n' for first, second in edges)
            )
            actual = list(map(int, run('cses-1139', input_text).split()))
            assert actual == expected

    # Unique colors on a long path make every suffix answer predictable and
    # verify that iterative traversal handles the maximum depth.
    node_count = 200_000
    colors_text = ' '.join(map(str, range(1, node_count + 1)))
    edges_text = ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, node_count))
    actual = list(map(int, run(
        'cses-1139', f'{node_count}\n{colors_text}\n{edges_text}'
    ).split()))
    assert actual == list(range(node_count, 0, -1))


def verify_company_queries_two() -> None:
    def brute_lca(first, second, parent):
        # This deliberately simple oracle records every ancestor of the first
        # endpoint, then walks the second endpoint upward to its first match.
        first_ancestors = set()
        while True:
            first_ancestors.add(first)
            if parent[first] == first:
                break
            first = parent[first]

        while second not in first_ancestors:
            second = parent[second]
        return second

    for node_count in range(1, 55):
        for _ in range(35):
            # Choosing a smaller-numbered boss matches the special ordering
            # guaranteed by the Company Queries II input.
            parent = [0] + [RNG.randrange(vertex) for vertex in range(1, node_count)]
            queries = [
                (RNG.randrange(node_count), RNG.randrange(node_count))
                for _ in range(100)
            ]
            expected = [
                brute_lca(first, second, parent) + 1
                for first, second in queries
            ]
            input_text = (
                f'{node_count} {len(queries)}\n'
                + (' '.join(str(boss + 1) for boss in parent[1:]) + '\n'
                   if node_count > 1 else '\n')
                + ''.join(f'{first + 1} {second + 1}\n' for first, second in queries)
            )
            actual = list(map(int, run('cses-1688', input_text).split()))
            assert actual == expected

    # A maximum-depth hierarchy checks every lifting level without recursion.
    node_count = 200_000
    bosses = ' '.join(map(str, range(1, node_count)))
    queries = [(node_count, 1), (node_count, node_count // 2),
               (131_073, 65_537), (node_count, node_count)]
    input_text = (
        f'{node_count} {len(queries)}\n{bosses}\n'
        + ''.join(f'{first} {second}\n' for first, second in queries)
    )
    assert list(map(int, run('cses-1688', input_text).split())) == [
        1, node_count // 2, 65_537, node_count,
    ]


def verify_distance_queries() -> None:
    def brute_distances(node_count, edges):
        graph = [[] for _ in range(node_count)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)

        distances = []
        for source in range(node_count):
            distance = [-1] * node_count
            distance[source] = 0
            queue = deque([source])
            while queue:
                vertex = queue.popleft()
                for next_vertex in graph[vertex]:
                    if distance[next_vertex] != -1:
                        continue
                    distance[next_vertex] = distance[vertex] + 1
                    queue.append(next_vertex)
            distances.append(distance)
        return distances

    for node_count in range(1, 45):
        for _ in range(35):
            edges = random_tree(node_count)
            distances = brute_distances(node_count, edges)
            queries = [
                (RNG.randrange(node_count), RNG.randrange(node_count))
                for _ in range(100)
            ]
            expected = [distances[first][second] for first, second in queries]
            input_text = (
                f'{node_count} {len(queries)}\n'
                + ''.join(f'{first + 1} {second + 1}\n' for first, second in edges)
                + ''.join(f'{first + 1} {second + 1}\n' for first, second in queries)
            )
            actual = list(map(int, run('cses-1135', input_text).split()))
            assert actual == expected

    # The longest legal path verifies iterative traversal and deep lifting.
    node_count = 200_000
    edges_text = ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, node_count))
    queries = [(1, node_count), (50_000, 150_000),
               (node_count, node_count), (1, 1)]
    input_text = (
        f'{node_count} {len(queries)}\n{edges_text}'
        + ''.join(f'{first} {second}\n' for first, second in queries)
    )
    assert list(map(int, run('cses-1135', input_text).split())) == [
        node_count - 1, 100_000, 0, 0,
    ]


def verify_building_construction() -> None:
    def brute_minimum(heights, prices):
        return min(
            sum(abs(target - height) * price
                for height, price in zip(heights, prices))
            for target in range(max(heights) + 1)
        )

    cases = [
        ([1, 2, 3], [10, 100, 1000]),
        ([0], [10_000]),
        ([0, 10], [1, 1]),
        ([0, 5, 10], [0, 0, 0]),
        ([10_000] * 5, [10_000] * 5),
    ]
    for _ in range(350):
        size = RNG.randint(1, 10)
        cases.append((
            [RNG.randint(0, 35) for _ in range(size)],
            [RNG.randint(0, 40) for _ in range(size)],
        ))

    input_text = str(len(cases)) + '\n' + ''.join(
        f"{len(heights)}\n"
        + ' '.join(map(str, heights)) + '\n'
        + ' '.join(map(str, prices)) + '\n'
        for heights, prices in cases
    )
    actual = list(map(int, run('spoj-KOPC12A', input_text).split()))
    expected = [brute_minimum(heights, prices) for heights, prices in cases]
    assert actual == expected

    # Maximum legal values require a 64-bit total even though each input
    # value fits comfortably in a 32-bit integer.
    size = 10_000
    heights = [0] * (size // 2) + [10_000] * (size // 2)
    prices = [10_000] * size
    input_text = (
        f"1\n{size}\n"
        + ' '.join(map(str, heights)) + '\n'
        + ' '.join(map(str, prices)) + '\n'
    )
    assert int(run('spoj-KOPC12A', input_text)) == 500_000_000_000


def verify_police_patrol() -> None:
    def brute_minimum(positions, capacity):
        best = 10**30
        for station in range(min(positions), max(positions) + 1):
            left = [value for value in positions if value < station]
            right = [value for value in positions if value > station]

            # The lists remain sorted.  Every capacity-sized block starts
            # with the farthest still-uncollected criminal on that side.
            left_one_way = sum(
                station - left[index]
                for index in range(0, len(left), capacity)
            )
            right_one_way = sum(
                right[index] - station
                for index in range(len(right) - 1, -1, -capacity)
            )
            best = min(best, 2 * (left_one_way + right_one_way))
        return best

    cases = [
        ([1, 2, 3], 6),
        ([0], 369),
        ([-7, -6, -3, -1, 1], 5),
        ([-5, -5, 0, 5, 5], 1),
    ]
    for _ in range(400):
        size = RNG.randint(1, 11)
        positions = sorted(RNG.randint(-18, 18) for _ in range(size))
        capacity = RNG.randint(1, size + 3)
        cases.append((positions, capacity))

    for positions, capacity in cases:
        input_text = (
            f"{len(positions)} {capacity}\n"
            + ' '.join(map(str, positions)) + '\n'
        )
        assert int(run('cf-427E', input_text)) == brute_minimum(
            positions, capacity
        )

    # Exercise the full input-size bound while keeping the oracle obvious.
    size = 1_000_000
    input_text = f"{size} 1\n" + ('0 ' * size) + '\n'
    assert int(run('cf-427E', input_text)) == 0


def verify_restorer_distance() -> None:
    def cost_at(heights, add_cost, remove_cost, move_cost, target):
        move_cost = min(move_cost, add_cost + remove_cost)
        missing = sum(max(0, target - value) for value in heights)
        extra = sum(max(0, value - target) for value in heights)
        moved = min(missing, extra)
        return (
            moved * move_cost
            + (missing - moved) * add_cost
            + (extra - moved) * remove_cost
        )

    def brute_minimum(heights, add_cost, remove_cost, move_cost):
        return min(
            cost_at(heights, add_cost, remove_cost, move_cost, target)
            for target in range(max(heights) + 1)
        )

    cases = [
        ([1, 3, 8], 1, 100, 100),
        ([1, 3, 8], 100, 1, 100),
        ([1, 3, 8], 100, 100, 1),
        ([5, 5, 5], 7, 9, 3),
        ([0, 10], 0, 5, 100),
        ([0, 10], 5, 0, 100),
    ]
    for _ in range(400):
        size = RNG.randint(1, 10)
        cases.append((
            [RNG.randint(0, 35) for _ in range(size)],
            RNG.randint(0, 20),
            RNG.randint(0, 20),
            RNG.randint(0, 30),
        ))

    for heights, add_cost, remove_cost, move_cost in cases:
        input_text = (
            f"{len(heights)} {add_cost} {remove_cost} {move_cost}\n"
            + ' '.join(map(str, heights)) + '\n'
        )
        assert int(run('cf-1355E', input_text)) == brute_minimum(
            heights, add_cost, remove_cost, move_cost
        )

    # A large symmetric case has the same cost at every target and verifies
    # that totals around 5e17 do not overflow.
    size = 100_000
    heights = [0] * (size // 2) + [1_000_000_000] * (size // 2)
    input_text = (
        f"{size} 10000 10000 20000\n"
        + ' '.join(map(str, heights)) + '\n'
    )
    assert int(run('cf-1355E', input_text)) == 500_000_000_000_000_000


def verify_game_with_triangles() -> None:
    def brute_scores(lower, upper):
        points = [(0, value) for value in lower]
        points += [(1, value) for value in upper]
        point_count = len(points)

        # Enumerate every possible non-collinear triangle.  Its three-bit
        # mask lets the DP reject triangles that reuse an erased point.
        triangles = []
        for chosen in combinations(range(point_count), 3):
            rows = [points[index][0] for index in chosen]
            if rows.count(0) not in (1, 2):
                continue
            paired_row = 0 if rows.count(0) == 2 else 1
            paired_x = [
                points[index][1]
                for index in chosen
                if points[index][0] == paired_row
            ]
            area = abs(paired_x[0] - paired_x[1])
            mask = sum(1 << index for index in chosen)
            triangles.append((mask, area))

        # This oracle knows nothing about prefix sums or concave search: it
        # tries every sequence of disjoint triangles on the small instance.
        best_by_mask = {0: 0}
        for mask in range(1 << point_count):
            if mask not in best_by_mask:
                continue
            for triangle_mask, area in triangles:
                if mask & triangle_mask:
                    continue
                combined = mask | triangle_mask
                best_by_mask[combined] = max(
                    best_by_mask.get(combined, -1),
                    best_by_mask[mask] + area,
                )

        maximum = min(len(lower), len(upper), point_count // 3)
        scores = [0] * (maximum + 1)
        for mask, score in best_by_mask.items():
            used = bin(mask).count('1')
            if used % 3 == 0 and used // 3 <= maximum:
                scores[used // 3] = max(scores[used // 3], score)
        return scores[1:]

    cases = [
        ([0], [0]),
        ([0], [-1, 0, 1]),
        ([0, 100], [-100, -50, 0, 50]),
        ([-1_000_000_000, -999_999_999, 0, 999_999_999, 1_000_000_000],
         [-1_000_000_000, -500_000_000, 0, 500_000_000, 1_000_000_000]),
    ]
    for _ in range(140):
        lower_count = RNG.randint(1, 4)
        upper_count = RNG.randint(1, 4)
        lower = RNG.sample(range(-12, 13), lower_count)
        upper = RNG.sample(range(-12, 13), upper_count)
        cases.append((lower, upper))

    input_text = str(len(cases)) + '\n' + ''.join(
        f"{len(lower)} {len(upper)}\n"
        + ' '.join(map(str, lower)) + '\n'
        + ' '.join(map(str, upper)) + '\n'
        for lower, upper in cases
    )
    output_lines = iter(run('cf-2063D', input_text).splitlines())
    for lower, upper in cases:
        expected = brute_scores(lower, upper)
        actual_count = int(next(output_lines))
        assert actual_count == len(expected)
        actual = [] if actual_count == 0 else list(map(int, next(output_lines).split()))
        assert actual == expected
    assert list(output_lines) == []


def verify_freefall() -> None:
    def value(initial, cost, operations):
        return cost * operations + initial / sqrt(operations + 1)

    # Exhaustive enumeration is an independent oracle for small values.
    for _ in range(500):
        initial = RNG.randint(1, 1200)
        cost = RNG.randint(1, 1200)
        expected = min(
            value(initial, cost, operations)
            for operations in range(initial // cost + 1)
        )
        actual = float(run('ac-freefall', f'{initial} {cost}\n'))
        assert abs(actual - expected) <= 1e-9 * max(1.0, expected)

    # For huge inputs, calculus locates the continuous minimum.  Convexity
    # means the best integer is among nearby floor/ceiling candidates.
    for initial, cost in (
        (10, 1),
        (5, 10),
        (10**18, 100),
        (10**18, 1),
        (10**18, 10**18),
    ):
        center = (initial / (2.0 * cost)) ** (2.0 / 3.0) - 1.0
        base = max(0, floor(center))
        candidates = {0}
        candidates.update(
            operation
            for operation in range(max(0, base - 20), base + 21)
        )
        expected = min(value(initial, cost, operation) for operation in candidates)
        actual = float(run('ac-freefall', f'{initial} {cost}\n'))
        assert abs(actual - expected) <= 1e-11 * max(1.0, expected)


def verify_searching_for_strings() -> None:
    def brute(needle: str, haystack: str) -> int:
        length = len(needle)
        wanted = sorted(needle)
        return len({
            haystack[start:start + length]
            for start in range(len(haystack) - length + 1)
            if sorted(haystack[start:start + length]) == wanted
        })

    # Small random cases use the literal substrings as an independent oracle,
    # so this checks both the anagram filter and distinctness bookkeeping.
    for _ in range(700):
        needle_length = RNG.randint(1, 9)
        haystack_length = RNG.randint(1, 18)
        needle = ''.join(RNG.choice('abcd') for _ in range(needle_length))
        haystack = ''.join(RNG.choice('abcd') for _ in range(haystack_length))
        expected = brute(needle, haystack)
        actual = int(run(
            'ccc-SearchingForStrings',
            f'{needle}\n{haystack}\n',
        ))
        assert actual == expected

    # Exercise the official maximum length and a huge run of overlapping
    # matching windows.  Every window is the same ordering, so the answer is 1.
    needle = 'a' * 100_000
    haystack = 'a' * 200_000
    assert int(run(
        'ccc-SearchingForStrings',
        f'{needle}\n{haystack}\n',
    )) == 1


def verify_censoring() -> None:
    def brute(source: str, forbidden: str) -> str:
        # Follow the statement literally: locate the leftmost copy, erase it,
        # and start the search again until no copy remains.
        while True:
            position = source.find(forbidden)
            if position == -1:
                return source
            source = source[:position] + source[position + len(forbidden):]

    for _ in range(900):
        source = ''.join(RNG.choice('abc') for _ in range(RNG.randint(1, 24)))
        forbidden = ''.join(RNG.choice('abc') for _ in range(RNG.randint(1, 7)))
        expected = brute(source, forbidden)
        actual = run('usaco-529', f'{source}\n{forbidden}\n').rstrip('\n')
        assert actual == expected

    # This overlap-heavy case repeatedly creates and deletes suffix matches.
    source = 'a' * 200_001
    actual = run('usaco-529', f'{source}\naa\n').rstrip('\n')
    assert actual == 'a'


def verify_palindromic_partitions() -> None:
    def brute(text: str) -> int:
        # A length-n string has 2^(n-1) possible placements of cuts.  Enumerate
        # all of them for small n and keep the longest palindromic chunk list.
        best = 1
        for cut_mask in range(1 << (len(text) - 1)):
            chunks = []
            start = 0
            for position in range(len(text) - 1):
                if cut_mask & (1 << position):
                    chunks.append(text[start:position + 1])
                    start = position + 1
            chunks.append(text[start:])
            if chunks == chunks[::-1]:
                best = max(best, len(chunks))
        return best

    cases = [
        ''.join(RNG.choice('abc') for _ in range(RNG.randint(1, 10)))
        for _ in range(1_200)
    ]
    expected = [brute(text) for text in cases]
    input_text = str(len(cases)) + '\n' + '\n'.join(cases) + '\n'
    actual = list(map(int, run(
        'ceoi-17-PalindromicPartitions', input_text
    ).split()))
    assert actual == expected

    # Every character can be its own matching chunk in an all-equal string.
    maximum = 'a' * 1_000_000
    assert int(run(
        'ceoi-17-PalindromicPartitions', f'1\n{maximum}\n'
    )) == len(maximum)


def verify_check_transcription() -> None:
    def brute(pattern: str, target: str) -> int:
        answer = 0
        zero_count = pattern.count('0')
        one_count = len(pattern) - zero_count

        # Literal slicing and expansion form an oracle independent of hashing.
        for zero_length in range(1, len(target) + 1):
            remaining = len(target) - zero_count * zero_length
            if remaining <= 0 or remaining % one_count:
                continue
            one_length = remaining // one_count

            position = 0
            replacements = {}
            valid = True
            for symbol in pattern:
                length = zero_length if symbol == '0' else one_length
                block = target[position:position + length]
                position += length
                if symbol in replacements and replacements[symbol] != block:
                    valid = False
                    break
                replacements[symbol] = block
            if valid and replacements['0'] != replacements['1']:
                answer += 1
        return answer

    for _ in range(900):
        while True:
            pattern = ''.join(
                RNG.choice('01') for _ in range(RNG.randint(2, 9))
            )
            if '0' in pattern and '1' in pattern:
                break
        target = ''.join(
            RNG.choice('abc') for _ in range(RNG.randint(1, 20))
        )
        expected = brute(pattern, target)
        actual = int(run('cf-1056E', f'{pattern}\n{target}\n'))
        assert actual == expected

    # The rare symbol occurs once and the frequent symbol occurs 99,999
    # times.  Enumerating the wrong symbol would be far too expensive.
    pattern = '0' * 99_999 + '1'
    target = 'a' * 1_000_000
    assert int(run('cf-1056E', f'{pattern}\n{target}\n')) == 9


def verify_fullmetal_alchemist_two() -> None:
    def merge(left: str, right: str) -> str:
        if right in left:
            return left
        overlap = 0
        for length in range(1, min(len(left), len(right)) + 1):
            if left[-length:] == right[:length]:
                overlap = length
        return left + right[overlap:]

    def brute(phrases: list[str]) -> int:
        # Test every order and build strings literally.  This oracle does not
        # use KMP, masks, or the C++ transition table.
        best = sum(map(len, phrases))
        for order in permutations(phrases):
            combined = ''
            for phrase in order:
                combined = merge(combined, phrase)
            if all(phrase in combined for phrase in phrases):
                best = min(best, len(combined))
        return best

    fixed = [
        ['abc'],
        ['abc', 'abc'],
        ['bc', 'abcd'],
        ['ab', 'bc', 'ca'],
        ['aaaa', 'aaa', 'aa', 'a'],
    ]
    cases = fixed[:]
    for _ in range(260):
        count = RNG.randint(1, 7)
        cases.append([
            ''.join(RNG.choice('abc') for _ in range(RNG.randint(1, 6)))
            for _ in range(count)
        ])

    for phrases in cases:
        input_text = f'{len(phrases)}\n' + '\n'.join(phrases) + '\n'
        assert int(run('cf-104048K', input_text)) == brute(phrases)

    longest = 'a' * 10_000
    input_text = f'3\n{longest}\n{longest[:-1]}\n{longest}\n'
    assert int(run('cf-104048K', input_text)) == 10_000


def verify_prefix_equality() -> None:
    for _ in range(320):
        length = RNG.randint(1, 24)
        first = [RNG.randint(1, 15) for _ in range(length)]
        second = [RNG.randint(1, 18) for _ in range(length)]
        queries = [
            (RNG.randint(1, length), RNG.randint(1, length))
            for _ in range(80)
        ]
        expected = [
            'Yes' if set(first[:x]) == set(second[:y]) else 'No'
            for x, y in queries
        ]
        input_text = (
            f'{length}\n'
            + ' '.join(map(str, first)) + '\n'
            + ' '.join(map(str, second)) + '\n'
            + f'{len(queries)}\n'
            + ''.join(f'{x} {y}\n' for x, y in queries)
        )
        actual = run('ac-PrefixEquality', input_text).split()
        assert actual == expected

    length = 200_000
    repeated = '1000000000 ' * length
    input_text = (
        f'{length}\n{repeated}\n{repeated}\n3\n1 1\n{length} 1\n{length} {length}\n'
    )
    assert run('ac-PrefixEquality', input_text).split() == ['Yes', 'Yes', 'Yes']


def verify_meet_in_the_middle() -> None:
    def brute(values: list[int], target: int) -> int:
        answer = 0
        for mask in range(1 << len(values)):
            total = sum(
                values[index]
                for index in range(len(values))
                if mask & (1 << index)
            )
            answer += total == target
        return answer

    for _ in range(700):
        length = RNG.randint(1, 16)
        values = [RNG.randint(1, 20) for _ in range(length)]
        target = RNG.randint(1, 100)
        expected = brute(values, target)
        input_text = (
            f'{length} {target}\n' + ' '.join(map(str, values)) + '\n'
        )
        assert int(run('cses-1628', input_text)) == expected

    # Every size-20 subset works, so this also verifies 64-bit multiplicity.
    values = [1] * 40
    input_text = '40 20\n' + ' '.join(map(str, values)) + '\n'
    assert int(run('cses-1628', input_text)) == comb(40, 20)


def verify_maximum_subsequence() -> None:
    def brute(values: list[int], modulus: int) -> int:
        best = 0
        for mask in range(1 << len(values)):
            total = sum(
                values[index]
                for index in range(len(values))
                if mask & (1 << index)
            )
            best = max(best, total % modulus)
        return best

    for _ in range(700):
        length = RNG.randint(1, 16)
        modulus = RNG.randint(1, 60)
        values = [RNG.randint(1, 150) for _ in range(length)]
        expected = brute(values, modulus)
        input_text = (
            f'{length} {modulus}\n' + ' '.join(map(str, values)) + '\n'
        )
        assert int(run('cf-888E', input_text)) == expected

    values = [1_000_000_000] * 35
    input_text = '35 1000000000\n' + ' '.join(map(str, values)) + '\n'
    assert int(run('cf-888E', input_text)) == 0


def verify_robot_instructions() -> None:
    def brute(moves: list[tuple[int, int]], goal: tuple[int, int]) -> list[int]:
        answer = [0] * (len(moves) + 1)
        for mask in range(1 << len(moves)):
            x = 0
            y = 0
            used = 0
            for index, (dx, dy) in enumerate(moves):
                if mask & (1 << index):
                    x += dx
                    y += dy
                    used += 1
            if used and (x, y) == goal:
                answer[used] += 1
        return answer[1:]

    for _ in range(450):
        length = RNG.randint(1, 14)
        moves = []
        while len(moves) < length:
            move = (RNG.randint(-5, 5), RNG.randint(-5, 5))
            if move != (0, 0):
                moves.append(move)
        while True:
            goal = (RNG.randint(-12, 12), RNG.randint(-12, 12))
            if goal != (0, 0):
                break
        expected = brute(moves, goal)
        input_text = (
            f'{length}\n{goal[0]} {goal[1]}\n'
            + ''.join(f'{x} {y}\n' for x, y in moves)
        )
        actual = list(map(int, run('usaco-1207', input_text).split()))
        assert actual == expected

    # The only winning subsets choose exactly twenty of forty identical moves.
    input_text = '40\n20 0\n' + '1 0\n' * 40
    actual = list(map(int, run('usaco-1207', input_text).split()))
    expected = [0] * 40
    expected[19] = comb(40, 20)
    assert actual == expected


def verify_xor_paths() -> None:
    def brute(grid: list[list[int]], target: int) -> int:
        rows = len(grid)
        columns = len(grid[0])

        def visit(row: int, column: int, path_xor: int) -> int:
            path_xor ^= grid[row][column]
            if row == rows - 1 and column == columns - 1:
                return path_xor == target

            answer = 0
            if row + 1 < rows:
                answer += visit(row + 1, column, path_xor)
            if column + 1 < columns:
                answer += visit(row, column + 1, path_xor)
            return answer

        return visit(0, 0, 0)

    for _ in range(550):
        rows = RNG.randint(1, 6)
        columns = RNG.randint(1, 6)
        grid = [
            [RNG.randrange(1 << 10) for _ in range(columns)]
            for _ in range(rows)
        ]
        target = RNG.randrange(1 << 10)
        expected = brute(grid, target)
        input_text = (
            f'{rows} {columns} {target}\n'
            + ''.join(' '.join(map(str, row)) + '\n' for row in grid)
        )
        assert int(run('cf-1006F', input_text)) == expected

    # Every monotone path through an all-zero maximum grid is valid.  This
    # checks the largest path count and both recursion depths.
    input_text = '20 20 0\n' + ('0 ' * 20 + '\n') * 20
    assert int(run('cf-1006F', input_text)) == comb(38, 19)

    # Values and target use the full advertised 64-bit range.
    big = 10**18
    assert int(run('cf-1006F', f'1 2 {big}\n0 {big}\n')) == 1


def verify_tenzing_and_balls() -> None:
    def brute(values: tuple[int, ...]) -> int:
        @lru_cache(maxsize=None)
        def solve(state: tuple[int, ...]) -> int:
            best = 0
            for left in range(len(state)):
                for right in range(left + 1, len(state)):
                    if state[left] != state[right]:
                        continue
                    removed = right - left + 1
                    remaining = state[:left] + state[right + 1:]
                    best = max(best, removed + solve(remaining))
            return best

        return solve(values)

    cases = []
    expected = []
    for _ in range(350):
        length = RNG.randint(1, 8)
        values = tuple(RNG.randint(1, length) for _ in range(length))
        cases.append(values)
        expected.append(brute(values))

    input_text = str(len(cases)) + '\n' + ''.join(
        f'{len(values)}\n{" ".join(map(str, values))}\n'
        for values in cases
    )
    actual = list(map(int, run('cf-1842C', input_text).split()))
    assert actual == expected

    length = 200_000
    input_text = f'1\n{length}\n' + ('1 ' * length) + '\n'
    assert int(run('cf-1842C', input_text)) == length


def verify_island_travels() -> None:
    directions = ((1, 0), (0, 1), (-1, 0), (0, -1))

    def oracle(grid: list[str]) -> int:
        rows = len(grid)
        columns = len(grid[0])
        island = [[-1] * columns for _ in range(rows)]
        island_count = 0

        # This verifier deliberately uses a simple list frontier instead of
        # sharing the solution's queue-based flood-fill implementation.
        for start_row in range(rows):
            for start_column in range(columns):
                if grid[start_row][start_column] != 'X' or island[start_row][start_column] != -1:
                    continue
                frontier = [(start_row, start_column)]
                island[start_row][start_column] = island_count
                for row, column in frontier:
                    for dr, dc in directions:
                        nr, nc = row + dr, column + dc
                        if not (0 <= nr < rows and 0 <= nc < columns):
                            continue
                        if grid[nr][nc] == 'X' and island[nr][nc] == -1:
                            island[nr][nc] = island_count
                            frontier.append((nr, nc))
                island_count += 1

        costs = [[10**9] * island_count for _ in range(island_count)]
        for source in range(island_count):
            distance = [[10**9] * columns for _ in range(rows)]
            heap = []
            for row in range(rows):
                for column in range(columns):
                    if island[row][column] == source:
                        distance[row][column] = 0
                        heapq.heappush(heap, (0, row, column))

            # Heap Dijkstra is slower but algorithmically independent from the
            # production 0-1 deque and is ideal on these tiny maps.
            while heap:
                current, row, column = heapq.heappop(heap)
                if current != distance[row][column]:
                    continue
                for dr, dc in directions:
                    nr, nc = row + dr, column + dc
                    if not (0 <= nr < rows and 0 <= nc < columns):
                        continue
                    if grid[nr][nc] == '.':
                        continue
                    candidate = current + (grid[nr][nc] == 'S')
                    if candidate < distance[nr][nc]:
                        distance[nr][nc] = candidate
                        heapq.heappush(heap, (candidate, nr, nc))

            for row in range(rows):
                for column in range(columns):
                    target = island[row][column]
                    if target != -1:
                        costs[source][target] = min(
                            costs[source][target], distance[row][column]
                        )

        # Tiny random maps have few islands, so enumerating every visit order
        # is a direct oracle for the subset DP.
        return min(
            sum(costs[order[index]][order[index + 1]]
                for index in range(island_count - 1))
            for order in permutations(range(island_count))
        )

    fixed = [
        ['X'],
        ['XSXSX'],
        ['X.X', 'SSS', 'X.X'],
        ['XXSS', 'XSSX', 'SSSX'],
    ]
    for grid in fixed:
        input_text = f'{len(grid)} {len(grid[0])}\n' + '\n'.join(grid) + '\n'
        assert int(run('usaco-230', input_text)) == oracle(grid)

    for _ in range(240):
        rows = RNG.randint(1, 4)
        columns = RNG.randint(1, 5)
        while True:
            grid = [
                ''.join('X' if RNG.random() < 0.42 else 'S'
                        for _ in range(columns))
                for _ in range(rows)
            ]
            if any('X' in row for row in grid):
                break
        expected = oracle(grid)
        input_text = f'{rows} {columns}\n' + '\n'.join(grid) + '\n'
        assert int(run('usaco-230', input_text)) == expected

    # Alternating land and shallow water creates the maximum fifteen islands.
    chain = 'XS' * 14 + 'X'
    assert int(run('usaco-230', f'1 {len(chain)}\n{chain}\n')) == 14


def verify_set_to_max() -> None:
    def reachable(start: tuple[int, ...]) -> set[tuple[int, ...]]:
        """Enumerate every array obtainable by literal interval operations."""
        seen = {start}
        queue = deque([start])
        while queue:
            state = queue.popleft()
            for left in range(len(state)):
                maximum = 0
                for right in range(left, len(state)):
                    maximum = max(maximum, state[right])
                    candidate = (
                        state[:left]
                        + (maximum,) * (right - left + 1)
                        + state[right + 1:]
                    )
                    if candidate not in seen:
                        seen.add(candidate)
                        queue.append(candidate)
        return seen

    cases = [
        ((1,), (1,)),
        ((1, 1), (1, 2)),
        ((1, 3, 1), (3, 3, 1)),
        ((3, 1, 2), (3, 2, 2)),
        ((2, 1, 3, 1), (2, 3, 3, 1)),
    ]
    for _ in range(180):
        length = RNG.randint(1, 6)
        original = tuple(RNG.randint(1, length) for _ in range(length))
        target = tuple(RNG.randint(1, length) for _ in range(length))
        cases.append((original, target))

    expected = [target in reachable(original) for original, target in cases]
    input_text = str(len(cases)) + '\n' + ''.join(
        f'{len(original)}\n'
        + ' '.join(map(str, original)) + '\n'
        + ' '.join(map(str, target)) + '\n'
        for original, target in cases
    )
    actual = [token == 'YES' for token in run('cf-1904D2', input_text).split()]
    assert actual == expected

    # Maximum total input length; every position is already correct.
    length = 200_000
    values = '1 ' * length
    assert run('cf-1904D2', f'1\n{length}\n{values}\n{values}\n').strip() == 'YES'


def verify_robot_collisions() -> None:
    def simulate(
        positions: list[int], directions: list[str], wall: int
    ) -> list[int]:
        """Use literal one-second motion; integer collisions happen at integer times."""
        count = len(positions)
        current = positions[:]
        velocity = [1 if direction == 'R' else -1 for direction in directions]
        active = [True] * count
        answer = [-1] * count

        # With no explosions, every robot's reflected state repeats after 2M
        # seconds. If the remaining configuration survives one full period,
        # it survives forever.
        for time in range(1, 2 * wall + 1):
            for index in range(count):
                if not active[index]:
                    continue
                current[index] += velocity[index]
                if current[index] == 0:
                    velocity[index] = 1
                elif current[index] == wall:
                    velocity[index] = -1

            at_position: dict[int, list[int]] = {}
            for index in range(count):
                if active[index]:
                    at_position.setdefault(current[index], []).append(index)

            for meeting in at_position.values():
                if len(meeting) < 2:
                    continue
                for index in meeting:
                    active[index] = False
                    answer[index] = time

        return answer

    cases = []
    for _ in range(500):
        wall = RNG.randint(2, 12)
        count = RNG.randint(1, min(8, wall - 1))
        positions = RNG.sample(range(1, wall), count)
        directions = [RNG.choice('LR') for _ in range(count)]
        cases.append((positions, directions, wall))

    input_text = str(len(cases)) + '\n' + ''.join(
        f'{len(positions)} {wall}\n'
        + ' '.join(map(str, positions)) + '\n'
        + ' '.join(directions) + '\n'
        for positions, directions, wall in cases
    )
    output_lines = run('cf-1525C', input_text).strip().splitlines()
    assert len(output_lines) == len(cases)
    for line, (positions, directions, wall) in zip(output_lines, cases):
        assert list(map(int, line.split())) == simulate(positions, directions, wall)

    # Exercise the advertised total N with a single large sorted case.
    count = 300_000
    positions = ' '.join(map(str, range(1, count + 1)))
    directions = 'R ' * count
    actual = run(
        'cf-1525C',
        f'1\n{count} 100000000\n{positions}\n{directions}\n',
    ).split()
    assert len(actual) == count


def verify_sinking_land() -> None:
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    def oracle(grid: list[list[int]], years: int) -> list[int]:
        height = len(grid)
        width = len(grid[0])
        answer = []

        # Recompute boundary reachability from scratch each year. This is much
        # slower than the production buckets but makes an independent oracle.
        for year in range(1, years + 1):
            flooded = [[False] * width for _ in range(height)]
            queue = deque()

            def add(row: int, column: int) -> None:
                if not flooded[row][column] and grid[row][column] <= year:
                    flooded[row][column] = True
                    queue.append((row, column))

            for row in range(height):
                add(row, 0)
                add(row, width - 1)
            for column in range(width):
                add(0, column)
                add(height - 1, column)

            while queue:
                row, column = queue.popleft()
                for dr, dc in directions:
                    next_row, next_column = row + dr, column + dc
                    if 0 <= next_row < height and 0 <= next_column < width:
                        add(next_row, next_column)

            sunk = sum(sum(row) for row in flooded)
            answer.append(height * width - sunk)
        return answer

    fixed = [
        ([[10, 2, 10], [3, 1, 4], [10, 5, 10]], 5),
        ([[2, 2, 3, 3, 3], [2, 1, 2, 1, 3], [2, 2, 3, 3, 3]], 3),
        ([[1, 5, 1, 5, 1]], 5),
        ([[1], [3], [2], [7]], 7),
    ]
    cases = fixed[:]
    for _ in range(320):
        height = RNG.randint(1, 5)
        width = RNG.randint(1, 5)
        years = RNG.randint(1, 8)
        grid = [
            [RNG.randint(1, 10) for _ in range(width)]
            for _ in range(height)
        ]
        cases.append((grid, years))

    for grid, years in cases:
        input_text = (
            f'{len(grid)} {len(grid[0])} {years}\n'
            + ''.join(' '.join(map(str, row)) + '\n' for row in grid)
        )
        actual = list(map(int, run('ac-SinkingLand', input_text).split()))
        assert actual == oracle(grid, years)

    # A million high cells remain dry during the only requested year.
    row = '100000 ' * 1000 + '\n'
    assert run('ac-SinkingLand', '1000 1000 1\n' + row * 1000).strip() == '1000000'


def verify_cow_decathlon() -> None:
    def oracle(
        skills: list[list[int]], bonus_rules: list[tuple[int, int, int]]
    ) -> int:
        """Enumerate every assignment, independently of the subset DP."""
        count = len(skills)
        by_prefix: list[list[tuple[int, int]]] = [[] for _ in range(count + 1)]
        for prefix, threshold, award in bonus_rules:
            by_prefix[prefix].append((threshold, award))
        for rules in by_prefix:
            rules.sort()

        answer = 0
        for assignment in permutations(range(count)):
            score = 0
            for event, cow in enumerate(assignment):
                score += skills[cow][event]
                for threshold, award in by_prefix[event + 1]:
                    if score >= threshold:
                        score += award
            answer = max(answer, score)
        return answer

    cases = [
        (
            [[5, 1, 7], [2, 2, 4], [4, 2, 1]],
            [(2, 7, 6)],
        ),
        # The first same-prefix bonus lifts the score over the second threshold.
        ([[5]], [(1, 5, 3), (1, 8, 10)]),
        ([[2, 9], [8, 1]], []),
    ]
    for _ in range(70):
        count = RNG.randint(1, 7)
        skills = [
            [RNG.randint(1, 20) for _ in range(count)]
            for _ in range(count)
        ]
        bonus_rules = []
        for _ in range(RNG.randint(0, 8)):
            bonus_rules.append(
                (
                    RNG.randint(1, count),
                    RNG.randint(1, count * 20 + 30),
                    RNG.randint(1, 20),
                )
            )
        cases.append((skills, bonus_rules))

    for skills, bonus_rules in cases:
        count = len(skills)
        input_text = (
            f'{count} {len(bonus_rules)}\n'
            + ''.join(
                f'{prefix} {threshold} {award}\n'
                for prefix, threshold, award in bonus_rules
            )
            + ''.join(' '.join(map(str, row)) + '\n' for row in skills)
        )
        assert int(run('usaco-401', input_text)) == oracle(skills, bonus_rules)

    # Exercise every mask at the maximum N without making the expected answer
    # complicated: every assignment earns exactly one point per event.
    count = 20
    row = '1 ' * count + '\n'
    assert run('usaco-401', f'{count} 0\n' + row * count).strip() == '20'


def verify_sports_festival() -> None:
    def score(order: tuple[int, ...]) -> int:
        low = high = order[0]
        total = 0
        for value in order:
            low = min(low, value)
            high = max(high, value)
            total += high - low
        return total

    cases = [
        [3, 1, 2],
        [5],
        [1, 6, 3, 3, 6, 3],
        [1, 1, 1, 1],
    ]
    for _ in range(100):
        count = RNG.randint(1, 8)
        cases.append([RNG.randint(1, 25) for _ in range(count)])

    for speeds in cases:
        # A set removes duplicate permutations; n <= 8 keeps this oracle small.
        expected = min(score(order) for order in set(permutations(speeds)))
        input_text = f'{len(speeds)}\n' + ' '.join(map(str, speeds)) + '\n'
        assert int(run('cf-1509C', input_text)) == expected

    # Equal values make every discrepancy zero and exercise the maximum table.
    assert run('cf-1509C', '2000\n' + '7 ' * 2000 + '\n').strip() == '0'


def verify_game_on_tree() -> None:
    def oracle(graph: list[list[int]], start: int) -> bool:
        """Literal minimax with the complete active-node mask."""
        @lru_cache(maxsize=None)
        def winning(node: int, active: int) -> bool:
            for neighbor in graph[node]:
                if active & (1 << neighbor):
                    continue
                if not winning(neighbor, active | (1 << neighbor)):
                    return True
            return False

        return winning(start, 1 << start)

    edge_sets = [
        [(0, 1)],
        [(0, 1), (1, 2)],
        [(0, 1), (0, 2), (0, 3), (0, 4)],
    ]
    for _ in range(100):
        count = RNG.randint(2, 10)
        edge_sets.append(
            [(node, RNG.randrange(node)) for node in range(1, count)]
        )

    for edges in edge_sets:
        count = len(edges) + 1
        graph = [[] for _ in range(count)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)
        expected = [oracle(graph, start) for start in range(count)]
        input_text = (
            f'{count} {count}\n'
            + ''.join(f'{first + 1} {second + 1}\n' for first, second in edges)
            + ' '.join(map(str, range(1, count + 1)))
            + '\n'
        )
        actual = [name == 'Ron' for name in run('cf-1970C3', input_text).split()]
        assert actual == expected

    # A long path verifies the iterative implementation and O(N) preprocessing.
    count = 200_000
    edges = ''.join(f'{node} {node + 1}\n' for node in range(1, count))
    output = run('cf-1970C3', f'{count} 3\n{edges}1 2 {count}\n').split()
    assert output == ['Ron', 'Ron', 'Ron']


def verify_count_sequences_two() -> None:
    def exact_multinomial(counts):
        ways = 1
        placed = 0
        # Python's exact binomial arithmetic is independent of the submitted
        # Pascal-modulo table and lets composite moduli be tested directly.
        for count in counts:
            placed += count
            ways *= comb(placed, count)
        return ways

    moduli = [2, 6, 12, 97, 1_000_000_000]
    for modulus in moduli:
        cases = [[1], [5], [2, 2], [4, 2, 5], [1, 1, 1, 1, 1]]
        for _ in range(70):
            value_count = RNG.randint(1, 8)
            cases.append([RNG.randint(1, 6) for _ in range(value_count)])

        input_text = f'{len(cases)} {modulus}\n' + ''.join(
            f"{len(counts)}\n{' '.join(map(str, counts))}\n"
            for counts in cases
        )
        actual = list(map(int, run('ac-CountSequences2', input_text).split()))
        expected = [exact_multinomial(counts) % modulus for counts in cases]
        assert actual == expected

    # Force every Pascal row through the official maximum total length. Equal
    # counts make the exact expected multinomial easy for Python to construct.
    counts = [500] * 10
    modulus = 998_244_353
    input_text = f"1 {modulus}\n10\n{' '.join(map(str, counts))}\n"
    assert int(run('ac-CountSequences2', input_text)) == (
        exact_multinomial(counts) % modulus
    )


def verify_marbles() -> None:
    cases = [
        (1, 1),
        (10, 10),
        (30, 7),
        (100, 2),
        (100, 99),
    ]
    for _ in range(500):
        marble_count = RNG.randint(1, 65)
        color_count = RNG.randint(1, marble_count)
        cases.append((marble_count, color_count))

    # These larger cases exercise both binomial symmetry and the 128-bit
    # multiply-before-divide temporary while retaining signed-64-bit answers.
    cases.extend([(1_000_000, 1), (1_000_000, 2), (1_000_000, 1_000_000)])
    input_text = str(len(cases)) + '\n' + ''.join(
        f'{marbles} {colors}\n' for marbles, colors in cases
    )
    actual = list(map(int, run('spoj-marbles', input_text).split()))
    expected = [comb(marbles - 1, colors - 1) for marbles, colors in cases]
    assert actual == expected


def verify_underground_lab() -> None:
    def check(node_count, edges, clone_count):
        input_text = (
            f'{node_count} {len(edges)} {clone_count}\n'
            + ''.join(f'{first + 1} {second + 1}\n' for first, second in edges)
        )
        lines = run('cf-781C', input_text).strip().splitlines()
        assert len(lines) == clone_count

        allowed_steps = [set() for _ in range(node_count)]
        for first, second in edges:
            allowed_steps[first].add(second)
            allowed_steps[second].add(first)

        route_limit = (2 * node_count + clone_count - 1) // clone_count
        covered = set()
        for line in lines:
            values = list(map(int, line.split()))
            route_size = values[0]
            route = [vertex - 1 for vertex in values[1:]]
            assert route_size == len(route)
            assert 1 <= route_size <= route_limit
            assert all(0 <= vertex < node_count for vertex in route)
            assert all(
                second in allowed_steps[first]
                for first, second in zip(route, route[1:])
            )
            covered.update(route)
        assert covered == set(range(node_count))

    check(1, [], 1)
    check(5, [(0, 1), (0, 2), (0, 3), (0, 4)], 2)
    check(4, [(0, 0), (0, 1), (0, 1), (1, 2), (2, 3)], 4)

    for _ in range(90):
        node_count = RNG.randint(2, 35)
        edges = [(node, RNG.randrange(node)) for node in range(1, node_count)]
        # Add extra edges, including occasional self-loops and duplicates.
        for _ in range(RNG.randint(0, node_count * 2)):
            edges.append((RNG.randrange(node_count), RNG.randrange(node_count)))
        check(node_count, edges, RNG.randint(1, node_count))

    # Maximum depth and size must not depend on the process call stack.
    node_count = 200_000
    path = [(node, node + 1) for node in range(node_count - 1)]
    check(node_count, path, 97_531)


def verify_fibonacci_paths() -> None:
    modulus = 998_244_353

    def oracle(values, edges):
        graph = [[] for _ in values]
        for first, second in edges:
            graph[first].append(second)

        answer = 0

        def extend(path, used):
            nonlocal answer
            last = path[-1]
            for following in graph[last]:
                if following in used:
                    continue
                if len(path) >= 2 and values[following] != (
                    values[path[-2]] + values[last]
                ):
                    continue

                # Every successful extension creates one new path containing
                # at least two vertices. Recursing lists every longer path.
                answer += 1
                used.add(following)
                path.append(following)
                extend(path, used)
                path.pop()
                used.remove(following)

        for start in range(len(values)):
            extend([start], {start})
        return answer % modulus

    cases = []
    for _ in range(180):
        count = RNG.randint(2, 8)
        values = [RNG.randint(1, 12) for _ in range(count)]
        possible = [
            (first, second)
            for first in range(count)
            for second in range(count)
            if first != second
        ]
        RNG.shuffle(possible)
        edges = possible[: RNG.randint(1, min(len(possible), count * 3))]
        cases.append((values, edges))

    # Explicit equal-label cycles check that one-edge paths count but an
    # impossible Fibonacci continuation does not.
    cases.append(([10, 10], [(0, 1), (1, 0)]))
    input_text = str(len(cases)) + '\n' + ''.join(
        f"{len(values)} {len(edges)}\n"
        + ' '.join(map(str, values))
        + '\n'
        + ''.join(f'{first + 1} {second + 1}\n' for first, second in edges)
        for values, edges in cases
    )
    actual = list(map(int, run('cf-2176D', input_text).split()))
    expected = [oracle(values, edges) for values, edges in cases]
    assert actual == expected

    # With every label equal to one, no path has three vertices. A large
    # directed cycle therefore contributes exactly one path per edge.
    count = 100_000
    edges = ''.join(
        f'{node + 1} {(node + 1) % count + 1}\n' for node in range(count)
    )
    input_text = f"1\n{count} {count}\n" + '1 ' * count + '\n' + edges
    assert int(run('cf-2176D', input_text)) == count


def verify_monocarp_and_set() -> None:
    modulus = 998_244_353

    def record_for(permutation):
        minimum = maximum = permutation[0]
        result = []
        for value in permutation[1:]:
            if value < minimum:
                result.append('<')
                minimum = value
            elif value > maximum:
                result.append('>')
                maximum = value
            else:
                result.append('?')
        return ''.join(result)

    for count in range(2, 9):
        frequencies = Counter(
            record_for(order) for order in permutations(range(1, count + 1))
        )
        record = ''.join(RNG.choice('<?>' ) for _ in range(count - 1))
        queries = []
        expected = [frequencies[record] % modulus]

        for _ in range(45):
            position = RNG.randrange(count - 1)
            replacement = RNG.choice('<?>' )
            queries.append((position, replacement))
            record = record[:position] + replacement + record[position + 1:]
            expected.append(frequencies[record] % modulus)

        # Replay from a separately generated initial string because record was
        # mutated while the expected answers were assembled.
        initial = ''.join(RNG.choice('<?>' ) for _ in range(count - 1))
        expected = [frequencies[initial] % modulus]
        replay = initial
        for position, replacement in queries:
            replay = replay[:position] + replacement + replay[position + 1:]
            expected.append(frequencies[replay] % modulus)

        input_text = (
            f'{count} {len(queries)}\n{initial}\n'
            + ''.join(
                f'{position + 1} {replacement}\n'
                for position, replacement in queries
            )
        )
        actual = list(map(int, run('cf-1886D', input_text).split()))
        assert actual == expected

    # Maximum length with question marks everywhere after a fixed first
    # symbol exercises inverse precomputation and constant-time updates.
    count = 300_000
    record = '<' + '?' * (count - 2)
    queries = [(count - 1, '<'), (count - 1, '?'), (1, '?'), (1, '>')]
    input_text = (
        f'{count} {len(queries)}\n{record}\n'
        + ''.join(f'{position} {char}\n' for position, char in queries)
    )
    outputs = list(map(int, run('cf-1886D', input_text).split()))
    assert len(outputs) == len(queries) + 1
    assert outputs[0] == outputs[2] == outputs[4]
    assert outputs[1] != outputs[0]
    assert outputs[3] == 0


def verify_signs_of_prefix_sums() -> None:
    def matches(value, sign):
        return (sign == '0' and value == 0) or (
            sign == '+' and value > 0
        ) or (sign == '-' and value < 0)

    def oracle(signs):
        # This oracle searches array values directly. Prefix sums are not
        # artificially bounded, so it independently checks the seven-state
        # normalization used by the C++ solution.
        for cost in range(1, 4):
            reachable = {0}
            steps = [value for value in range(-cost, cost + 1) if value != 0]
            for sign in signs:
                reachable = {
                    prefix + step
                    for prefix in reachable
                    for step in steps
                    if matches(prefix + step, sign)
                }
                if not reachable:
                    break
            if reachable:
                return cost
        return -1

    cases = [
        ''.join(chars)
        for length in range(1, 8)
        for chars in product('0+-', repeat=length)
    ]
    input_text = str(len(cases)) + '\n' + ''.join(
        f'{len(signs)}\n{signs}\n' for signs in cases
    )
    actual = list(map(int, run('cf-2260D', input_text).split()))
    expected = [oracle(signs) for signs in cases]
    assert actual == expected

    # These long cases cover homogeneous signs, rapid crossings, and isolated
    # zeros while keeping the total length at the official bound.
    long_cases = [
        '+' * 100_000,
        '+-' * 50_000,
        ('+0-' * 33_333) + '+',
    ]
    input_text = str(len(long_cases)) + '\n' + ''.join(
        f'{len(signs)}\n{signs}\n' for signs in long_cases
    )
    actual = list(map(int, run('cf-2260D', input_text).split()))
    assert actual == [1, 2, 2]


def verify_prime_destruction() -> None:
    def prime_divisors(value):
        result = []
        divisor = 2
        while divisor * divisor <= value:
            if value % divisor == 0:
                result.append(divisor)
                while value % divisor == 0:
                    value //= divisor
            divisor += 1
        if value > 1:
            result.append(value)
        return result

    def literal_search(value, limit):
        # Search actual multisets, not the editorial recurrence. The sum of
        # all elements is invariant, so the small state space is finite.
        start = (value,)
        queue = deque([(start, 0)])
        seen = {start}
        while queue:
            state, distance = queue.popleft()
            if all(item <= limit for item in state):
                return distance
            for index, item in enumerate(state):
                if item <= limit:
                    continue
                for prime in prime_divisors(item):
                    following = list(state[:index] + state[index + 1:])
                    following.extend([item // prime] * prime)
                    following = tuple(sorted(following))
                    if following not in seen:
                        seen.add(following)
                        queue.append((following, distance + 1))
        raise AssertionError('a finite positive multiset must reach ones')

    single_cost = {
        (value, limit): literal_search(value, limit)
        for value in range(1, 13)
        for limit in range(1, 13)
    }
    cases = []
    expected = []
    for _ in range(100):
        count = RNG.randint(1, 12)
        limit = RNG.randint(1, count)
        values = [RNG.randint(1, count) for _ in range(count)]
        cases.append((count, limit, values))
        expected.append(sum(single_cost[value, limit] for value in values))

    input_text = str(len(cases)) + '\n' + ''.join(
        f'{count} {limit}\n' + ' '.join(map(str, values)) + '\n'
        for count, limit, values in cases
    )
    actual = list(map(int, run('cf-2266E', input_text).split()))
    assert actual == expected

    # The all-power-of-two case reaches the largest branching cost while the
    # prime values ensure every candidate can finish in one operation.
    count = 200_000
    values = [131_072] * (count // 2) + [199_999] * (count // 2)
    input_text = f'1\n{count} 1\n' + ' '.join(map(str, values)) + '\n'
    expected_total = (count // 2) * (131_072 - 1) + count // 2
    assert int(run('cf-2266E', input_text)) == expected_total


def verify_hotel_queries() -> None:
    for _ in range(220):
        hotel_count = RNG.randint(1, 50)
        group_count = RNG.randint(1, 90)
        capacities = [RNG.randint(1, 40) for _ in range(hotel_count)]
        requests = [RNG.randint(1, 50) for _ in range(group_count)]

        remaining = capacities.copy()
        expected = []
        for request in requests:
            chosen = 0
            for index, capacity in enumerate(remaining):
                if capacity >= request:
                    chosen = index + 1
                    remaining[index] -= request
                    break
            expected.append(chosen)

        input_text = (
            f'{hotel_count} {group_count}\n'
            + ' '.join(map(str, capacities))
            + '\n'
            + ' '.join(map(str, requests))
            + '\n'
        )
        actual = list(map(int, run('cses-1143', input_text).split()))
        assert actual == expected

    count = 200_000
    input_text = (
        f'{count} {count}\n'
        + '1 ' * count
        + '\n'
        + '1 ' * count
        + '\n'
    )
    actual = list(map(int, run('cses-1143', input_text).split()))
    assert actual == list(range(1, count + 1))


def verify_ordered_set() -> None:
    for _ in range(180):
        model = []
        operations = []
        expected = []
        for _ in range(RNG.randint(1, 220)):
            operation = RNG.choice('IIDCCKK')
            if operation == 'K':
                argument = RNG.randint(1, 45)
                operations.append((operation, argument))
                expected.append(
                    str(model[argument - 1]) if argument <= len(model)
                    else 'invalid'
                )
                continue

            argument = RNG.randint(-40, 40)
            operations.append((operation, argument))
            position = bisect_left(model, argument)
            exists = position < len(model) and model[position] == argument
            if operation == 'I' and not exists:
                model.insert(position, argument)
            elif operation == 'D' and exists:
                model.pop(position)
            elif operation == 'C':
                expected.append(str(position))

        input_text = str(len(operations)) + '\n' + ''.join(
            f'{operation} {argument}\n' for operation, argument in operations
        )
        actual = run('spoj-OrderSet', input_text).splitlines()
        assert actual == expected

    # Cover both signed extremes and the official operation limit without
    # producing an impractically large expected-output file.
    operations = [('I', -1_000_000_000), ('I', 1_000_000_000)]
    operations += [('I', value) for value in range(99_999)]
    operations += [('I', value) for value in range(99_998)]
    operations.append(('C', 1_000_000_000))
    assert len(operations) == 200_000
    input_text = str(len(operations)) + '\n' + ''.join(
        f'{operation} {argument}\n' for operation, argument in operations
    )
    assert run('spoj-OrderSet', input_text) == '100000\n'


def verify_point_set_range_composite() -> None:
    modulus = 998_244_353

    for _ in range(180):
        function_count = RNG.randint(1, 28)
        operation_count = RNG.randint(1, 100)
        functions = [
            [RNG.randrange(modulus), RNG.randrange(modulus)]
            for _ in range(function_count)
        ]
        initial = [function.copy() for function in functions]
        operations = []
        expected = []

        for _ in range(operation_count):
            if RNG.random() < 0.45:
                index = RNG.randrange(function_count)
                multiplier = RNG.randrange(modulus)
                constant = RNG.randrange(modulus)
                operations.append((0, index, multiplier, constant))
                functions[index] = [multiplier, constant]
            else:
                left = RNG.randrange(function_count)
                right = RNG.randint(left + 1, function_count)
                value = RNG.randrange(modulus)
                operations.append((1, left, right, value))

                # Literal evaluation is independent of the segment-tree
                # composition formula and makes reversed order obvious.
                for multiplier, constant in functions[left:right]:
                    value = (multiplier * value + constant) % modulus
                expected.append(value)

        input_text = (
            f'{function_count} {operation_count}\n'
            + ''.join(f'{a} {b}\n' for a, b in initial)
            + ''.join(f'{t} {p} {c} {d}\n' for t, p, c, d in operations)
        )
        actual = list(map(int, run('ys-PointSetRangeComposite', input_text).split()))
        assert actual == expected

    # Exercise the official maximum n and q with identity functions. Every
    # full-range query must return its input even after identity updates.
    count = 500_000
    query_count = 500_000
    lines = [f'{count} {query_count}', *(['1 0'] * count)]
    expected = []
    for operation in range(query_count):
        if operation % 2 == 0:
            index = operation // 2 % count
            lines.append(f'0 {index} 1 0')
        else:
            value = operation
            lines.append(f'1 0 {count} {value}')
            expected.append(value)
    actual = list(map(int, run('ys-PointSetRangeComposite', '\n'.join(lines) + '\n').split()))
    assert actual == expected


def verify_pizzeria_queries() -> None:
    for _ in range(220):
        building_count = RNG.randint(1, 55)
        operation_count = RNG.randint(1, 110)
        prices = [RNG.randint(1, 80) for _ in range(building_count)]
        initial = prices.copy()
        operations = []
        expected = []

        for _ in range(operation_count):
            index = RNG.randrange(building_count)
            if RNG.random() < 0.45:
                new_price = RNG.randint(1, 80)
                operations.append((1, index + 1, new_price))
                prices[index] = new_price
            else:
                operations.append((2, index + 1))
                expected.append(min(
                    price + abs(source - index)
                    for source, price in enumerate(prices)
                ))

        input_text = (
            f'{building_count} {operation_count}\n'
            + ' '.join(map(str, initial))
            + '\n'
            + ''.join(' '.join(map(str, operation)) + '\n' for operation in operations)
        )
        actual = list(map(int, run('cses-2206', input_text).split()))
        assert actual == expected

    count = 200_000
    query_count = 200_000
    input_text = (
        f'{count} {query_count}\n'
        + ' '.join(['1'] * count)
        + '\n'
        + ''.join(f'2 {index % count + 1}\n' for index in range(query_count))
    )
    assert list(map(int, run('cses-2206', input_text).split())) == [1] * query_count


def verify_marathon() -> None:
    def distance(first, second):
        return abs(first[0] - second[0]) + abs(first[1] - second[1])

    for _ in range(180):
        checkpoint_count = RNG.randint(1, 35)
        operation_count = RNG.randint(1, 90)
        points = [
            (RNG.randint(-25, 25), RNG.randint(-25, 25))
            for _ in range(checkpoint_count)
        ]
        initial = points.copy()
        operations = []
        expected = []

        for _ in range(operation_count):
            if RNG.random() < 0.45:
                index = RNG.randrange(checkpoint_count)
                point = (RNG.randint(-25, 25), RNG.randint(-25, 25))
                points[index] = point
                operations.append(f'U {index + 1} {point[0]} {point[1]}')
            else:
                left = RNG.randrange(checkpoint_count)
                right = RNG.randint(left, checkpoint_count - 1)
                operations.append(f'Q {left + 1} {right + 1}')

                full = sum(
                    distance(points[index], points[index + 1])
                    for index in range(left, right)
                )
                best = full
                for skipped in range(left + 1, right):
                    saving = (
                        distance(points[skipped - 1], points[skipped])
                        + distance(points[skipped], points[skipped + 1])
                        - distance(points[skipped - 1], points[skipped + 1])
                    )
                    best = min(best, full - saving)
                expected.append(best)

        input_text = (
            f'{checkpoint_count} {operation_count}\n'
            + ''.join(f'{x} {y}\n' for x, y in initial)
            + '\n'.join(operations)
            + '\n'
        )
        actual = list(map(int, run('usaco-495', input_text).split()))
        assert actual == expected

    count = 100_000
    query_count = 100_000
    input_text = (
        f'{count} {query_count}\n'
        + ''.join(f'{index} 0\n' for index in range(count))
        + ''.join(f'Q 1 {count}\n' for _ in range(query_count))
    )
    assert list(map(int, run('usaco-495', input_text).split())) == [count - 1] * query_count


def verify_bit_inversions() -> None:
    def longest_run(bits):
        best = current = 1
        for index in range(1, len(bits)):
            if bits[index] == bits[index - 1]:
                current += 1
            else:
                current = 1
            best = max(best, current)
        return best

    for _ in range(220):
        length = RNG.randint(1, 60)
        change_count = RNG.randint(1, 120)
        bits = [RNG.choice('01') for _ in range(length)]
        initial = ''.join(bits)
        changes = []
        expected = []

        for _ in range(change_count):
            position = RNG.randrange(length)
            changes.append(position + 1)
            bits[position] = '1' if bits[position] == '0' else '0'
            expected.append(longest_run(bits))

        input_text = (
            initial + '\n'
            + str(change_count) + '\n'
            + ' '.join(map(str, changes)) + '\n'
        )
        actual = list(map(int, run('cses-1188', input_text).split()))
        assert actual == expected

    # Repeatedly flipping one endpoint of a maximum-length uniform string has
    # a closed-form answer and exercises the official n and m limits.
    length = change_count = 200_000
    input_text = (
        '0' * length + '\n'
        + str(change_count) + '\n'
        + ' '.join(['1'] * change_count) + '\n'
    )
    expected = [length - 1 if change % 2 == 0 else length
                for change in range(change_count)]
    assert list(map(int, run('cses-1188', input_text).split())) == expected


def verify_zero_one_hard() -> None:
    def literal_reduced_length(bits):
        stack = []
        for bit in bits:
            if bit == '1' and stack and stack[-1] == '0':
                stack.pop()
            else:
                stack.append(bit)
        return len(stack)

    for _ in range(220):
        length = RNG.randint(1, 55)
        operation_count = RNG.randint(1, 120)
        bits = [RNG.choice('01') for _ in range(length)]
        initial = ''.join(bits)
        operations = []
        expected = []

        for _ in range(operation_count):
            if RNG.random() < 0.45:
                position = RNG.randrange(length)
                operations.append(f'1 {position + 1}')
                bits[position] = '1' if bits[position] == '0' else '0'
            else:
                left = RNG.randrange(length)
                right = RNG.randint(left, length - 1)
                operations.append(f'2 {left + 1} {right + 1}')
                expected.append(literal_reduced_length(bits[left:right + 1]))

        input_text = (
            initial + '\n'
            + str(operation_count) + '\n'
            + '\n'.join(operations) + '\n'
        )
        actual = list(map(int, run('cf-104380H', input_text).split()))
        assert actual == expected

    # Alternate one flip and one full-range query. An all-one string has no
    # deletions; changing its first bit to zero creates exactly one 01 pair.
    length = 200_000
    pair_count = 100_000
    lines = ['1' * length, str(2 * pair_count)]
    expected = []
    for pair in range(pair_count):
        lines.append('1 1')
        lines.append(f'2 1 {length}')
        expected.append(length - 2 if pair % 2 == 0 else length)
    actual = list(map(int, run('cf-104380H', '\n'.join(lines) + '\n').split()))
    assert actual == expected


def verify_high_card_low_card() -> None:
    def exhaustive_score(elsie):
        round_count = len(elsie)
        elsie_set = set(elsie)
        bessie = [card for card in range(1, 2 * round_count + 1)
                  if card not in elsie_set]
        answer = 0

        # For each split, this assignment DP tries every Bessie card in every
        # round. It is independent of both ordered-set greedy passes.
        for split in range(round_count + 1):
            dp = [-1] * (1 << round_count)
            dp[0] = 0
            for mask in range(1 << round_count):
                if dp[mask] < 0:
                    continue
                # Keep compatibility with the older Python bundled on some
                # macOS runners, where int.bit_count is not available.
                round_index = bin(mask).count('1')
                if round_index == round_count:
                    answer = max(answer, dp[mask])
                    continue
                for card_index, card in enumerate(bessie):
                    if mask >> card_index & 1:
                        continue
                    wins = (card > elsie[round_index]) if round_index < split \
                        else (card < elsie[round_index])
                    next_mask = mask | (1 << card_index)
                    dp[next_mask] = max(dp[next_mask], dp[mask] + wins)
        return answer

    for _ in range(140):
        round_count = RNG.randint(2, 9)
        elsie = RNG.sample(range(1, 2 * round_count + 1), round_count)
        expected = exhaustive_score(elsie)
        input_text = str(round_count) + '\n' + '\n'.join(map(str, elsie)) + '\n'
        assert int(run('usaco-577', input_text)) == expected

    # Elsie owns the entire lower half of the deck, so every Bessie card wins
    # under the high-card rule. This covers N=50,000 with answer N.
    round_count = 50_000
    input_text = (
        str(round_count) + '\n'
        + '\n'.join(map(str, range(1, round_count + 1))) + '\n'
    )
    assert int(run('usaco-577', input_text)) == round_count


def verify_intersection_points() -> None:
    def direct_count(segments):
        answer = 0
        horizontal = []
        vertical = []
        for x1, y1, x2, y2 in segments:
            if y1 == y2:
                horizontal.append((min(x1, x2), max(x1, x2), y1))
            else:
                vertical.append((x1, min(y1, y2), max(y1, y2)))

        # This quadratic oracle deliberately uses the geometric definition,
        # independent of the event ordering and Fenwick representation.
        for left, right, y in horizontal:
            for x, bottom, top in vertical:
                answer += left <= x <= right and bottom <= y <= top
        return answer

    for _ in range(260):
        horizontal_count = RNG.randint(0, 10)
        vertical_count = RNG.randint(0, 10)
        if horizontal_count + vertical_count == 0:
            horizontal_count = 1

        # Distinct even line coordinates prevent parallel segments from
        # overlapping. Odd endpoints guarantee that a perpendicular crossing
        # can never land on an endpoint, matching the official promises.
        horizontal_y = RNG.sample(range(-20, 21, 2), horizontal_count)
        vertical_x = RNG.sample(range(-20, 21, 2), vertical_count)
        odd_coordinates = list(range(-21, 22, 2))
        segments = []

        for y in horizontal_y:
            x1, x2 = RNG.sample(odd_coordinates, 2)
            segments.append((x1, y, x2, y))
        for x in vertical_x:
            y1, y2 = RNG.sample(odd_coordinates, 2)
            segments.append((x, y1, x, y2))

        RNG.shuffle(segments)
        input_text = str(len(segments)) + '\n' + ''.join(
            f'{x1} {y1} {x2} {y2}\n' for x1, y1, x2, y2 in segments
        )
        assert int(run('cses-1740', input_text)) == direct_count(segments)

    # Every horizontal crosses every vertical. The 64-bit answer deliberately
    # exceeds signed 32-bit range while the input reaches the N=100,000 limit.
    half = 50_000
    segments = []
    for index in range(half):
        y = 2 * index - half
        segments.append((-999_999, y, 999_999, y))
    for index in range(half):
        x = 2 * index - half
        segments.append((x, -999_999, x, 999_999))
    input_text = str(len(segments)) + '\n' + ''.join(
        f'{x1} {y1} {x2} {y2}\n' for x1, y1, x2, y2 in segments
    )
    assert int(run('cses-1740', input_text)) == half * half


def verify_twin_permutations() -> None:
    for _ in range(240):
        size = RNG.randint(1, 35)
        first = list(range(1, size + 1))
        second = first.copy()
        RNG.shuffle(first)
        RNG.shuffle(second)

        query_count = RNG.randint(1, 100)
        queries = []
        expected = []
        for _ in range(query_count):
            length = RNG.randint(1, size)
            first_left = RNG.randint(1, size - length + 1)
            second_left = RNG.randint(1, size - length + 1)
            first_right = first_left + length - 1
            second_right = second_left + length - 1
            queries.append((first_left, first_right, second_left, second_right))

            # The answer is the number of target values absent from the first
            # selected range. Direct Python sets form a simple independent
            # oracle for the offline two-dimensional counting solution.
            shared = len(
                set(first[first_left - 1:first_right])
                & set(second[second_left - 1:second_right])
            )
            expected.append(length - shared)

        input_text = (
            f'{size}\n'
            + ' '.join(map(str, first)) + '\n'
            + ' '.join(map(str, second)) + '\n'
            + f'{query_count}\n'
            + ''.join(f'{l1} {r1} {l2} {r2}\n' for l1, r1, l2, r2 in queries)
        )
        actual = list(map(int, run('he-TwinPermutations', input_text).split()))
        assert actual == expected

    # Identical full ranges always need zero swaps. This reaches both official
    # limits and checks the memory layout for 100,000 prefix-event buckets.
    size = query_count = 100_000
    permutation = list(range(size, 0, -1))
    input_text = (
        f'{size}\n'
        + ' '.join(map(str, permutation)) + '\n'
        + ' '.join(map(str, permutation)) + '\n'
        + f'{query_count}\n'
        + ''.join(f'1 {size} 1 {size}\n' for _ in range(query_count))
    )
    assert list(map(int, run('he-TwinPermutations', input_text).split())) == [0] * query_count


def verify_horrible_queries() -> None:
    cases = []
    expected = []

    for _ in range(90):
        size = RNG.randint(1, 35)
        model = [0] * size
        commands = []
        case_expected = []

        for _ in range(RNG.randint(1, 100)):
            left = RNG.randint(1, size)
            right = RNG.randint(left, size)
            if RNG.random() < 0.62:
                value = RNG.randint(1, 100)
                commands.append(f'0 {left} {right} {value}')
                for index in range(left - 1, right):
                    model[index] += value
            else:
                commands.append(f'1 {left} {right}')
                case_expected.append(sum(model[left - 1:right]))

        cases.append(f'{size} {len(commands)}\n' + '\n'.join(commands) + '\n')
        expected.extend(case_expected)

    # Batching many test cases also confirms that each all-zero array is reset.
    input_text = str(len(cases)) + '\n' + ''.join(cases)
    assert list(map(int, run('spoj-HorribleQueries', input_text).split())) == expected

    # Reach both official limits and force a result far beyond 32-bit range.
    size = command_count = 100_000
    update_count = command_count - 1
    input_text = (
        f'1\n{size} {command_count}\n'
        + f'0 1 {size} 10000000\n' * update_count
        + f'1 1 {size}\n'
    )
    assert int(run('spoj-HorribleQueries', input_text)) == (
        size * update_count * 10_000_000
    )


def verify_polynomial_queries() -> None:
    for _ in range(220):
        size = RNG.randint(1, 35)
        values = [RNG.randint(1, 100) for _ in range(size)]
        model = values.copy()
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 110)):
            left = RNG.randint(1, size)
            right = RNG.randint(left, size)
            if RNG.random() < 0.62:
                operations.append(f'1 {left} {right}')
                for index in range(left - 1, right):
                    model[index] += index - (left - 1) + 1
            else:
                operations.append(f'2 {left} {right}')
                expected.append(sum(model[left - 1:right]))

        input_text = (
            f'{size} {len(operations)}\n'
            + ' '.join(map(str, values)) + '\n'
            + '\n'.join(operations) + '\n'
        )
        actual = list(map(int, run('cses-1736', input_text).split()))
        assert actual == expected

    # Repeated full-range progressions make the 64-bit total large while
    # reaching N=Q=200,000.  Every update adds n(n+1)/2 to the total.
    size = query_count = 200_000
    update_count = query_count - 1
    input_text = (
        f'{size} {query_count}\n'
        + ('1 ' * size).rstrip() + '\n'
        + f'1 1 {size}\n' * update_count
        + f'2 1 {size}\n'
    )
    expected = size + update_count * size * (size + 1) // 2
    assert int(run('cses-1736', input_text)) == expected


def verify_range_updates_and_sums() -> None:
    for _ in range(220):
        size = RNG.randint(1, 35)
        values = [RNG.randint(1, 100) for _ in range(size)]
        model = values.copy()
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 120)):
            left = RNG.randint(1, size)
            right = RNG.randint(left, size)
            choice = RNG.random()
            if choice < 0.40:
                value = RNG.randint(1, 100)
                operations.append(f'1 {left} {right} {value}')
                for index in range(left - 1, right):
                    model[index] += value
            elif choice < 0.72:
                value = RNG.randint(1, 100)
                operations.append(f'2 {left} {right} {value}')
                for index in range(left - 1, right):
                    model[index] = value
            else:
                operations.append(f'3 {left} {right}')
                expected.append(sum(model[left - 1:right]))

        input_text = (
            f'{size} {len(operations)}\n'
            + ' '.join(map(str, values)) + '\n'
            + '\n'.join(operations) + '\n'
        )
        actual = list(map(int, run('cses-1735', input_text).split()))
        assert actual == expected

    # This maximum-size sequence checks both tag orderings: many additions,
    # an assignment on the right half, and then many later additions.
    size = query_count = 200_000
    additions_before = additions_after = 99_999
    right_half = size // 2 + 1
    input_text = (
        f'{size} {query_count}\n'
        + ('1 ' * size).rstrip() + '\n'
        + f'1 1 {size} 1000000\n' * additions_before
        + f'2 {right_half} {size} 3\n'
        + f'1 1 {size} 1000000\n' * additions_after
        + f'3 1 {size}\n'
    )
    left_count = size // 2
    right_count = size - left_count
    expected = (
        left_count * (1 + (additions_before + additions_after) * 1_000_000)
        + right_count * (3 + additions_after * 1_000_000)
    )
    assert int(run('cses-1735', input_text)) == expected


def verify_range_affine_range_sum() -> None:
    modulus = 998_244_353

    for _ in range(220):
        size = RNG.randint(1, 32)
        values = [RNG.randrange(modulus) for _ in range(size)]
        model = values.copy()
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 110)):
            left = RNG.randrange(size)
            right = RNG.randint(left + 1, size)
            if RNG.random() < 0.62:
                multiply = RNG.randint(1, 25)
                add = RNG.randint(0, 25)
                operations.append(
                    f'0 {left} {right} {multiply} {add}'
                )
                for index in range(left, right):
                    model[index] = (
                        multiply * model[index] + add
                    ) % modulus
            else:
                operations.append(f'1 {left} {right}')
                expected.append(sum(model[left:right]) % modulus)

        input_text = (
            f'{size} {len(operations)}\n'
            + ' '.join(map(str, values)) + '\n'
            + '\n'.join(operations) + '\n'
        )
        actual = list(map(int, run('ys-RangeAffineRangeSum', input_text).split()))
        assert actual == expected

    # Reach both official limits with full-cover operations. Repeating
    # x <- 2*x+1 from zero produces 2^k-1 at every position.
    size = query_count = 500_000
    update_count = query_count - 1
    input_text = (
        f'{size} {query_count}\n'
        + ('0 ' * size).rstrip() + '\n'
        + f'0 0 {size} 2 1\n' * update_count
        + f'1 0 {size}\n'
    )
    one_value = (pow(2, update_count, modulus) - 1) % modulus
    assert int(run('ys-RangeAffineRangeSum', input_text)) == (
        size * one_value % modulus
    )


def verify_counting_haybales() -> None:
    for _ in range(220):
        size = RNG.randint(1, 35)
        values = [RNG.randint(0, 100) for _ in range(size)]
        model = values.copy()
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 120)):
            left = RNG.randint(1, size)
            right = RNG.randint(left, size)
            choice = RNG.random()
            if choice < 0.52:
                amount = RNG.randint(1, 100)
                operations.append(f'P {left} {right} {amount}')
                for index in range(left - 1, right):
                    model[index] += amount
            elif choice < 0.76:
                operations.append(f'M {left} {right}')
                expected.append(min(model[left - 1:right]))
            else:
                operations.append(f'S {left} {right}')
                expected.append(sum(model[left - 1:right]))

        input_text = (
            f'{size} {len(operations)}\n'
            + ' '.join(map(str, values)) + '\n'
            + '\n'.join(operations) + '\n'
        )
        actual = list(map(int, run('usaco-578', input_text).split()))
        assert actual == expected

    # Maximum N and Q, maximum update value, and a sum far above 32-bit.
    size = 200_000
    query_count = 100_000
    update_count = query_count - 2
    input_text = (
        f'{size} {query_count}\n'
        + ('0 ' * size).rstrip() + '\n'
        + f'P 1 {size} 100000\n' * update_count
        + f'M 1 {size}\n'
        + f'S 1 {size}\n'
    )
    value = update_count * 100_000
    assert list(map(int, run('usaco-578', input_text).split())) == [
        value,
        size * value,
    ]


def verify_prefix_sum_queries() -> None:
    for _ in range(260):
        size = RNG.randint(1, 40)
        values = [RNG.randint(-100, 100) for _ in range(size)]
        model = values.copy()
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 130)):
            if RNG.random() < 0.52:
                index = RNG.randint(1, size)
                value = RNG.randint(-100, 100)
                operations.append(f'1 {index} {value}')
                model[index - 1] = value
            else:
                left = RNG.randint(1, size)
                right = RNG.randint(left, size)
                operations.append(f'2 {left} {right}')
                running_sum = 0
                best_prefix = 0
                for value in model[left - 1:right]:
                    running_sum += value
                    best_prefix = max(best_prefix, running_sum)
                expected.append(best_prefix)

        input_text = (
            f'{size} {len(operations)}\n'
            + ' '.join(map(str, values)) + '\n'
            + '\n'.join(operations) + '\n'
        )
        actual = list(map(int, run('cses-2166', input_text).split()))
        assert actual == expected

    # Reach N=Q=200,000 and repeatedly flip one point between the extreme
    # allowed values before a full-array query.
    size = query_count = 200_000
    update_count = query_count - 1
    updates = ''.join(
        f'1 1 {1000000000 if index % 2 == 0 else -1000000000}\n'
        for index in range(update_count)
    )
    input_text = (
        f'{size} {query_count}\n'
        + ('0 ' * size).rstrip() + '\n'
        + updates
        + f'2 1 {size}\n'
    )
    assert int(run('cses-2166', input_text)) == 1_000_000_000


def verify_lazy_cow() -> None:
    def brute_force(patches: list[tuple[int, int, int]], step_limit: int) -> int:
        transformed = [
            (x + y, x - y, grass) for grass, x, y in patches
        ]

        # Any useful transformed square can slide until its lower u and v
        # boundaries touch contained points, so these candidates are complete.
        candidate_u = [u for u, _, _ in transformed]
        candidate_v = [v for _, v, _ in transformed]
        return max(
            sum(
                grass
                for u, v, grass in transformed
                if lower_u <= u <= lower_u + 2 * step_limit
                and lower_v <= v <= lower_v + 2 * step_limit
            )
            for lower_u in candidate_u
            for lower_v in candidate_v
        )

    for _ in range(240):
        patch_count = RNG.randint(1, 12)
        step_limit = RNG.randint(1, 10)
        positions = RNG.sample(
            [(x, y) for x in range(16) for y in range(16)],
            patch_count,
        )
        patches = [
            (RNG.randint(1, 30), x, y) for x, y in positions
        ]
        input_text = (
            f'{patch_count} {step_limit}\n'
            + ''.join(f'{grass} {x} {y}\n' for grass, x, y in patches)
        )
        assert int(run('usaco-418', input_text)) == brute_force(
            patches, step_limit
        )

    # All 100,000 maximum-weight patches fit inside one radius-2,000,000
    # diamond. This reaches the largest possible total of one billion.
    patch_count = 100_000
    input_text = (
        f'{patch_count} 2000000\n'
        + ''.join(f'10000 {index} 0\n' for index in range(patch_count))
    )
    assert int(run('usaco-418', input_text)) == 1_000_000_000


def verify_forest_queries_two() -> None:
    for _ in range(150):
        size = RNG.randint(1, 12)
        model = [
            [RNG.randrange(2) for _ in range(size)] for _ in range(size)
        ]
        initial = [row.copy() for row in model]
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 120)):
            if RNG.random() < 0.55:
                y = RNG.randint(1, size)
                x = RNG.randint(1, size)
                operations.append(f'1 {y} {x}')
                model[y - 1][x - 1] ^= 1
            else:
                y1 = RNG.randint(1, size)
                y2 = RNG.randint(y1, size)
                x1 = RNG.randint(1, size)
                x2 = RNG.randint(x1, size)
                operations.append(f'2 {y1} {x1} {y2} {x2}')
                expected.append(sum(
                    model[y][x]
                    for y in range(y1 - 1, y2)
                    for x in range(x1 - 1, x2)
                ))

        input_text = (
            f'{size} {len(operations)}\n'
            + ''.join(
                ''.join('*' if cell else '.' for cell in row) + '\n'
                for row in initial
            )
            + '\n'.join(operations) + '\n'
        )
        actual = list(map(int, run('cses-1739', input_text).split()))
        assert actual == expected

    # Exercise both official maxima. An odd number of toggles leaves one tree.
    size = 1000
    query_count = 200_000
    input_text = (
        f'{size} {query_count}\n'
        + ('.' * size + '\n') * size
        + '1 1 1\n' * (query_count - 1)
        + f'2 1 1 {size} {size}\n'
    )
    assert int(run('cses-1739', input_text)) == 1


def verify_secret() -> None:
    limit = 1_000_000_000

    def secret(left: int, right: int) -> int:
        # This is the order-sensitive associative function in the public JOI
        # grader bundled with the task.
        return min(limit, left + 2 * (right // 2))

    def fold(values: list[int], left: int, right: int) -> int:
        result = values[left]
        for index in range(left + 1, right + 1):
            result = secret(result, values[index])
        return result

    for _ in range(180):
        size = RNG.randint(1, 80)
        values = [RNG.randint(0, 5000) for _ in range(size)]
        queries = []
        expected = []
        for _ in range(RNG.randint(1, 120)):
            left = RNG.randrange(size)
            right = RNG.randrange(left, size)
            queries.append((left, right))
            expected.append(fold(values, left, right))

        input_text = (
            f'{size}\n' + ' '.join(map(str, values)) + '\n'
            + f'{len(queries)}\n'
            + ''.join(f'{left} {right}\n' for left, right in queries)
        )
        actual = list(map(int, run('joi-14-secret', input_text).split()))
        assert actual == expected

    size = 1000
    query_count = 10_000
    values = [1_000_000_000 if index % 7 == 0 else index for index in range(size)]
    queries = [
        (index % size, size - 1) for index in range(query_count)
    ]
    expected = [fold(values, left, right) for left, right in queries]
    input_text = (
        f'{size}\n' + ' '.join(map(str, values)) + '\n'
        + f'{query_count}\n'
        + ''.join(f'{left} {right}\n' for left, right in queries)
    )
    actual = list(map(int, run('joi-14-secret', input_text).split()))
    assert actual == expected


def verify_product_on_segment() -> None:
    def literal_final_state(
        values: list[int], modulus: int, query_count: int, encoded: list[int]
    ) -> int:
        size = len(values)
        state = 0
        previous_left = 0
        previous_right = 0
        for query_index in range(query_count):
            if query_index % 64 == 0:
                block = query_index // 64
                left = (encoded[block] + state) % size
                right = (encoded[block + 1] + state) % size
            else:
                left = (previous_left + state) % size
                right = (previous_right + state) % size
            if left > right:
                left, right = right, left

            product_value = 1
            for value in values[left:right + 1]:
                product_value = product_value * value % modulus
            state = (product_value + 1) % modulus
            previous_left = left
            previous_right = right
        return state

    # Small random tests use literal range multiplication as an independent
    # oracle.  Composite moduli and zeros appear frequently on purpose.
    for _ in range(220):
        size = RNG.randint(1, 20)
        modulus = RNG.randint(2, 120)
        query_count = RNG.randint(1, 150)
        values = [RNG.randint(0, 500) for _ in range(size)]
        encoded = [
            RNG.randrange(size) for _ in range(query_count // 64 + 2)
        ]
        expected = literal_final_state(
            values, modulus, query_count, encoded
        )
        input_text = (
            f'1\n{size} {modulus} {query_count}\n'
            + ' '.join(map(str, values)) + '\n'
            + ' '.join(map(str, encoded)) + '\n'
        )
        assert int(run('cc-ProductOnSegment', input_text)) == expected

    # Exercise the official maximum query count.  With a singleton zero array,
    # every range product is zero and the final state is always one modulo two.
    query_count = 20_000_000
    encoded_count = query_count // 64 + 2
    input_text = (
        f'1\n1 2 {query_count}\n0\n'
        + '0 ' * (encoded_count - 1) + '0\n'
    )
    assert int(run('cc-ProductOnSegment', input_text)) == 1


def verify_points_on_plane() -> None:
    limit = 2_500_000_000

    def check(points: list[tuple[int, int]]) -> None:
        input_text = str(len(points)) + '\n' + ''.join(
            f'{x} {y}\n' for x, y in points
        )
        order = list(map(int, run('cf-576C', input_text).split()))
        assert sorted(order) == list(range(1, len(points) + 1))

        distance = 0
        for first, second in zip(order, order[1:]):
            x1, y1 = points[first - 1]
            x2, y2 = points[second - 1]
            distance += abs(x1 - x2) + abs(y1 - y2)
        assert distance <= limit

    for _ in range(180):
        size = RNG.randint(1, 250)
        points = RNG.sample(
            [(x, y) for x in range(0, 5001, 37) for y in range(0, 5001, 41)],
            size,
        )
        check(points)

    # One million distinct points exercise the official maximum N while still
    # allowing a compact deterministic grid within the coordinate limits.
    check([(index % 1000, index // 1000) for index in range(1_000_000)])


def verify_containers() -> None:
    for _ in range(240):
        size = RNG.randint(1, 100)
        operation_count = RNG.randint(1, 130)
        operations = []
        expected = [0] * size

        for _ in range(operation_count):
            first = RNG.randint(1, size)
            if RNG.random() < 0.15:
                length = 1
                step = 1
            else:
                step = RNG.randint(1, max(1, size - first + 1))
                max_length = (size - first) // step + 1
                length = RNG.randint(1, max_length)
                if length == 1:
                    step = 1
            operations.append((first, length, step))
            for offset in range(length):
                expected[first - 1 + offset * step] += 1

        input_text = (
            f'{size} {operation_count}\n'
            + ''.join(
                f'{first} {length} {step}\n'
                for first, length, step in operations
            )
        )
        actual = list(map(int, run('poi-17-containers', input_text).split()))
        assert actual == expected

    # Maximum N and K with 50,000 dense full-ramp operations and 50,000
    # singleton operations.  This stresses grouping and maximum answer counts.
    size = 100_000
    dense_count = 50_000
    input_text = (
        f'{size} {size}\n'
        + f'1 {size} 1\n' * dense_count
        + ''.join(f'{position} 1 1\n' for position in range(1, dense_count + 1))
    )
    actual = list(map(int, run('poi-17-containers', input_text).split()))
    expected = [dense_count + (index < dense_count) for index in range(size)]
    assert actual == expected


def verify_holes() -> None:
    # Random mixed operations are compared with a literal ball simulation.
    # Positive powers guarantee that the oracle always leaves the row.
    for _ in range(180):
        size = RNG.randint(1, 100)
        operation_count = RNG.randint(1, 180)
        powers = [0] + [RNG.randint(1, size) for _ in range(size)]
        initial_powers = powers.copy()
        operations = []
        expected = []

        for _ in range(operation_count):
            if RNG.random() < 0.45:
                hole = RNG.randint(1, size)
                new_power = RNG.randint(1, size)
                operations.append(f'0 {hole} {new_power}')
                powers[hole] = new_power
            else:
                start = RNG.randint(1, size)
                operations.append(f'1 {start}')

                current = start
                jumps = 0
                last = start
                while current <= size:
                    last = current
                    current += powers[current]
                    jumps += 1
                expected.append((last, jumps))

        input_text = (
            f'{size} {operation_count}\n'
            + ' '.join(map(str, initial_powers[1:])) + '\n'
            + '\n'.join(operations) + '\n'
        )
        tokens = list(map(int, run('cf-13E', input_text).split()))
        actual = list(zip(tokens[::2], tokens[1::2]))
        assert actual == expected

    # Exercise maximum N and M.  Every query starts at the final hole, so its
    # literal answer remains one jump even as that hole is repeatedly updated.
    size = 100_000
    pairs = 50_000
    operations = ''.join(
        f'0 {size} {1 + (index % size)}\n1 {size}\n'
        for index in range(pairs)
    )
    input_text = (
        f'{size} {pairs * 2}\n'
        + ' '.join(['1'] * size) + '\n'
        + operations
    )
    actual = list(map(int, run('cf-13E', input_text).split()))
    assert actual == [value for _ in range(pairs) for value in (size, 1)]


def verify_ann_and_books() -> None:
    # Directly enumerate all subarrays in small random query intervals.  This
    # independently checks both signs of K and the direction-sensitive Mo
    # updates at the left and right boundaries.
    for _ in range(180):
        size = RNG.randint(1, 18)
        wanted = RNG.randint(-10, 10)
        types = [RNG.randint(1, 2) for _ in range(size)]
        amounts = [RNG.randint(0, 7) for _ in range(size)]
        signed = [
            amount if kind == 1 else -amount
            for kind, amount in zip(types, amounts)
        ]

        query_count = RNG.randint(1, 35)
        queries = []
        expected = []
        for _ in range(query_count):
            left = RNG.randint(1, size)
            right = RNG.randint(left, size)
            queries.append((left, right))

            count = 0
            for start in range(left - 1, right):
                total = 0
                for end in range(start, right):
                    total += signed[end]
                    count += total == wanted
            expected.append(count)

        input_text = (
            f'{size} {wanted}\n'
            + ' '.join(map(str, types)) + '\n'
            + ' '.join(map(str, amounts)) + '\n'
            + f'{query_count}\n'
            + ''.join(f'{left} {right}\n' for left, right in queries)
        )
        actual = list(map(int, run('cf-877F', input_text).split()))
        assert actual == expected

    # At the official maximum N and Q, zero-valued books with K=0 make every
    # nonempty subarray valid.  This also forces a 64-bit answer.
    size = 100_000
    query_count = 100_000
    expected = size * (size + 1) // 2
    input_text = (
        f'{size} 0\n'
        + ' '.join(['1'] * size) + '\n'
        + ' '.join(['0'] * size) + '\n'
        + f'{query_count}\n'
        + f'1 {size}\n' * query_count
    )
    actual = list(map(int, run('cf-877F', input_text).split()))
    assert actual == [expected] * query_count


def verify_company_queries_one() -> None:
    # Compare binary lifting against literal parent walking on many small,
    # irregular trees. Queries include the root, exact-depth ancestors, and
    # distances that travel above the director into the sentinel.
    for _ in range(220):
        size = RNG.randint(1, 70)
        parents = [0, 0]
        for employee in range(2, size + 1):
            parents.append(RNG.randint(1, employee - 1))

        queries = []
        expected = []
        for _ in range(RNG.randint(1, 130)):
            employee = RNG.randint(1, size)
            distance = RNG.randint(1, size + 20)
            queries.append((employee, distance))

            ancestor = employee
            for _ in range(distance):
                ancestor = parents[ancestor]
                if ancestor == 0:
                    break
            expected.append(-1 if ancestor == 0 else ancestor)

        input_text = (
            f'{size} {len(queries)}\n'
            + (' '.join(map(str, parents[2:])) + '\n' if size > 1 else '\n')
            + ''.join(
                f'{employee} {distance}\n' for employee, distance in queries
            )
        )
        actual = list(map(int, run('cses-1687', input_text).split()))
        assert actual == expected

    # Exercise both official maxima on a chain. The alternating queries have
    # known answers while forcing both successful jumps and sentinel exits.
    size = 200_000
    query_count = 200_000
    input_text = (
        f'{size} {query_count}\n'
        + ' '.join(str(employee - 1) for employee in range(2, size + 1))
        + '\n'
        + ''.join(
            f'{size} {size - 1 if query % 2 == 0 else size}\n'
            for query in range(query_count)
        )
    )
    actual = list(map(int, run('cses-1687', input_text).split()))
    assert actual == [1 if query % 2 == 0 else -1 for query in range(query_count)]


def verify_planets_queries_one() -> None:
    # A direct simulator is an independent oracle for random functional
    # graphs. Zero-step queries deliberately verify the identity jump.
    for _ in range(220):
        size = RNG.randint(1, 70)
        teleporter = [0] + [RNG.randint(1, size) for _ in range(size)]
        queries = []
        expected = []
        for _ in range(RNG.randint(1, 130)):
            planet = RNG.randint(1, size)
            count = RNG.randint(0, 250)
            queries.append((planet, count))

            destination = planet
            for _ in range(count):
                destination = teleporter[destination]
            expected.append(destination)

        input_text = (
            f'{size} {len(queries)}\n'
            + ' '.join(map(str, teleporter[1:])) + '\n'
            + ''.join(f'{planet} {count}\n' for planet, count in queries)
        )
        actual = list(map(int, run('cses-1750', input_text).split()))
        assert actual == expected

    # Every planet is a self-loop, so even the largest official step count has
    # an obvious answer. This reaches maximum N and Q without a huge oracle.
    size = 200_000
    query_count = 200_000
    input_text = (
        f'{size} {query_count}\n'
        + ' '.join(map(str, range(1, size + 1))) + '\n'
        + ''.join(
            f'{planet} {1_000_000_000 if planet % 2 else 0}\n'
            for planet in range(1, query_count + 1)
        )
    )
    actual = list(map(int, run('cses-1750', input_text).split()))
    assert actual == list(range(1, size + 1))


def verify_max_flow() -> None:
    def literal_path(
        first: int, second: int, parents: list[int], depths: list[int]
    ) -> list[int]:
        left_path = []
        right_path = []
        while depths[first] > depths[second]:
            left_path.append(first)
            first = parents[first]
        while depths[second] > depths[first]:
            right_path.append(second)
            second = parents[second]
        while first != second:
            left_path.append(first)
            right_path.append(second)
            first = parents[first]
            second = parents[second]
        return left_path + [first] + right_path[::-1]

    # Directly enumerate every route path in small random rooted trees. This
    # independently checks LCA handling, endpoint inclusion, and cancellation
    # above an LCA—including when that LCA is the root.
    for _ in range(240):
        size = RNG.randint(1, 55)
        parents = [0] * (size + 1)
        depths = [0] * (size + 1)
        edges = []
        for vertex in range(2, size + 1):
            parents[vertex] = RNG.randint(1, vertex - 1)
            depths[vertex] = depths[parents[vertex]] + 1
            edges.append((parents[vertex], vertex))

        routes = [
            (RNG.randint(1, size), RNG.randint(1, size))
            for _ in range(RNG.randint(1, 120))
        ]
        traffic = [0] * (size + 1)
        for first, second in routes:
            for vertex in literal_path(first, second, parents, depths):
                traffic[vertex] += 1

        input_text = (
            f'{size} {len(routes)}\n'
            + ''.join(f'{first} {second}\n' for first, second in edges)
            + ''.join(f'{first} {second}\n' for first, second in routes)
        )
        assert int(run('usaco-576', input_text)) == max(traffic)

    # The maximum-size chain and 50,000 repeated end-to-end routes make every
    # vertex equally busy. The iterative traversal must avoid stack overflow.
    size = 50_000
    route_count = 50_000
    input_text = (
        f'{size} {route_count}\n'
        + ''.join(f'{vertex - 1} {vertex}\n' for vertex in range(2, size + 1))
        + f'1 {size}\n' * route_count
    )
    assert int(run('usaco-576', input_text)) == route_count


def verify_sloth_naptime() -> None:
    # A literal breadth-first path oracle independently finds the unique route
    # and indexes the min(energy, route length)-th vertex on small random trees.
    for _ in range(220):
        size = RNG.randint(1, 70)
        edges = random_tree(size)
        graph = [[] for _ in range(size)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)

        queries = []
        expected = []
        for _ in range(RNG.randint(1, 130)):
            start = RNG.randrange(size)
            finish = RNG.randrange(size)
            energy = RNG.randint(0, size + 20)
            queries.append((start, finish, energy))

            previous = [-1] * size
            previous[start] = start
            queue = deque([start])
            while queue and previous[finish] == -1:
                vertex = queue.popleft()
                for next_vertex in graph[vertex]:
                    if previous[next_vertex] == -1:
                        previous[next_vertex] = vertex
                        queue.append(next_vertex)
            route = []
            vertex = finish
            while vertex != start:
                route.append(vertex)
                vertex = previous[vertex]
            route.append(start)
            route.reverse()
            expected.append(route[min(energy, len(route) - 1)] + 1)

        input_text = (
            f'{size}\n'
            + ''.join(f'{a + 1} {b + 1}\n' for a, b in edges)
            + f'{len(queries)}\n'
            + ''.join(f'{a + 1} {b + 1} {e}\n' for a, b, e in queries)
        )
        assert list(map(int, run('cfgym-102694C', input_text).split())) == expected

    # A maximum-depth chain checks iterative traversal and every lifting bit.
    size = 300_000
    input_text = (
        f'{size}\n'
        + ''.join(f'{vertex} {vertex + 1}\n' for vertex in range(1, size))
        + '5\n'
        + f'{size} 1 0\n{size} 1 {size - 1}\n1 {size} 131072\n'
        + f'1 {size} {size + 10}\n{size // 2} {size // 2} 99\n'
    )
    assert list(map(int, run('cfgym-102694C', input_text).split())) == [
        size, 1, 131_073, size, size // 2,
    ]


def verify_path_queries_two() -> None:
    # Enumerate each tiny query path explicitly; no decomposition or range data
    # structure is shared with the solution under test.
    for _ in range(180):
        size = RNG.randint(1, 55)
        edges = random_tree(size)
        graph = [[] for _ in range(size)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)
        values = [RNG.randint(1, 10**9) for _ in range(size)]
        initial_values = values.copy()
        operations = []
        expected = []
        for _ in range(120):
            if RNG.random() < 0.45:
                vertex = RNG.randrange(size)
                value = RNG.randint(1, 10**9)
                values[vertex] = value
                operations.append(f'1 {vertex + 1} {value}')
            else:
                start = RNG.randrange(size)
                finish = RNG.randrange(size)
                previous = [-1] * size
                previous[start] = start
                queue = deque([start])
                while queue and previous[finish] == -1:
                    vertex = queue.popleft()
                    for next_vertex in graph[vertex]:
                        if previous[next_vertex] == -1:
                            previous[next_vertex] = vertex
                            queue.append(next_vertex)
                answer = 0
                vertex = finish
                while vertex != start:
                    answer = max(answer, values[vertex])
                    vertex = previous[vertex]
                expected.append(max(answer, values[start]))
                operations.append(f'2 {start + 1} {finish + 1}')

        input_text = (
            f'{size} {len(operations)}\n'
            + ' '.join(map(str, initial_values)) + '\n'
            + ''.join(f'{a + 1} {b + 1}\n' for a, b in edges)
            + '\n'.join(operations) + '\n'
        )
        assert list(map(int, run('cses-2134', input_text).split())) == expected

    # Maximum N and Q on one heavy chain exercise iterative setup and updates.
    size = 200_000
    operations = ['2 1 200000', '1 100000 1000000000',
                  '2 1 200000', '2 100000 100000']
    operations += ['2 1 1'] * (200_000 - len(operations))
    input_text = (
        f'{size} {len(operations)}\n' + ' '.join(['1'] * size) + '\n'
        + ''.join(f'{v} {v + 1}\n' for v in range(1, size))
        + '\n'.join(operations) + '\n'
    )
    actual = list(map(int, run('cses-2134', input_text).split()))
    assert actual[:4] == [1, 1_000_000_000, 1_000_000_000, 1]
    assert actual[4:] == [1] * (len(actual) - 4)


def verify_cow_land() -> None:
    # Direct path reconstruction checks inclusion of both endpoints, the LCA,
    # repeated assignments, zero values, and XOR cancellation.
    for _ in range(180):
        size = RNG.randint(2, 55)
        edges = random_tree(size)
        graph = [[] for _ in range(size)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)
        values = [RNG.randint(0, 2**20) for _ in range(size)]
        initial_values = values.copy()
        operations = []
        expected = []
        for _ in range(120):
            if RNG.random() < 0.45:
                vertex = RNG.randrange(size)
                value = RNG.randint(0, 10**9)
                values[vertex] = value
                operations.append(f'1 {vertex + 1} {value}')
            else:
                start = RNG.randrange(size)
                finish = RNG.randrange(size)
                previous = [-1] * size
                previous[start] = start
                queue = deque([start])
                while queue and previous[finish] == -1:
                    vertex = queue.popleft()
                    for next_vertex in graph[vertex]:
                        if previous[next_vertex] == -1:
                            previous[next_vertex] = vertex
                            queue.append(next_vertex)
                answer = 0
                vertex = finish
                while vertex != start:
                    answer ^= values[vertex]
                    vertex = previous[vertex]
                expected.append(answer ^ values[start])
                operations.append(f'2 {start + 1} {finish + 1}')

        input_text = (
            f'{size} {len(operations)}\n'
            + ' '.join(map(str, initial_values)) + '\n'
            + ''.join(f'{a + 1} {b + 1}\n' for a, b in edges)
            + '\n'.join(operations) + '\n'
        )
        assert list(map(int, run('usaco-921', input_text).split())) == expected

    size = 100_000
    query_count = 100_000
    operations = ['2 1 100000', '1 50000 7', '2 1 100000', '2 50000 50000']
    operations += ['2 1 1'] * (query_count - len(operations))
    input_text = (
        f'{size} {query_count}\n' + ' '.join(['0'] * size) + '\n'
        + ''.join(f'{v} {v + 1}\n' for v in range(1, size))
        + '\n'.join(operations) + '\n'
    )
    actual = list(map(int, run('usaco-921', input_text).split()))
    assert actual[:4] == [0, 7, 7, 0]
    assert actual[4:] == [0] * (len(actual) - 4)


def verify_query_on_a_tree_again() -> None:
    # A direct parent walk is an independent oracle for the first black node
    # on each root path in these small random trees.
    for _ in range(220):
        size = RNG.randint(1, 45)
        parent = [-1] * size
        edges = []
        for vertex in range(1, size):
            parent[vertex] = RNG.randrange(vertex)
            edges.append((parent[vertex], vertex))

        is_black = [False] * size
        operations = []
        expected = []
        for _ in range(120):
            vertex = RNG.randrange(size)
            if RNG.random() < 0.48:
                is_black[vertex] = not is_black[vertex]
                operations.append(f"0 {vertex + 1}")
            else:
                candidate = -1
                current = vertex
                while current != -1:
                    if is_black[current]:
                        candidate = current + 1
                    current = parent[current]
                expected.append(candidate)
                operations.append(f"1 {vertex + 1}")

        input_text = (
            f"{size} {len(operations)}\n"
            + "".join(f"{first + 1} {second + 1}\n" for first, second in edges)
            + "\n".join(operations)
            + "\n"
        )
        actual = list(map(int, run("spoj-QueryOnATreeAgain", input_text).split()))
        assert actual == expected

    # Official maximum sizes plus a depth-N chain verify that all tree walks
    # are iterative and that repeated root-path queries stay efficient.
    size = 100_000
    operation_count = 100_000
    operations = ["1 100000", "0 50000", "1 100000", "0 1", "1 100000"]
    operations += ["1 1"] * (operation_count - len(operations))
    input_text = (
        f"{size} {operation_count}\n"
        + "".join(f"{vertex} {vertex + 1}\n" for vertex in range(1, size))
        + "\n".join(operations)
        + "\n"
    )
    actual = list(map(int, run("spoj-QueryOnATreeAgain", input_text).split()))
    assert actual[:3] == [-1, 50000, 1]
    assert actual[3:] == [1] * (len(actual) - 3)


def verify_ciel_the_commander() -> None:
    # For each equal-letter pair, reconstruct its literal tree path and check
    # for a strictly better (alphabetically smaller) rank.
    for _ in range(240):
        size = RNG.randint(1, 38)
        graph = [[] for _ in range(size)]
        edges = []
        for vertex in range(1, size):
            parent = RNG.randrange(vertex)
            graph[parent].append(vertex)
            graph[vertex].append(parent)
            edges.append((parent, vertex))

        input_text = (
            f"{size}\n"
            + "".join(f"{first + 1} {second + 1}\n" for first, second in edges)
        )
        labels = run("cf-321C", input_text).split()
        assert len(labels) == size
        assert all(len(label) == 1 and "A" <= label <= "Z" for label in labels)

        for first in range(size):
            for second in range(first + 1, size):
                if labels[first] != labels[second]:
                    continue
                previous = [-1] * size
                previous[first] = first
                queue = deque([first])
                while queue and previous[second] == -1:
                    vertex = queue.popleft()
                    for next_vertex in graph[vertex]:
                        if previous[next_vertex] == -1:
                            previous[next_vertex] = vertex
                            queue.append(next_vertex)
                vertex = second
                has_better_rank = False
                while True:
                    has_better_rank |= labels[vertex] < labels[first]
                    if vertex == first:
                        break
                    vertex = previous[vertex]
                assert has_better_rank

    # A maximum-depth input checks the iterative component traversals and the
    # logarithmic number of letters used by balanced centroid splits.
    size = 100_000
    input_text = f"{size}\n" + "".join(
        f"{vertex} {vertex + 1}\n" for vertex in range(1, size)
    )
    labels = run("cf-321C", input_text).split()
    assert len(labels) == size
    assert all("A" <= label <= "Z" for label in labels)
    assert max(labels) <= "R"  # ceil(log2(100000)) levels are sufficient.


def verify_village_maximum() -> None:
    def distance_matrix(graph: list[list[int]]) -> list[list[int]]:
        size = len(graph)
        distances = [[-1] * size for _ in range(size)]
        for source in range(size):
            distances[source][source] = 0
            queue = deque([source])
            while queue:
                vertex = queue.popleft()
                for next_vertex in graph[vertex]:
                    if distances[source][next_vertex] == -1:
                        distances[source][next_vertex] = distances[source][vertex] + 1
                        queue.append(next_vertex)
        return distances

    def edge_upper_bound(graph: list[list[int]]) -> int:
        size = len(graph)
        parent = [-1] * size
        order = [0]
        for vertex in order:
            for next_vertex in graph[vertex]:
                if next_vertex != parent[vertex]:
                    parent[next_vertex] = vertex
                    order.append(next_vertex)
        subtree_size = [1] * size
        for vertex in reversed(order[1:]):
            subtree_size[parent[vertex]] += subtree_size[vertex]
        return sum(
            2 * min(subtree_size[vertex], size - subtree_size[vertex])
            for vertex in range(1, size)
        )

    # Tiny trees compare the edge formula against every derangement.  This is
    # independent of the centroid construction used by the submitted program.
    for _ in range(24):
        size = RNG.randint(2, 7)
        graph = [[] for _ in range(size)]
        edges = []
        for vertex in range(1, size):
            parent = RNG.randrange(vertex)
            graph[parent].append(vertex)
            graph[vertex].append(parent)
            edges.append((parent, vertex))
        distances = distance_matrix(graph)
        brute_maximum = max(
            sum(distances[vertex][permutation[vertex]] for vertex in range(size))
            for permutation in permutations(range(size))
            if all(permutation[vertex] != vertex for vertex in range(size))
        )
        assert brute_maximum == edge_upper_bound(graph)

    # Larger random trees validate the printed construction and its literal
    # travel distance, not merely the claimed objective value.
    for _ in range(180):
        size = RNG.randint(2, 42)
        graph = [[] for _ in range(size)]
        edges = []
        for vertex in range(1, size):
            parent = RNG.randrange(vertex)
            graph[parent].append(vertex)
            graph[vertex].append(parent)
            edges.append((parent, vertex))
        input_text = f"{size}\n" + "".join(
            f"{first + 1} {second + 1}\n" for first, second in edges
        )
        output = list(map(int, run("baltic-20-VillageMaximum", input_text).split()))
        claimed, destinations = output[0], [value - 1 for value in output[1:]]
        assert len(destinations) == size
        assert sorted(destinations) == list(range(size))
        assert all(destinations[vertex] != vertex for vertex in range(size))
        distances = distance_matrix(graph)
        literal_total = sum(
            distances[vertex][destinations[vertex]] for vertex in range(size)
        )
        assert claimed == literal_total == edge_upper_bound(graph)

    # The official maximum chain checks iterative traversals and 64-bit output.
    size = 100_000
    input_text = f"{size}\n" + "".join(
        f"{vertex} {vertex + 1}\n" for vertex in range(1, size)
    )
    output = list(map(int, run("baltic-20-VillageMaximum", input_text).split()))
    claimed, destinations = output[0], output[1:]
    expected = sum(2 * min(split, size - split) for split in range(1, size))
    assert claimed == expected
    assert len(destinations) == size
    assert len(set(destinations)) == size
    assert all(destination != vertex for vertex, destination in enumerate(destinations, 1))


def verify_fixed_length_paths_one() -> None:
    # BFS supplies literal all-pairs distances on small random trees.
    for _ in range(240):
        size = RNG.randint(1, 48)
        target = RNG.randint(1, size)
        graph = [[] for _ in range(size)]
        edges = []
        for vertex in range(1, size):
            parent = RNG.randrange(vertex)
            graph[parent].append(vertex)
            graph[vertex].append(parent)
            edges.append((parent, vertex))

        expected = 0
        for source in range(size):
            distances = [-1] * size
            distances[source] = 0
            queue = deque([source])
            while queue:
                vertex = queue.popleft()
                for next_vertex in graph[vertex]:
                    if distances[next_vertex] == -1:
                        distances[next_vertex] = distances[vertex] + 1
                        queue.append(next_vertex)
            expected += sum(
                distances[target_vertex] == target
                for target_vertex in range(source + 1, size)
            )

        input_text = f"{size} {target}\n" + "".join(
            f"{first + 1} {second + 1}\n" for first, second in edges
        )
        assert int(run("cses-2080", input_text)) == expected

    size = 200_000
    target = 100_000
    input_text = f"{size} {target}\n" + "".join(
        f"{vertex} {vertex + 1}\n" for vertex in range(1, size)
    )
    assert int(run("cses-2080", input_text)) == size - target


def verify_fixed_length_paths_two() -> None:
    for _ in range(240):
        size = RNG.randint(1, 48)
        minimum = RNG.randint(1, size)
        maximum = RNG.randint(minimum, size)
        graph = [[] for _ in range(size)]
        edges = []
        for vertex in range(1, size):
            parent = RNG.randrange(vertex)
            graph[parent].append(vertex)
            graph[vertex].append(parent)
            edges.append((parent, vertex))

        expected = 0
        for source in range(size):
            distances = [-1] * size
            distances[source] = 0
            queue = deque([source])
            while queue:
                vertex = queue.popleft()
                for next_vertex in graph[vertex]:
                    if distances[next_vertex] == -1:
                        distances[next_vertex] = distances[vertex] + 1
                        queue.append(next_vertex)
            expected += sum(
                minimum <= distances[target_vertex] <= maximum
                for target_vertex in range(source + 1, size)
            )

        input_text = f"{size} {minimum} {maximum}\n" + "".join(
            f"{first + 1} {second + 1}\n" for first, second in edges
        )
        assert int(run("cses-2081", input_text)) == expected

    size = 200_000
    minimum, maximum = 99_999, 100_001
    input_text = f"{size} {minimum} {maximum}\n" + "".join(
        f"{vertex} {vertex + 1}\n" for vertex in range(1, size)
    )
    expected = sum(size - distance for distance in range(minimum, maximum + 1))
    assert int(run("cses-2081", input_text)) == expected


def verify_yin_and_yang() -> None:
    # Enumerate every unordered path and test every internal rest stop directly.
    for _ in range(260):
        size = RNG.randint(2, 34)
        graph = [[] for _ in range(size)]
        edges = []
        for vertex in range(1, size):
            parent = RNG.randrange(vertex)
            edge_type = RNG.randrange(2)
            weight = 1 if edge_type == 0 else -1
            graph[parent].append((vertex, weight))
            graph[vertex].append((parent, weight))
            edges.append((parent, vertex, edge_type))

        expected = 0
        for source in range(size):
            parent = [-1] * size
            parent_weight = [0] * size
            order = [source]
            parent[source] = source
            for vertex in order:
                for next_vertex, weight in graph[vertex]:
                    if parent[next_vertex] == -1:
                        parent[next_vertex] = vertex
                        parent_weight[next_vertex] = weight
                        order.append(next_vertex)

            for target in range(source + 1, size):
                weights = []
                vertex = target
                while vertex != source:
                    weights.append(parent_weight[vertex])
                    vertex = parent[vertex]
                weights.reverse()
                total = sum(weights)
                prefix = 0
                valid = False
                for weight in weights[:-1]:
                    prefix += weight
                    if prefix == 0 and total - prefix == 0:
                        valid = True
                expected += valid

        input_text = f"{size}\n" + "".join(
            f"{first + 1} {second + 1} {edge_type}\n"
            for first, second, edge_type in edges
        )
        assert int(run("usaco-286", input_text)) == expected

    # A maximum chain alternates colors.  This primarily checks iterative
    # component/path traversals and 64-bit counting under the official limit.
    size = 100_000
    input_text = f"{size}\n" + "".join(
        f"{vertex} {vertex + 1} {vertex % 2}\n"
        for vertex in range(1, size)
    )
    output = int(run("usaco-286", input_text))
    assert 0 <= output <= size * (size - 1) // 2


def verify_point_location() -> None:
    tests = []
    expected = []
    for _ in range(1200):
        while True:
            first = (RNG.randint(-10**9, 10**9), RNG.randint(-10**9, 10**9))
            second = (RNG.randint(-10**9, 10**9), RNG.randint(-10**9, 10**9))
            if first != second:
                break
        point = (RNG.randint(-10**9, 10**9), RNG.randint(-10**9, 10**9))
        cross_value = (
            (second[0] - first[0]) * (point[1] - first[1])
            - (second[1] - first[1]) * (point[0] - first[0])
        )
        expected.append("LEFT" if cross_value > 0 else "RIGHT" if cross_value < 0 else "TOUCH")
        tests.append((*first, *second, *point))
    # Force collinear and extreme-coordinate cases instead of hoping random
    # generation happens to produce them.
    tests.extend([
        (-10**9, -10**9, 10**9, 10**9, 0, 0),
        (-10**9, 10**9, 10**9, -10**9, 10**9, 10**9),
    ])
    expected.extend(["TOUCH", "LEFT"])
    input_text = f"{len(tests)}\n" + "".join(
        " ".join(map(str, test)) + "\n" for test in tests
    )
    assert run("point", input_text).split() == expected


def verify_segment_intersection() -> None:
    def orientation(a, b, c):
        value = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return (value > 0) - (value < 0)

    def on_segment(a, b, p):
        return (
            orientation(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
        )

    def exact_intersection(points):
        a, b, c, d = points
        if a == b:
            return [(Fraction(a[0]), Fraction(a[1]))] if on_segment(c, d, a) else []
        if c == d:
            return [(Fraction(c[0]), Fraction(c[1]))] if on_segment(a, b, c) else []

        ab_c = orientation(a, b, c)
        ab_d = orientation(a, b, d)
        cd_a = orientation(c, d, a)
        cd_b = orientation(c, d, b)
        if ab_c == ab_d == cd_a == cd_b == 0:
            common = sorted({
                point for point in points
                if on_segment(a, b, point) and on_segment(c, d, point)
            })
            if not common:
                return []
            endpoints = [common[0]] if len(common) == 1 else [common[0], common[-1]]
            return [(Fraction(x), Fraction(y)) for x, y in endpoints]

        if ab_c * ab_d > 0 or cd_a * cd_b > 0:
            return []

        rx, ry = b[0] - a[0], b[1] - a[1]
        sx, sy = d[0] - c[0], d[1] - c[1]
        denominator = rx * sy - ry * sx
        if denominator == 0:
            return []
        parameter = Fraction((c[0] - a[0]) * sy - (c[1] - a[1]) * sx, denominator)
        return [(Fraction(a[0]) + parameter * rx, Fraction(a[1]) + parameter * ry)]

    cases = []
    expected_points = []
    for _ in range(1000):
        points = [
            (RNG.randint(-15, 15), RNG.randint(-15, 15)) for _ in range(4)
        ]
        expected_points.append(exact_intersection(points))
        cases.append(points)

    input_text = f"{len(cases)}\n" + "".join(
        " ".join(str(value) for point in points for value in point) + "\n"
        for points in cases
    )
    lines = run("kattis-segmentintersection", input_text).splitlines()
    assert len(lines) == len(cases)
    for line, expected in zip(lines, expected_points):
        tokens = line.split()
        if not expected:
            assert tokens == ["none"]
            continue
        values = list(map(float, tokens))
        actual = list(zip(values[::2], values[1::2]))
        assert len(actual) == len(expected)
        for (actual_x, actual_y), (expected_x, expected_y) in zip(actual, expected):
            assert abs(actual_x - float(expected_x)) <= 0.011
            assert abs(actual_y - float(expected_y)) <= 0.011


def verify_segment_distance() -> None:
    def orientation(a, b, p):
        value = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        return (value > 0) - (value < 0)

    def on_segment(a, b, p):
        return (
            orientation(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
        )

    def intersects(a, b, c, d):
        values = (
            orientation(a, b, c),
            orientation(a, b, d),
            orientation(c, d, a),
            orientation(c, d, b),
        )
        if values[0] == 0 and on_segment(a, b, c):
            return True
        if values[1] == 0 and on_segment(a, b, d):
            return True
        if values[2] == 0 and on_segment(c, d, a):
            return True
        if values[3] == 0 and on_segment(c, d, b):
            return True
        return values[0] * values[1] < 0 and values[2] * values[3] < 0

    def point_distance(point, first, second):
        dx = second[0] - first[0]
        dy = second[1] - first[1]
        length_squared = dx * dx + dy * dy
        if length_squared == 0:
            return sqrt((point[0] - first[0]) ** 2 + (point[1] - first[1]) ** 2)
        parameter = (
            (point[0] - first[0]) * dx + (point[1] - first[1]) * dy
        ) / length_squared
        parameter = max(0.0, min(1.0, parameter))
        closest = (first[0] + parameter * dx, first[1] + parameter * dy)
        return sqrt((point[0] - closest[0]) ** 2 + (point[1] - closest[1]) ** 2)

    def expected_distance(points):
        a, b, c, d = points
        if intersects(a, b, c, d):
            return 0.0
        return min(
            point_distance(a, c, d),
            point_distance(b, c, d),
            point_distance(c, a, b),
            point_distance(d, a, b),
        )

    cases = [
        ((0, 0), (0, 0), (3, 4), (3, 4)),
        ((-10**9, 0), (10**9, 0), (0, 1), (0, 2)),
        ((0, 0), (5, 0), (2, 0), (8, 0)),
    ]
    for _ in range(1200):
        cases.append(tuple(
            (RNG.randint(-10**6, 10**6), RNG.randint(-10**6, 10**6))
            for _ in range(4)
        ))

    input_text = f"{len(cases)}\n" + "".join(
        " ".join(str(value) for point in points for value in point) + "\n"
        for points in cases
    )
    actual = list(map(float, run("kattis-segmentdistance", input_text).split()))
    expected = [expected_distance(points) for points in cases]
    assert len(actual) == len(expected)
    for observed, wanted in zip(actual, expected):
        assert abs(observed - wanted) <= 0.011


def verify_point_in_polygon() -> None:
    def orientation(a, b, p):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])

    def on_segment(a, b, p):
        return (
            orientation(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
        )

    # Use the winding-number rule as an independent oracle.  Unlike the C++
    # solution's horizontal parity ray, it counts signed upward/downward edge
    # crossings around the query.
    def classify(polygon, query):
        winding = 0
        for index, first in enumerate(polygon):
            second = polygon[(index + 1) % len(polygon)]
            if on_segment(first, second, query):
                return "on"
            turn = orientation(first, second, query)
            if first[1] <= query[1] < second[1] and turn > 0:
                winding += 1
            elif second[1] <= query[1] < first[1] and turn < 0:
                winding -= 1
        return "in" if winding else "out"

    # A concave L shape makes sure bounding-box membership is not confused
    # with polygon membership.  It also supplies horizontal/vertical boundary
    # queries before the randomized rectangles below.
    concave = [(0, 0), (6, 0), (6, 2), (2, 2), (2, 6), (0, 6)]
    concave_queries = [(1, 1), (4, 4), (2, 4), (6, 2), (-1, 1)]
    batches = [(concave, concave_queries)]
    expected = [classify(concave, query) for query in concave_queries]
    for _ in range(450):
        left = RNG.randint(-1000, 900)
        bottom = RNG.randint(-1000, 900)
        right = RNG.randint(left + 1, 1000)
        top = RNG.randint(bottom + 1, 1000)
        polygon = [(left, bottom), (right, bottom), (right, top), (left, top)]
        if RNG.randrange(2):
            polygon.reverse()
        queries = [
            (RNG.randint(-1100, 1100), RNG.randint(-1100, 1100))
            for _ in range(10)
        ]
        queries.extend([polygon[0], ((left + right) // 2, bottom)])
        batches.append((polygon, queries))
        expected.extend(classify(polygon, query) for query in queries)

    input_text = "".join(
        f"{len(polygon)}\n"
        + "".join(f"{x} {y}\n" for x, y in polygon)
        + f"{len(queries)}\n"
        + "".join(f"{x} {y}\n" for x, y in queries)
        for polygon, queries in batches
    ) + "0\n"
    assert run("kattis-pointinpolygon", input_text).split() == expected


def verify_polygon_area() -> None:
    def format_answer(polygon):
        doubled = sum(
            polygon[index][0] * polygon[(index + 1) % len(polygon)][1]
            - polygon[index][1] * polygon[(index + 1) % len(polygon)][0]
            for index in range(len(polygon))
        )
        direction = "CCW" if doubled > 0 else "CW"
        magnitude = abs(doubled)
        return f"{direction} {magnitude // 2}.{'5' if magnitude % 2 else '0'}"

    polygons = [
        [(0, 0), (1, 0), (0, 1)],
        [(0, 0), (0, 1), (1, 0)],
        [(-10**9, -10**9), (10**9, -10**9), (10**9, 10**9), (-10**9, 10**9)],
    ]
    for _ in range(900):
        left = RNG.randint(-10**6, 10**6 - 2)
        bottom = RNG.randint(-10**6, 10**6 - 2)
        right = RNG.randint(left + 1, 10**6)
        top = RNG.randint(bottom + 1, 10**6)
        polygon = [(left, bottom), (right, bottom), (right, top), (left, top)]
        if RNG.randrange(2):
            polygon.reverse()
        shift = RNG.randrange(4)
        polygon = polygon[shift:] + polygon[:shift]
        polygons.append(polygon)

    input_text = "".join(
        f"{len(polygon)}\n" + "".join(f"{x} {y}\n" for x, y in polygon)
        for polygon in polygons
    ) + "0\n"
    assert run("kattis-polygonarea", input_text).splitlines() == [
        format_answer(polygon) for polygon in polygons
    ]


def verify_max_points_on_line() -> None:
    def brute(points):
        if len(points) <= 2:
            return len(points)

        best = 2
        # This oracle never computes or normalizes a slope.  It tests the
        # determinant equation for every candidate line and every point.
        for first, second in combinations(points, 2):
            count = sum(
                (second[0] - first[0]) * (point[1] - first[1])
                == (second[1] - first[1]) * (point[0] - first[0])
                for point in points
            )
            best = max(best, count)
        return best

    cases = [
        [(0, 0)],
        [(0, -3), (0, 2), (0, 9), (4, 1)],
        [(-4, -6), (0, 0), (2, 3), (4, 6), (1, 0)],
        [(-10**4, -10**4), (0, 0), (10**4, 10**4)],
    ]
    for _ in range(500):
        size = RNG.randint(1, 12)
        points = set()
        while len(points) < size:
            points.add((RNG.randint(-20, 20), RNG.randint(-20, 20)))
        cases.append(list(points))

    for points in cases:
        input_text = f"{len(points)}\n" + "".join(
            f"{x} {y}\n" for x, y in points
        )
        assert int(run("leetcode-149", input_text)) == brute(points)


def verify_restaurant_customers() -> None:
    cases = [
        [(5, 8), (2, 4), (3, 9)],
        [(1, 2)],
        [(1, 10), (2, 9), (3, 8), (4, 7)],
    ]
    for _ in range(600):
        customer_count = RNG.randint(1, 25)
        # Sampling distinct endpoints follows the official guarantee and also
        # makes each randomly paired interval nonempty after sorting its ends.
        endpoints = RNG.sample(range(1, 500), 2 * customer_count)
        visits = []
        for index in range(0, len(endpoints), 2):
            first, second = sorted(endpoints[index:index + 2])
            visits.append((first, second))
        cases.append(visits)

    for visits in cases:
        # Directly ask how many half-open visits contain every event time.
        # This shares no event-counter state with the solution.
        times = [time for visit in visits for time in visit]
        expected = max(
            sum(arrival <= time < departure for arrival, departure in visits)
            for time in times
        )
        input_text = f"{len(visits)}\n" + "".join(
            f"{arrival} {departure}\n" for arrival, departure in visits
        )
        assert int(run("cses-1619", input_text)) == expected

    # The maximum official N checks the sort and allocation sizes.  Every
    # interval is disjoint, so the expected peak is visibly one.
    customer_count = 200_000
    input_text = f"{customer_count}\n" + "".join(
        f"{2 * index + 1} {2 * index + 2}\n"
        for index in range(customer_count)
    )
    assert int(run("cses-1619", input_text)) == 1


def verify_square_overlap() -> None:
    def brute(centers, side_length):
        overlaps = []
        for first, second in combinations(centers, 2):
            dx = abs(first[0] - second[0])
            dy = abs(first[1] - second[1])
            if dx < side_length and dy < side_length:
                overlaps.append((side_length - dx) * (side_length - dy))
        if len(overlaps) > 1:
            return -1
        return overlaps[0] if overlaps else 0

    cases = [
        (6, [(0, 0), (8, 4), (-2, 1), (0, 7)]),
        (4, [(0, 0), (4, 0), (0, 4), (4, 4)]),
        (10, [(0, 0), (3, 4), (100, 100)]),
        (2, [(-10**6, -10**6), (10**6, 10**6)]),
    ]
    for _ in range(900):
        side_length = 2 * RNG.randint(1, 15)
        size = RNG.randint(2, 18)
        centers = set()
        while len(centers) < size:
            centers.add((RNG.randint(-60, 60), RNG.randint(-60, 60)))
        cases.append((side_length, list(centers)))

    for side_length, centers in cases:
        input_text = f"{len(centers)} {side_length}\n" + "".join(
            f"{x} {y}\n" for x, y in centers
        )
        assert int(run("usaco-227", input_text)) == brute(centers, side_length)

    # Maximum N with centers spaced farther apart than K checks the intended
    # O(N log N) behavior and keeps every coordinate inside the official range.
    square_count = 50_000
    input_text = f"{square_count} 2\n" + "".join(
        f"{-1_000_000 + 3 * index} 0\n" for index in range(square_count)
    )
    assert int(run("usaco-227", input_text)) == 0


def verify_seeing_the_boundary() -> None:
    def orientation(first, second, third):
        return ((second[0] - first[0]) * (third[1] - first[1])
                - (second[1] - first[1]) * (third[0] - first[0]))

    def on_segment(first, second, point):
        return (
            orientation(first, second, point) == 0
            and min(first[0], second[0]) <= point[0] <= max(first[0], second[0])
            and min(first[1], second[1]) <= point[1] <= max(first[1], second[1])
        )

    def segments_intersect(first, second, third, fourth):
        turns = (
            orientation(first, second, third),
            orientation(first, second, fourth),
            orientation(third, fourth, first),
            orientation(third, fourth, second),
        )
        if turns[0] == 0 and on_segment(first, second, third):
            return True
        if turns[1] == 0 and on_segment(first, second, fourth):
            return True
        if turns[2] == 0 and on_segment(third, fourth, first):
            return True
        if turns[3] == 0 and on_segment(third, fourth, second):
            return True
        return ((turns[0] > 0) != (turns[1] > 0)
                and (turns[2] > 0) != (turns[3] > 0))

    def fence_posts(side):
        # Generate each of the 4*N posts once in counterclockwise order.
        return (
            [(coordinate, 0) for coordinate in range(side)]
            + [(side, coordinate) for coordinate in range(side)]
            + [(coordinate, side) for coordinate in range(side, 0, -1)]
            + [(0, coordinate) for coordinate in range(side, 0, -1)]
        )

    def brute(side, observer, rocks):
        visible = 0
        for post in fence_posts(side):
            blocked = False
            for polygon in rocks:
                for index, first in enumerate(polygon):
                    second = polygon[(index + 1) % len(polygon)]
                    if segments_intersect(observer, post, first, second):
                        blocked = True
                        break
                if blocked:
                    break
            visible += not blocked
        return visible

    cases = [
        (100, (60, 50), [[
            (70, 40), (75, 40), (80, 40), (80, 50), (70, 60)
        ]]),
        (10, (5, 5), [[(7, 4), (8, 4), (8, 6), (7, 6)]]),
        (12, (2, 7), [[(5, 2), (8, 2), (8, 4), (5, 4)],
                       [(7, 8), (9, 8), (9, 10), (7, 10)]]),
    ]

    for _ in range(500):
        side = RNG.randint(7, 24)
        observer = (RNG.randint(1, side - 1), RNG.randint(1, side - 1))
        while True:
            x1, x2 = sorted(RNG.sample(range(1, side), 2))
            y1, y2 = sorted(RNG.sample(range(1, side), 2))
            if not (x1 <= observer[0] <= x2 and y1 <= observer[1] <= y2):
                break
        cases.append((side, observer, [[
            (x1, y1), (x2, y1), (x2, y2), (x1, y2)
        ]]))

    for side, observer, rocks in cases:
        input_text = f'{side} {len(rocks)}\n{observer[0]} {observer[1]}\n'
        input_text += ''.join(
            f'{len(polygon)}\n'
            + ''.join(f'{x} {y}\n' for x, y in polygon)
            for polygon in rocks
        )
        assert int(run('ioi-03-SeeingTheBoundary', input_text)) == brute(
            side, observer, rocks
        )


def verify_antenna() -> None:
    def circle_from_three(first, second, third):
        ax, ay = first
        bx, by = second
        cx, cy = third
        determinant = 2.0 * (
            ax * (by - cy) + bx * (cy - ay) + cx * (ay - by)
        )
        if abs(determinant) < 1e-12:
            return None
        ux = (
            (ax * ax + ay * ay) * (by - cy)
            + (bx * bx + by * by) * (cy - ay)
            + (cx * cx + cy * cy) * (ay - by)
        ) / determinant
        uy = (
            (ax * ax + ay * ay) * (cx - bx)
            + (bx * bx + by * by) * (ax - cx)
            + (cx * cx + cy * cy) * (bx - ax)
        ) / determinant
        return (ux, uy, sqrt((ux - ax) ** 2 + (uy - ay) ** 2))

    def brute(points, required):
        candidates = []
        for first, second in combinations(points, 2):
            center_x = (first[0] + second[0]) / 2.0
            center_y = (first[1] + second[1]) / 2.0
            radius = sqrt((first[0] - second[0]) ** 2
                          + (first[1] - second[1]) ** 2) / 2.0
            candidates.append((center_x, center_y, radius))
        for triple in combinations(points, 3):
            circle = circle_from_three(*triple)
            if circle is not None:
                candidates.append(circle)

        return min(
            radius
            for center_x, center_y, radius in candidates
            if sum(
                (x - center_x) ** 2 + (y - center_y) ** 2
                <= (radius + 1e-8) ** 2
                for x, y in points
            ) >= required
        )

    cases = [
        ([(2, 2), (6, 2), (6, 5), (2, 8)], 3),
        ([(0, 0), (2, 0)], 2),
        ([(0, 0), (4, 0), (0, 3)], 3),
    ]
    for _ in range(160):
        size = RNG.randint(2, 8)
        points = set()
        while len(points) < size:
            points.add((RNG.randint(0, 20), RNG.randint(0, 20)))
        cases.append((list(points), RNG.randint(2, size)))

    for points, required in cases:
        input_text = f'{len(points)} {required}\n' + ''.join(
            f'{x} {y}\n' for x, y in points
        )
        output = list(map(float, run('ceoi-06-antenna', input_text).split()))
        radius, center_x, center_y = output
        expected = brute(points, required)
        assert abs(radius - expected) <= 2e-6
        assert sum(
            (x - center_x) ** 2 + (y - center_y) ** 2
            <= (radius + 0.0002 + 1e-8) ** 2
            for x, y in points
        ) >= required


def verify_convex_hull() -> None:
    def turn(first, second, third):
        return ((second[0] - first[0]) * (third[1] - first[1])
                - (second[1] - first[1]) * (third[0] - first[0]))

    def distance_squared(first, second):
        return ((first[0] - second[0]) ** 2
                + (first[1] - second[1]) ** 2)

    def gift_wrap(points):
        # Jarvis march is deliberately different from the C++ monotone-chain
        # implementation.  It chooses the next supporting point directly.
        unique = sorted(set(points))
        if len(unique) <= 1:
            return unique
        start = unique[0]
        hull = []
        current = start
        while True:
            hull.append(current)
            candidate = next(point for point in unique if point != current)
            for point in unique:
                direction = turn(current, candidate, point)
                if (direction < 0 or
                        (direction == 0
                         and distance_squared(current, point)
                         > distance_squared(current, candidate))):
                    candidate = point
            current = candidate
            if current == start:
                return hull

    cases = [
        [(0, 0)],
        [(5, 5), (5, 5), (5, 5)],
        [(0, 0), (1, 0), (2, 0), (3, 0)],
        [(0, 0), (4, 0), (4, 3), (0, 3), (2, 1), (4, 0)],
    ]
    for _ in range(700):
        cases.append([
            (RNG.randint(-25, 25), RNG.randint(-25, 25))
            for _ in range(RNG.randint(1, 35))
        ])

    for points in cases:
        input_text = f'{len(points)}\n' + ''.join(
            f'{x} {y}\n' for x, y in points
        ) + '0\n'
        tokens = list(map(int, run('kattis-convexhull', input_text).split()))
        hull_size = tokens[0]
        actual = list(zip(tokens[1::2], tokens[2::2]))
        assert len(actual) == hull_size
        assert actual == gift_wrap(points)
        if hull_size >= 3:
            assert all(
                turn(actual[index - 2], actual[index - 1], actual[index]) > 0
                for index in range(hull_size)
            )

    # Exercise the official per-case limit and duplicate removal.
    points = [(index, (index * index) % 997) for index in range(10_000)]
    output = run(
        'kattis-convexhull',
        '10000\n' + ''.join(f'{x} {y}\n' for x, y in points) + '0\n',
    )
    assert int(output.split()[0]) >= 2


def verify_robert_hood() -> None:
    cases = [
        [(2, 2), (-1, -2)],
        [(0, 0), (4, 0), (4, 3), (0, 3), (2, 1)],
        [(0, 0), (1, 0), (2, 0), (3, 0)],
        [(5, 5), (5, 5)],
    ]
    for _ in range(800):
        cases.append([
            (RNG.randint(-40, 40), RNG.randint(-40, 40))
            for _ in range(RNG.randint(2, 45))
        ])

    for points in cases:
        expected_squared = max(
            (first[0] - second[0]) ** 2 + (first[1] - second[1]) ** 2
            for first, second in combinations(points, 2)
        )
        input_text = f'{len(points)}\n' + ''.join(
            f'{x} {y}\n' for x, y in points
        )
        actual = float(run('kattis-roberthood', input_text))
        assert abs(actual - sqrt(expected_squared)) <= 1e-7

    # Maximum input-size read with a tiny hull verifies the intended scaling.
    points = [(-1000, -1000), (1000, -1000),
              (1000, 1000), (-1000, 1000)]
    input_text = '100000\n' + ''.join(
        f'{points[index % 4][0]} {points[index % 4][1]}\n'
        for index in range(100_000)
    )
    assert abs(float(run('kattis-roberthood', input_text))
               - sqrt(8_000_000)) <= 1e-7


def verify_water_balance() -> None:
    def exact_oracle(values):
        # The first answer is the smallest prefix average.  Remove the longest
        # prefix attaining it and repeat; Fraction keeps this oracle exact.
        answer = []
        start = 0
        while start < len(values):
            running_sum = 0
            best_average = None
            best_end = start
            for end in range(start, len(values)):
                running_sum += values[end]
                average = Fraction(running_sum, end - start + 1)
                if best_average is None or average <= best_average:
                    best_average = average
                    best_end = end
            answer.extend([best_average] * (best_end - start + 1))
            start = best_end + 1
        return answer

    cases = [
        [7, 5, 5, 7],
        [7, 8, 8, 10, 12],
        [4, 3, 2, 1],
        [1],
        [3, 9, 5, 5, 1, 7, 5, 3, 8, 7],
    ]
    for _ in range(900):
        cases.append([
            RNG.randint(1, 30) for _ in range(RNG.randint(1, 14))
        ])

    for values in cases:
        input_text = f'{len(values)}\n' + ' '.join(map(str, values)) + '\n'
        actual = list(map(float, run('cf-1299C', input_text).split()))
        expected = exact_oracle(values)
        assert len(actual) == len(values)
        assert all(abs(got - float(want)) <= 1e-9
                   for got, want in zip(actual, expected))
        assert all(left <= right + 1e-12
                   for left, right in zip(actual, actual[1:]))
        assert abs(sum(actual) - sum(values)) <= 1e-6

    # The full official N limit catches accidental quadratic behavior.
    size = 1_000_000
    output = run('cf-1299C', f'{size}\n' + '1 ' * size + '\n').split()
    assert len(output) == size
    assert output[0] == '1.0000000000' and output[-1] == '1.0000000000'


def verify_fair_nut_rectangles() -> None:
    def quadratic_oracle(rectangles):
        rectangles = sorted(rectangles)
        dp = []
        answer = 0
        for index, (x, y, cost) in enumerate(rectangles):
            previous = max(
                [0] + [
                    dp[earlier] - rectangles[earlier][0] * y
                    for earlier in range(index)
                ]
            )
            dp.append(x * y - cost + previous)
            answer = max(answer, dp[-1])
        return answer

    cases = [
        [(1, 3, 1), (3, 2, 1), (4, 1, 1)],
        [(5, 7, 35)],
        [(1, 10, 10), (2, 9, 18), (3, 8, 24)],
    ]
    for _ in range(900):
        size = RNG.randint(1, 18)
        xs = sorted(RNG.sample(range(1, 100), size))
        ys = sorted(RNG.sample(range(1, 100), size), reverse=True)
        cases.append([
            (x, y, RNG.randint(1, x * y))
            for x, y in zip(xs, ys)
        ])

    for rectangles in cases:
        input_text = f'{len(rectangles)}\n' + ''.join(
            f'{x} {y} {cost}\n' for x, y, cost in rectangles
        )
        assert int(run('cf-1083E', input_text)) == quadratic_oracle(rectangles)

    # Full official N: all costs equal their areas, so starting any rectangle
    # yields zero and every predecessor only subtracts overlap.
    size = 1_000_000
    input_text = f'{size}\n' + ''.join(
        f'{index} {size - index + 1} {index * (size - index + 1)}\n'
        for index in range(1, size + 1)
    )
    assert int(run('cf-1083E', input_text)) == 0


def verify_commando() -> None:
    def quadratic_oracle(values, quadratic, linear, constant):
        prefix = [0]
        for value in values:
            prefix.append(prefix[-1] + value)
        dp = [0]
        for end in range(1, len(values) + 1):
            dp.append(max(
                dp[start]
                + quadratic * (prefix[end] - prefix[start]) ** 2
                + linear * (prefix[end] - prefix[start])
                + constant
                for start in range(end)
            ))
        return dp[-1]

    cases = [
        ([1, 2, 3, 4, 5], -1, 2, 3),
        ([10], -5, -7, 11),
        ([1, 1, 1, 1], -100, 0, 100),
    ]
    for _ in range(1_000):
        cases.append((
            [RNG.randint(1, 20) for _ in range(RNG.randint(1, 22))],
            -RNG.randint(1, 20),
            RNG.randint(-30, 30),
            RNG.randint(-30, 30),
        ))

    for values, quadratic, linear, constant in cases:
        input_text = (
            f'{len(values)} {quadratic} {linear} {constant}\n'
            + ' '.join(map(str, values)) + '\n'
        )
        actual = int(run('apio-10-Commando', input_text))
        assert actual == quadratic_oracle(values, quadratic, linear, constant)

    # With score -s^2, unit-size singleton groups are optimal.
    size = 1_000_000
    input_text = f'{size} -1 0 0\n' + '1 ' * size + '\n'
    assert int(run('apio-10-Commando', input_text)) == -size


def verify_two_sawmills() -> None:
    def enumerate_pairs(weights, distances):
        size = len(weights)
        prefix_weight = [0]
        positions = [0] * (size + 2)
        base_cost = 0
        for index, (weight, distance) in enumerate(
            zip(weights, distances), start=1
        ):
            prefix_weight.append(prefix_weight[-1] + weight)
            positions[index + 1] = positions[index] + distance
            base_cost += prefix_weight[index] * distance

        return min(
            base_cost
            - prefix_weight[first] * (positions[second] - positions[first])
            - prefix_weight[second] * (positions[size + 1] - positions[second])
            for first in range(1, size)
            for second in range(first + 1, size + 1)
        )

    cases = [
        ([1, 2, 3, 1, 3, 1, 2, 1, 1], [2, 1, 3, 1, 2, 6, 1, 2, 1]),
        ([5, 7], [3, 4]),
        ([100, 1, 1, 1], [1, 1, 1, 1]),
    ]
    for _ in range(900):
        size = RNG.randint(2, 18)
        cases.append((
            [RNG.randint(1, 20) for _ in range(size)],
            [RNG.randint(1, 20) for _ in range(size)],
        ))

    for weights, distances in cases:
        input_text = f'{len(weights)}\n' + ''.join(
            f'{weight} {distance}\n'
            for weight, distance in zip(weights, distances)
        )
        assert int(run('ceoi-04-TwoSawmills', input_text)) == enumerate_pairs(
            weights, distances
        )

    # Full official N with unit data.  For a fixed second sawmill b, the two
    # upper triangular costs are minimized by splitting b as evenly as possible.
    size = 20_000
    expected = min(
        min(
            first * (first - 1) // 2
            + (second - first) * (second - first - 1) // 2
            for first in {second // 2, (second + 1) // 2}
            if 1 <= first < second
        )
        + (size - second) * (size - second + 1) // 2
        for second in range(2, size + 1)
    )
    input_text = f'{size}\n' + '1 1\n' * size
    assert int(run('ceoi-04-TwoSawmills', input_text)) == expected


def verify_houses_and_schools() -> None:
    def partition_oracle(children, school_count):
        size = len(children)
        segment_cost = [[0] * size for _ in range(size)]

        # A contiguous group served by one school is minimized at a weighted
        # median.  Enumerating every candidate school is intentionally simple
        # and independent of the production valley/peak convex-hull DP.
        for left in range(size):
            for right in range(left, size):
                segment_cost[left][right] = min(
                    sum(
                        children[index] * abs(index - school)
                        for index in range(left, right + 1)
                    )
                    for school in range(left, right + 1)
                )

        infinity = 10**30
        dp = [[infinity] * (size + 1) for _ in range(school_count + 1)]
        dp[0][0] = 0
        for used in range(1, school_count + 1):
            for right in range(1, size + 1):
                dp[used][right] = min(
                    (
                        dp[used - 1][left] + segment_cost[left][right - 1]
                        for left in range(used - 1, right)
                    ),
                    default=infinity,
                )
        return dp[school_count][size]

    cases = [
        ([2, 7, 1, 4, 6, 4], 2),
        ([9], 1),
        ([1, 1, 1, 1, 1], 2),
        ([100, 1, 1, 1, 100], 2),
    ]
    for _ in range(500):
        size = RNG.randint(1, 13)
        cases.append((
            [RNG.randint(1, 25) for _ in range(size)],
            RNG.randint(1, size),
        ))

    for children, school_count in cases:
        input_text = (
            f'{len(children)} {school_count}\n'
            + ' '.join(map(str, children)) + '\n'
        )
        actual = int(run('cses-2087', input_text))
        assert actual == partition_oracle(children, school_count)

    # At the maximum N, putting one school at every house makes every walk
    # zero.  K=N also exercises all nine million O(NK) DP transitions.
    size = 3_000
    assert int(run(
        'cses-2087',
        f'{size} {size}\n' + '1000000000 ' * size + '\n',
    )) == 0


def verify_feast_of_pigs() -> None:
    def literal_oracle(momo_count, hunger):
        return sum(
            all(index % value != 0 for value in hunger)
            for index in range(momo_count)
        )

    cases = [
        (20, [3, 6, 5]),
        (1, [1]),
        (30, [2, 4, 8]),
        (100, [6, 10, 15]),
    ]
    for _ in range(700):
        momo_count = RNG.randint(1, 600)
        hunger = [
            RNG.randint(1, momo_count)
            for _ in range(RNG.randint(1, 20))
        ]
        cases.append((momo_count, hunger))

    for momo_count, hunger in cases:
        input_text = (
            f'{momo_count} {len(hunger)}\n'
            + ''.join(f'{value}\n' for value in hunger)
        )
        actual = int(run('spoj-momos', input_text))
        assert actual == literal_oracle(momo_count, hunger)

    # Force the large-N inclusion-exclusion branch.  One hunger value equal to
    # N eats only momo zero, while duplicate/redundant divisors must not alter
    # the union.  These cases also exercise overflow-safe LCM capping.
    assert int(run(
        'spoj-momos',
        '100000000000000 1\n100000000000000\n',
    )) == 99_999_999_999_999
    assert int(run(
        'spoj-momos',
        '100000000000000 5\n2\n4\n8\n16\n32\n',
    )) == 50_000_000_000_000


def verify_fibonacci_numbers() -> None:
    modulus = 1_000_000_007

    def fast_doubling(index):
        if index == 0:
            return 0, 1
        first, second = fast_doubling(index // 2)
        even = first * ((2 * second - first) % modulus) % modulus
        odd = (first * first + second * second) % modulus
        return (odd, (even + odd) % modulus) if index % 2 else (even, odd)

    indices = [0, 1, 2, 10, 10**18]
    indices.extend(RNG.randrange(10**18 + 1) for _ in range(120))
    for index in indices:
        actual = int(run('cses-1722', f'{index}\n'))
        assert actual == fast_doubling(index)[0]


def verify_recursive_sequence() -> None:
    modulus = 1_000_000_000
    cases = []
    expected = []

    # A direct recurrence generator is deliberately independent of the matrix
    # representation used by the C++ solution.
    for _ in range(500):
        order = RNG.randint(1, 7)
        initial = [RNG.randrange(modulus + 1) for _ in range(order)]
        coefficients = [RNG.randrange(12) for _ in range(order)]
        target = RNG.randint(1, 35)

        values = [value % modulus for value in initial]
        while len(values) < target:
            next_value = sum(
                coefficients[offset] * values[-1 - offset]
                for offset in range(order)
            ) % modulus
            values.append(next_value)

        cases.append((order, initial, coefficients, target))
        expected.append(values[target - 1])

    input_text = str(len(cases)) + '\n' + ''.join(
        f"{order}\n"
        + ' '.join(map(str, initial)) + '\n'
        + ' '.join(map(str, coefficients)) + '\n'
        + f"{target}\n"
        for order, initial, coefficients, target in cases
    )
    actual = list(map(int, run('spoj-seq', input_text).split()))
    assert actual == expected

    # An order-one recurrence has the closed form b1*c1^(n-1), which supplies
    # a cheap oracle at the maximum target index.
    maximum_target = 1_000_000_000
    actual = int(run(
        'spoj-seq',
        f'1\n1\n7\n13\n{maximum_target}\n',
    ))
    assert actual == 7 * pow(13, maximum_target - 1, modulus) % modulus


def verify_graph_paths_one() -> None:
    modulus = 1_000_000_007

    for _ in range(220):
        node_count = RNG.randint(2, 6)
        required_edges = RNG.randint(1, 9)
        edges = [
            (RNG.randrange(node_count), RNG.randrange(node_count))
            for _ in range(RNG.randint(1, 18))
        ]

        ways = [0] * node_count
        ways[0] = 1
        for _ in range(required_edges):
            next_ways = [0] * node_count
            for start, finish in edges:
                next_ways[finish] = (next_ways[finish] + ways[start]) % modulus
            ways = next_ways

        input_text = (
            f'{node_count} {len(edges)} {required_edges}\n'
            + ''.join(f'{start + 1} {finish + 1}\n' for start, finish in edges)
        )
        assert int(run('cses-1723', input_text)) == ways[-1]

    # A one-way 100-node cycle exercises the official maximum exponent and
    # matrix dimension. After 999,999,999 moves, node 1 lands on node 100.
    node_count = 100
    edges = [(index, (index + 1) % node_count) for index in range(node_count)]
    input_text = (
        f'{node_count} {node_count} 999999999\n'
        + ''.join(f'{start + 1} {finish + 1}\n' for start, finish in edges)
    )
    assert int(run('cses-1723', input_text)) == 1


def verify_graph_paths_two() -> None:
    infinity = 10**30

    for _ in range(220):
        node_count = RNG.randint(2, 6)
        required_edges = RNG.randint(1, 9)
        edges = [
            (
                RNG.randrange(node_count),
                RNG.randrange(node_count),
                RNG.randint(1, 30),
            )
            for _ in range(RNG.randint(1, 18))
        ]

        distance = [infinity] * node_count
        distance[0] = 0
        for _ in range(required_edges):
            next_distance = [infinity] * node_count
            for start, finish, weight in edges:
                if distance[start] != infinity:
                    next_distance[finish] = min(
                        next_distance[finish], distance[start] + weight
                    )
            distance = next_distance

        expected = -1 if distance[-1] == infinity else distance[-1]
        input_text = (
            f'{node_count} {len(edges)} {required_edges}\n'
            + ''.join(
                f'{start + 1} {finish + 1} {weight}\n'
                for start, finish, weight in edges
            )
        )
        assert int(run('cses-1724', input_text)) == expected

    # The maximum-size cycle has one possible exact-length walk. A weight of
    # one billion also confirms that the total needs signed 64-bit storage.
    node_count = 100
    edges = [(index, (index + 1) % node_count, 1_000_000_000)
             for index in range(node_count)]
    required_edges = 999_999_999
    input_text = (
        f'{node_count} {node_count} {required_edges}\n'
        + ''.join(
            f'{start + 1} {finish + 1} {weight}\n'
            for start, finish, weight in edges
        )
    )
    assert int(run('cses-1724', input_text)) == required_edges * 1_000_000_000


def verify_xor_sequences() -> None:
    modulus = 1_000_000_007

    # Direct step-by-step DP is independent of matrix multiplication and is
    # fast enough to be an oracle on small random instances.
    for _ in range(260):
        value_count = RNG.randint(1, 8)
        length = RNG.randint(1, 10)
        values = [RNG.randrange(1 << 12) for _ in range(value_count)]

        ways = [1] * value_count
        for _ in range(length - 1):
            next_ways = [0] * value_count
            for previous in range(value_count):
                for current in range(value_count):
                    different_bits = bin(values[previous] ^ values[current]).count('1')
                    if different_bits % 3 == 0:
                        next_ways[current] = (
                            next_ways[current] + ways[previous]
                        ) % modulus
            ways = next_ways

        input_text = (
            f'{value_count} {length}\n'
            + ' '.join(map(str, values)) + '\n'
        )
        assert int(run('cf-691E', input_text)) == sum(ways) % modulus

    # All 100 positions contain the same value, so every transition works.
    # The answer is 100^k even though all numeric values are duplicates.
    length = 10**18
    values = [10**18] * 100
    input_text = f'100 {length}\n' + ' '.join(map(str, values)) + '\n'
    assert int(run('cf-691E', input_text)) == pow(100, length, modulus)


def verify_school_excursion() -> None:
    def expected_string(node_count, edges):
        adjacency = [[] for _ in range(node_count)]
        for first, second in edges:
            adjacency[first].append(second)
            adjacency[second].append(first)

        component_sizes = []
        visited = [False] * node_count
        for start in range(node_count):
            if visited[start]:
                continue
            stack = [start]
            visited[start] = True
            size = 0
            while stack:
                node = stack.pop()
                size += 1
                for neighbor in adjacency[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)
            component_sizes.append(size)

        # Literal component subset sums form an independent small oracle.
        possible = {0}
        for size in component_sizes:
            possible |= {total + size for total in list(possible)}
        return ''.join(
            '1' if size in possible else '0'
            for size in range(1, node_count + 1)
        )

    for _ in range(320):
        node_count = RNG.randint(1, 13)
        all_edges = list(combinations(range(node_count), 2))
        edges = [edge for edge in all_edges if RNG.random() < 0.22]
        input_text = (
            f'{node_count} {len(edges)}\n'
            + ''.join(f'{a + 1} {b + 1}\n' for a, b in edges)
        )
        assert run('cses-1706', input_text).strip() == expected_string(
            node_count, edges
        )

    # With no wishes, every positive size through the official maximum is a
    # subset of singleton components. This also stresses binary grouping.
    node_count = 100_000
    assert run('cses-1706', f'{node_count} 0\n').strip() == '1' * node_count


def verify_triangle() -> None:
    def brute(adjacency):
        return sum(
            adjacency[a][b] and adjacency[a][c] and adjacency[b][c]
            for a, b, c in combinations(range(len(adjacency)), 3)
        )

    for _ in range(300):
        vertex_count = RNG.randint(3, 18)
        adjacency = [[False] * vertex_count for _ in range(vertex_count)]
        for first, second in combinations(range(vertex_count), 2):
            if RNG.random() < 0.35:
                adjacency[first][second] = adjacency[second][first] = True

        input_text = str(vertex_count) + '\n' + ''.join(
            ''.join('1' if edge else '0' for edge in row) + '\n'
            for row in adjacency
        )
        assert int(run('ac-triangle', input_text)) == brute(adjacency)

    # A complete graph has C(n, 3) triangles and exercises n=3000, bitset
    # intersections, and the 64-bit answer range.
    vertex_count = 3_000
    rows = [
        '1' * vertex + '0' + '1' * (vertex_count - vertex - 1)
        for vertex in range(vertex_count)
    ]
    input_text = str(vertex_count) + '\n' + '\n'.join(rows) + '\n'
    assert int(run('ac-triangle', input_text)) == comb(vertex_count, 3)


def verify_reachable_nodes() -> None:
    # Random graphs use index order itself as a topological order.  A literal
    # DFS from every start is independent of the bitset DP used by the C++.
    for _ in range(240):
        node_count = RNG.randint(1, 22)
        edges = [
            (start, finish)
            for start in range(node_count)
            for finish in range(start + 1, node_count)
            if RNG.random() < 0.18
        ]

        adjacency = [[] for _ in range(node_count)]
        for start, finish in edges:
            adjacency[start].append(finish)

        expected = []
        for start in range(node_count):
            seen = {start}
            stack = [start]
            while stack:
                node = stack.pop()
                for neighbor in adjacency[node]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append(neighbor)
            expected.append(len(seen))

        input_text = (
            f'{node_count} {len(edges)}\n'
            + ''.join(f'{start + 1} {finish + 1}\n' for start, finish in edges)
        )
        actual = list(map(int, run('cses-2138', input_text).split()))
        assert actual == expected

    # A maximum-size chain makes node i reach every node at or after i.  Extra
    # forward shortcuts raise m to the official maximum without changing that
    # simple expected answer.
    node_count = 50_000
    edges = [(node, node + 1) for node in range(node_count - 1)]
    edges += [(node, node + 2) for node in range(node_count - 2)]
    edges += [(0, 3), (1, 4), (2, 5)]
    assert len(edges) == 100_000
    input_text = (
        f'{node_count} {len(edges)}\n'
        + ''.join(f'{start + 1} {finish + 1}\n' for start, finish in edges)
    )
    actual = list(map(int, run('cses-2138', input_text).split()))
    assert actual == list(range(node_count, 0, -1))


def verify_balancing_network() -> None:
    def final_destinations(wire_count, edges, setting):
        # Compose the deterministic balancers from right to left.  `finish[i]`
        # is the final wire reached by a token currently on wire i.
        finish = list(range(wire_count))
        for (upper, lower), direction in reversed(list(zip(edges, setting))):
            if direction == '^':
                finish[lower] = finish[upper]
            else:
                finish[upper] = finish[lower]
        return finish

    def has_uniforming_setting(wire_count, edges):
        for setting in product('^v', repeat=len(edges)):
            if len(set(final_destinations(wire_count, edges, setting))) == 1:
                return True
        return False

    for _ in range(180):
        wire_count = RNG.randint(2, 7)
        balancer_count = RNG.randint(1, 8)
        edges = []
        for _ in range(balancer_count):
            upper, lower = sorted(RNG.sample(range(wire_count), 2))
            edges.append((upper, lower))

        input_text = (
            f'{wire_count} {balancer_count} 1\n'
            + ''.join(f'{upper + 1} {lower + 1}\n' for upper, lower in edges)
        )
        output = run('ac-BalancingNetwork', input_text).strip()
        exists = has_uniforming_setting(wire_count, edges)

        if output == '-1':
            assert not exists
        else:
            assert exists
            assert len(output) == balancer_count
            assert set(output) <= {'^', 'v'}
            assert len(set(final_destinations(wire_count, edges, output))) == 1

    # A star is uniformed by pointing every balancer toward wire 1.  Repeating
    # the star edges reaches the maximum M while keeping the expected property.
    wire_count = 50_000
    edges = [(0, wire) for wire in range(1, wire_count)]
    edges += [(0, wire) for wire in range(1, wire_count)]
    edges += [(0, 1), (0, 2)]
    assert len(edges) == 100_000
    input_text = (
        f'{wire_count} {len(edges)} 1\n'
        + ''.join(f'{upper + 1} {lower + 1}\n' for upper, lower in edges)
    )
    output = run('ac-BalancingNetwork', input_text).strip()
    assert len(output) == len(edges)
    assert len(set(final_destinations(wire_count, edges, output))) == 1


def verify_tzaph_number_line() -> None:
    def exists_by_literal_dp(maximum_position, target):
        positions = {0}
        for step in range(1, maximum_position + 2):
            distance = 2 * step - 1
            next_positions = {
                position + direction * distance
                for position in positions
                for direction in (-1, 1)
                if 1 <= position + direction * distance <= maximum_position
            }
            if target in next_positions:
                return True
            if not next_positions:
                return False
            positions = next_positions
        return False

    def validate(maximum_position, target, output):
        lines = output.strip().splitlines()
        assert lines
        if lines[0] == 'NO':
            return False
        assert lines[0] == 'YES'
        assert len(lines) == 2 and lines[1]
        assert set(lines[1]) <= {'L', 'R'}

        position = 0
        for step, direction in enumerate(lines[1], start=1):
            distance = 2 * step - 1
            position += distance if direction == 'R' else -distance
            assert 1 <= position <= maximum_position
        assert position == target
        return True

    cases = [(n, target) for n in range(1, 19) for target in range(1, n + 1)]
    cases += [
        (RNG.randint(1, 80), 0)
        for _ in range(260)
    ]
    cases = [
        (n, RNG.randint(1, n) if target == 0 else target)
        for n, target in cases
    ]

    for maximum_position, target in cases:
        output = run(
            'toki-TzaphNumberLine',
            f'{maximum_position} {target}\n',
        )
        reported_possible = validate(maximum_position, target, output)
        assert reported_possible == exists_by_literal_dp(maximum_position, target)

    # Exercise both sides of the implementation boundary and the official
    # maximum.  Output validation checks every intermediate position.
    for maximum_position, target in (
        (1001, 1000),
        (1001, 1001),
        (1_000_000, 999_999),
        (1_000_000, 1_000_000),
    ):
        assert validate(
            maximum_position,
            target,
            run('toki-TzaphNumberLine', f'{maximum_position} {target}\n'),
        )


def verify_vowels() -> None:
    # Eight disjoint three-letter groups cover all 24 letters.  For exactly k
    # hit groups, the multiplicity is C(8,k)*7^k.  Its parity is odd only for
    # k=0 and k=8, so the XOR is 0^2 XOR 8^2 = 64.
    disjoint_words = [
        ''.join(chr(ord('a') + 3 * group + offset) for offset in range(3))
        for group in range(8)
    ]
    input_text = '8\n' + '\n'.join(disjoint_words) + '\n'
    assert int(run('cf-383E', input_text)) == 64

    # One single-letter word for every relevant letter makes the query answer
    # popcount(mask).  C(24,k) is odd exactly for k in {0,8,16,24}, yielding
    # 0^2 XOR 8^2 XOR 16^2 XOR 24^2 = 768.
    singleton_words = [chr(ord('a') + letter) * 3 for letter in range(24)]
    input_text = '24\n' + '\n'.join(singleton_words) + '\n'
    assert int(run('cf-383E', input_text)) == 768


def verify_sos_bit_problem() -> None:
    # A literal pairwise comparison is independent of both SOS transforms.
    values = [RNG.randint(1, 1_000_000) for _ in range(180)]
    expected = [
        (
            sum((x | y) == x for y in values),
            sum((x & y) == x for y in values),
            sum((x & y) != 0 for y in values),
        )
        for x in values
    ]
    input_text = f'{len(values)}\n' + ' '.join(map(str, values)) + '\n'
    actual = [
        tuple(map(int, line.split()))
        for line in run('cses-1654', input_text).splitlines()
    ]
    assert actual == expected

    # Duplicates must remain distinct counts at the official maximum n.
    value_count = 200_000
    input_text = f'{value_count}\n' + ('1000000 ' * value_count) + '\n'
    expected_line = f'{value_count} {value_count} {value_count}'
    lines = run('cses-1654', input_text).splitlines()
    assert len(lines) == value_count
    assert all(line == expected_line for line in lines)


def verify_problem_setting() -> None:
    modulus = 1_000_000_007

    def brute(hard_masks):
        answer = 0
        problem_count = len(hard_masks)
        for length in range(1, problem_count + 1):
            for order in permutations(range(problem_count), length):
                if all(
                    (hard_masks[order[index]] & hard_masks[order[index + 1]])
                    == hard_masks[order[index]]
                    for index in range(length - 1)
                ):
                    answer += 1
        return answer

    # Exhaust every ordered subset for tiny random instances.  Problems remain
    # distinct even when several have the same hard-reviewer mask.
    for _ in range(80):
        problem_count = RNG.randint(1, 7)
        solver_count = RNG.randint(1, 4)
        hard_masks = [
            RNG.randrange(1 << solver_count) for _ in range(problem_count)
        ]
        rows = [
            ''.join(
                'H' if hard_masks[problem] & (1 << solver) else 'E'
                for problem in range(problem_count)
            )
            for solver in range(solver_count)
        ]
        input_text = (
            f'{problem_count} {solver_count}\n' + '\n'.join(rows) + '\n'
        )
        assert int(run('usaco-1309', input_text)) == brute(hard_masks)

    # If all 100,000 problems have the same mask, every ordered nonempty subset
    # is legal.  This exercises N=100,000, M=20, and the full SOS allocation.
    problem_count = 100_000
    solver_count = 20
    ordered = 1
    for amount in range(1, problem_count + 1):
        ordered = (1 + amount * ordered) % modulus
    expected = (ordered - 1) % modulus
    input_text = (
        f'{problem_count} {solver_count}\n'
        + ('E' * problem_count + '\n') * solver_count
    )
    assert int(run('usaco-1309', input_text)) == expected


def verify_deda() -> None:
    infinity = 10**30

    # Compare online answers with a literal scan from the requested lower
    # bound.  Each child is mentioned at most once, matching the statement.
    for _ in range(220):
        child_count = RNG.randint(2, 35)
        station = [infinity] * child_count
        unmentioned = list(range(child_count))
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 120)):
            if unmentioned and RNG.random() < 0.48:
                pick = RNG.randrange(len(unmentioned))
                child = unmentioned.pop(pick)
                stop = RNG.randint(1, 80)
                station[child] = stop
                operations.append(f'M {stop} {child + 1}')
            else:
                limit = RNG.randint(1, 80)
                first_child = RNG.randrange(child_count)
                answer = next(
                    (
                        child + 1
                        for child in range(first_child, child_count)
                        if station[child] <= limit
                    ),
                    -1,
                )
                operations.append(f'D {limit} {first_child + 1}')
                expected.append(answer)

        # The task guarantees at least one grandfather query.
        if not expected:
            operations.append('D 1000000000 1')
            expected.append(-1)

        input_text = (
            f'{child_count} {len(operations)}\n'
            + '\n'.join(operations)
            + '\n'
        )
        actual = list(map(int, run('COCI-18-deda', input_text).split()))
        assert actual == expected

    # Maximum input size: mention N-1 children, then ask about only child N.
    child_count = 200_000
    operations = [
        f'M {1_000_000_000 - child} {child}'
        for child in range(1, child_count)
    ]
    operations.append(f'D 1000000000 {child_count}')
    input_text = (
        f'{child_count} {len(operations)}\n'
        + '\n'.join(operations)
        + '\n'
    )
    assert run('COCI-18-deda', input_text).strip() == '-1'


def verify_culture_code() -> None:
    def nested_order(dolls, mask):
        chosen = [dolls[index] for index in range(len(dolls)) if mask >> index & 1]
        chosen.sort()  # Sort by outer volume; valid nesting forces this order.
        if any(
            chosen[index][0] > chosen[index + 1][1]
            for index in range(len(chosen) - 1)
        ):
            return None
        return chosen

    def brute(dolls):
        best_cost = None
        ways = 0
        full_mask = (1 << len(dolls)) - 1

        for mask in range(1, full_mask + 1):
            chain = nested_order(dolls, mask)
            if chain is None:
                continue

            # A subset is big enough exactly when adding any omitted doll
            # makes nesting impossible.
            maximal = all(
                mask >> index & 1
                or nested_order(dolls, mask | (1 << index)) is None
                for index in range(len(dolls))
            )
            if not maximal:
                continue

            cost = chain[0][1]
            for index in range(1, len(chain)):
                cost += chain[index][1] - chain[index - 1][0]

            if best_cost is None or cost < best_cost:
                best_cost = cost
                ways = 1
            elif cost == best_cost:
                ways += 1

        return ways

    # Exhaustive subset enumeration supplies an implementation-independent
    # oracle for small random instances, including duplicate volume pairs.
    for _ in range(260):
        doll_count = RNG.randint(1, 9)
        dolls = []
        for _ in range(doll_count):
            inner = RNG.randint(1, 15)
            outer = RNG.randint(inner + 1, 20)
            dolls.append((outer, inner))
        input_text = (
            f'{doll_count}\n'
            + ''.join(f'{outer} {inner}\n' for outer, inner in dolls)
        )
        assert int(run('cf-1197E', input_text)) == brute(dolls)

    # No two identical (2,1) dolls can nest.  Every singleton is optimal and
    # maximal, so this also checks duplicate identities at maximum N.
    doll_count = 200_000
    input_text = f'{doll_count}\n' + ('2 1\n' * doll_count)
    assert int(run('cf-1197E', input_text)) == doll_count


def verify_child_and_sequence() -> None:
    # Compare every reported sum with a literal mutable array model.
    for _ in range(220):
        item_count = RNG.randint(1, 35)
        values = [RNG.randint(1, 200) for _ in range(item_count)]
        model = values.copy()
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 140)):
            operation_type = RNG.choices((1, 2, 3), weights=(4, 4, 2))[0]
            if operation_type == 1:
                left = RNG.randrange(item_count)
                right = RNG.randrange(left, item_count)
                operations.append(f'1 {left + 1} {right + 1}')
                expected.append(sum(model[left:right + 1]))
            elif operation_type == 2:
                left = RNG.randrange(item_count)
                right = RNG.randrange(left, item_count)
                modulus = RNG.randint(1, 220)
                operations.append(f'2 {left + 1} {right + 1} {modulus}')
                for index in range(left, right + 1):
                    model[index] %= modulus
            else:
                position = RNG.randrange(item_count)
                value = RNG.randint(1, 1_000_000_000)
                operations.append(f'3 {position + 1} {value}')
                model[position] = value

        if not expected:
            operations.append(f'1 1 {item_count}')
            expected.append(sum(model))

        input_text = (
            f'{item_count} {len(operations)}\n'
            + ' '.join(map(str, values))
            + '\n'
            + '\n'.join(operations)
            + '\n'
        )
        actual = list(map(int, run('cf-438D', input_text).split()))
        assert actual == expected

    # Exercise both official maxima and a 64-bit initial sum.  The first
    # modulo changes every leaf to zero; all later identical updates prune.
    item_count = 100_000
    operation_count = 100_000
    input_text = (
        f'{item_count} {operation_count}\n'
        + ('1000000000 ' * item_count)
        + '\n'
        + f'1 1 {item_count}\n'
        + f'2 1 {item_count} 1000000000\n'
        + (f'2 1 {item_count} 1000000000\n' * (operation_count - 3))
        + f'1 1 {item_count}\n'
    )
    assert run('cf-438D', input_text).split() == ['100000000000000', '0']


def verify_and_or_max() -> None:
    # A literal array is an independent oracle for arbitrary mixed updates.
    for _ in range(260):
        item_count = RNG.randint(1, 40)
        values = [RNG.randrange(1 << 20) for _ in range(item_count)]
        model = values.copy()
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 150)):
            operation_type = RNG.choices((1, 2, 3), weights=(4, 4, 3))[0]
            left = RNG.randrange(item_count)
            right = RNG.randrange(left, item_count)
            if operation_type == 1:
                mask = RNG.randrange(1 << 20)
                operations.append(f'1 {left + 1} {right + 1} {mask}')
                for index in range(left, right + 1):
                    model[index] &= mask
            elif operation_type == 2:
                mask = RNG.randrange(1 << 20)
                operations.append(f'2 {left + 1} {right + 1} {mask}')
                for index in range(left, right + 1):
                    model[index] |= mask
            else:
                operations.append(f'3 {left + 1} {right + 1}')
                expected.append(max(model[left:right + 1]))

        if not expected:
            operations.append(f'3 1 {item_count}')
            expected.append(max(model))

        input_text = (
            f'{item_count} {len(operations)}\n'
            + ' '.join(map(str, values))
            + '\n'
            + '\n'.join(operations)
            + '\n'
        )
        actual = list(map(int, run('csa-AndOrMax', input_text).split()))
        assert actual == expected

    # Exercise the official-scale shape with alternating bits. Whole-range
    # masks become cheap once their affected bits are uniform.
    item_count = 100_000
    operation_count = 100_000
    values = ['349525' if index % 2 == 0 else '699050'
              for index in range(item_count)]
    updates = []
    for operation in range(operation_count - 2):
        if operation % 2 == 0:
            updates.append('1 1 100000 1048574')
        else:
            updates.append('2 1 100000 1')
    input_text = (
        f'{item_count} {operation_count}\n'
        + ' '.join(values)
        + '\n3 1 100000\n'
        + '\n'.join(updates)
        + '\n3 1 100000\n'
    )
    assert run('csa-AndOrMax', input_text).split() == ['699050', '699051']


def verify_range_queries_and_copies() -> None:
    for _ in range(240):
        item_count = RNG.randint(1, 24)
        initial = [RNG.randint(-40, 40) for _ in range(item_count)]
        versions = [None, initial.copy()]
        operations = []
        expected = []

        for _ in range(RNG.randint(1, 130)):
            operation_type = RNG.choices((1, 2, 3), weights=(4, 4, 3))[0]
            version = RNG.randint(1, len(versions) - 1)
            if operation_type == 1:
                position = RNG.randrange(item_count)
                value = RNG.randint(-1_000_000_000, 1_000_000_000)
                operations.append(f'1 {version} {position + 1} {value}')
                versions[version][position] = value
            elif operation_type == 2:
                left = RNG.randrange(item_count)
                right = RNG.randrange(left, item_count)
                operations.append(f'2 {version} {left + 1} {right + 1}')
                expected.append(sum(versions[version][left:right + 1]))
            else:
                operations.append(f'3 {version}')
                versions.append(versions[version].copy())

        if not expected:
            operations.append(f'2 1 1 {item_count}')
            expected.append(sum(versions[1]))

        input_text = (
            f'{item_count} {len(operations)}\n'
            + ' '.join(map(str, initial))
            + '\n'
            + '\n'.join(operations)
            + '\n'
        )
        actual = list(map(int, run('cses-1737', input_text).split()))
        assert actual == expected

    # Maximum N checks the linear build and 64-bit sum. Maximum Q on a
    # one-element tree checks version/root bookkeeping without huge fixtures.
    item_count = 200_000
    input_text = (
        f'{item_count} 2\n'
        + ('1000000000 ' * item_count)
        + '\n3 1\n2 2 1 200000\n'
    )
    assert run('cses-1737', input_text).strip() == '200000000000000'

    query_count = 200_000
    operations = ['1 1 1 7'] * (query_count - 1) + ['2 1 1 1']
    input_text = f'1 {query_count}\n0\n' + '\n'.join(operations) + '\n'
    assert run('cses-1737', input_text).strip() == '7'


def verify_closest_equals() -> None:
    def brute(values, left, right):
        answer = None
        for first in range(left, right + 1):
            for second in range(first + 1, right + 1):
                if values[first] == values[second]:
                    distance = second - first
                    answer = distance if answer is None else min(answer, distance)
        return -1 if answer is None else answer

    for _ in range(260):
        item_count = RNG.randint(1, 55)
        query_count = RNG.randint(1, 120)
        values = [RNG.randint(-12, 12) for _ in range(item_count)]
        queries = []
        expected = []
        for _ in range(query_count):
            left = RNG.randrange(item_count)
            right = RNG.randrange(left, item_count)
            queries.append((left, right))
            expected.append(brute(values, left, right))

        input_text = (
            f'{item_count} {query_count}\n'
            + ' '.join(map(str, values))
            + '\n'
            + ''.join(f'{left + 1} {right + 1}\n' for left, right in queries)
        )
        actual = list(map(int, run('cf-522D', input_text).split()))
        assert actual == expected

    # Maximum N forces the worst-case number of persistent point insertions.
    item_count = 500_000
    input_text = (
        f'{item_count} 3\n'
        + ('7 ' * item_count)
        + '\n1 500000\n250000 500000\n500000 500000\n'
    )
    assert run('cf-522D', input_text).split() == ['1', '1', '-1']


def verify_count_on_a_tree() -> None:
    # Compare kth path weights with a literal parent/depth walk on small random
    # trees.  This oracle does not use persistence or binary lifting.
    for _ in range(120):
        n = RNG.randint(1, 35)
        q = RNG.randint(1, 70)
        weights = [0] + [RNG.randint(-25, 25) for _ in range(n)]
        parent = [0] * (n + 1)
        depth = [0] * (n + 1)
        edges = []
        for node in range(2, n + 1):
            parent[node] = RNG.randint(1, node - 1)
            depth[node] = depth[parent[node]] + 1
            edges.append((parent[node], node))

        queries = []
        expected = []
        for _ in range(q):
            first = RNG.randint(1, n)
            second = RNG.randint(1, n)
            a, b = first, second
            path_weights = []
            right_half = []
            while depth[a] > depth[b]:
                path_weights.append(weights[a])
                a = parent[a]
            while depth[b] > depth[a]:
                right_half.append(weights[b])
                b = parent[b]
            while a != b:
                path_weights.append(weights[a])
                right_half.append(weights[b])
                a = parent[a]
                b = parent[b]
            path_weights.append(weights[a])
            path_weights.extend(reversed(right_half))
            kth = RNG.randint(1, len(path_weights))
            queries.append((first, second, kth))
            expected.append(sorted(path_weights)[kth - 1])

        input_text = (
            f"{n} {q}\n"
            + " ".join(map(str, weights[1:]))
            + "\n"
            + "".join(f"{a} {b}\n" for a, b in edges)
            + "".join(f"{a} {b} {k}\n" for a, b, k in queries)
        )
        actual = list(map(int, run("spoj-cot", input_text).split()))
        assert actual == expected

    # Official maximum N on the deepest possible tree checks iterative DFS,
    # all binary-lifting levels, 100000 distinct values, and endpoint LCAs.
    n = 100_000
    input_text = (
        f"{n} 4\n"
        + " ".join(map(str, range(n, 0, -1)))
        + "\n"
        + "".join(f"{node - 1} {node}\n" for node in range(2, n + 1))
        + f"1 {n} 1\n1 {n} 50000\n1 {n} {n}\n{n} {n} 1\n"
    )
    assert run("spoj-cot", input_text).split() == ["1", "50000", "100000", "1"]


def verify_cut_and_paste() -> None:
    for _ in range(180):
        n = RNG.randint(1, 60)
        m = RNG.randint(1, 100)
        model = [RNG.choice("ABCDE") for _ in range(n)]
        original = "".join(model)
        operations = []
        for _ in range(m):
            left = RNG.randint(0, n - 1)
            right = RNG.randint(left, n - 1)
            operations.append((left + 1, right + 1))
            middle = model[left:right + 1]
            model = model[:left] + model[right + 1:] + middle

        input_text = (
            f"{n} {m}\n{original}\n"
            + "".join(f"{left} {right}\n" for left, right in operations)
        )
        assert run("cses-2072", input_text).strip() == "".join(model)

    # Both CSES limits at once.  Repeatedly moving the whole string is a no-op,
    # but still forces every requested split/merge at full treap size.
    n = 200_000
    m = 200_000
    text = ("ABCDE" * (n // 5 + 1))[:n]
    input_text = f"{n} {m}\n{text}\n" + (f"1 {n}\n" * m)
    assert run("cses-2072", input_text).strip() == text


def verify_dynamic_sequence_affine_sum() -> None:
    modulo = 998244353
    for _ in range(120):
        initial_size = RNG.randint(1, 30)
        model = [RNG.randrange(modulo) for _ in range(initial_size)]
        initial = model.copy()
        operations = []
        expected = []

        for _ in range(RNG.randint(50, 140)):
            choices = [0, 2, 3, 4] + ([1] if model else [])
            operation = RNG.choice(choices)
            if operation == 0:
                index = RNG.randint(0, len(model))
                value = RNG.randrange(modulo)
                operations.append(f"0 {index} {value}")
                model.insert(index, value)
            elif operation == 1:
                index = RNG.randrange(len(model))
                operations.append(f"1 {index}")
                model.pop(index)
            else:
                # If deletion emptied the sequence, insert before attempting a
                # range operation because Library Checker requires l < r.
                if not model:
                    value = RNG.randrange(modulo)
                    operations.append(f"0 0 {value}")
                    model.append(value)
                    continue
                left = RNG.randrange(len(model))
                right = RNG.randint(left + 1, len(model))
                if operation == 2:
                    operations.append(f"2 {left} {right}")
                    model[left:right] = reversed(model[left:right])
                elif operation == 3:
                    multiply = RNG.randrange(modulo)
                    add = RNG.randrange(modulo)
                    operations.append(
                        f"3 {left} {right} {multiply} {add}"
                    )
                    model[left:right] = [
                        (multiply * value + add) % modulo
                        for value in model[left:right]
                    ]
                else:
                    operations.append(f"4 {left} {right}")
                    expected.append(sum(model[left:right]) % modulo)

        input_text = (
            f"{initial_size} {len(operations)}\n"
            + " ".join(map(str, initial))
            + "\n"
            + "\n".join(operations)
            + "\n"
        )
        actual = list(map(int, run(
            "ys-DynamicSequenceRangeAffineRangeSum", input_text
        ).split()))
        assert actual == expected

    # Maximum initial sequence length verifies construction and 64-bit modular
    # sum arithmetic without producing a huge output file.
    n = 500_000
    input_text = f"{n} 1\n" + ("998244352 " * n) + f"\n4 0 {n}\n"
    expected = (-n) % modulo
    assert int(run("ys-DynamicSequenceRangeAffineRangeSum", input_text)) == expected

    # Maximum query count verifies lazy-function composition.  Starting from
    # zero, Q-1 additions of one make the final single value Q-1.
    q = 500_000
    input_text = (
        f"1 {q}\n0\n"
        + ("3 0 1 1 1\n" * (q - 1))
        + "4 0 1\n"
    )
    assert int(run("ys-DynamicSequenceRangeAffineRangeSum", input_text)) == q - 1


def verify_substring_reversals() -> None:
    # Compare the treap with literal Python slicing on many short histories.
    for _ in range(180):
        n = RNG.randint(1, 70)
        m = RNG.randint(1, 130)
        original = [RNG.choice("ABCDE") for _ in range(n)]
        model = original.copy()
        operations = []
        for _ in range(m):
            left = RNG.randrange(n)
            right = RNG.randint(left, n - 1)
            operations.append((left + 1, right + 1))
            model[left:right + 1] = reversed(model[left:right + 1])

        input_text = (
            f"{n} {m}\n"
            + "".join(original)
            + "\n"
            + "".join(f"{left} {right}\n" for left, right in operations)
        )
        assert run("cses-2073", input_text).strip() == "".join(model)

    # Both official limits.  Reversing the full string an even number of times
    # returns the original, while still exercising all 200000 lazy operations.
    n = 200_000
    m = 200_000
    text = ("ABCDE" * (n // 5 + 1))[:n]
    input_text = f"{n} {m}\n{text}\n" + (f"1 {n}\n" * m)
    assert run("cses-2073", input_text).strip() == text


def verify_reversals_and_sums() -> None:
    # Direct-list reversal and sum form an implementation-independent oracle.
    for _ in range(160):
        n = RNG.randint(1, 65)
        m = RNG.randint(1, 130)
        original = [RNG.randint(0, 10**9) for _ in range(n)]
        model = original.copy()
        operations = []
        expected = []
        for _ in range(m):
            operation = RNG.randint(1, 2)
            left = RNG.randrange(n)
            right = RNG.randint(left, n - 1)
            operations.append((operation, left + 1, right + 1))
            if operation == 1:
                model[left:right + 1] = reversed(model[left:right + 1])
            else:
                expected.append(sum(model[left:right + 1]))

        input_text = (
            f"{n} {m}\n"
            + " ".join(map(str, original))
            + "\n"
            + "".join(
                f"{operation} {left} {right}\n"
                for operation, left, right in operations
            )
        )
        actual = list(map(int, run("cses-2074", input_text).split()))
        assert actual == expected

    # Simultaneous maximum N and M, plus a 2e14 total that requires 64 bits.
    # An odd number of full-array reversals changes order but not the sum.
    n = 200_000
    m = 100_000
    input_text = (
        f"{n} {m}\n"
        + ("1000000000 " * n)
        + "\n"
        + (f"1 1 {n}\n" * (m - 1))
        + f"2 1 {n}\n"
    )
    assert run("cses-2074", input_text).strip() == str(n * 10**9)


def verify_feast() -> None:
    # Exhaustively choose eaten positions.  The number of runs of selected
    # positions is the minimum number of nonempty segments needed by that mask.
    for _ in range(260):
        n = RNG.randint(1, 12)
        k = RNG.randint(1, n)
        values = [RNG.randint(-15, 15) for _ in range(n)]

        expected = 0
        for mask in range(1 << n):
            runs = 0
            selected_sum = 0
            previous_selected = False
            for index, value in enumerate(values):
                selected = bool(mask & (1 << index))
                if selected:
                    selected_sum += value
                    if not previous_selected:
                        runs += 1
                previous_selected = selected
            if runs <= k:
                expected = max(expected, selected_sum)

        input_text = f"{n} {k}\n" + " ".join(map(str, values)) + "\n"
        actual = int(run("noisg-19-feast", input_text))
        assert actual == expected

    # The three official examples cover one segment, two separated segments,
    # and an optimum consisting entirely of empty assignments.
    official = [
        ("6 1\n1 -2 3 -1 5 -6\n", 7),
        ("6 2\n1 2 3 -10 5 6\n", 17),
        ("6 4\n-1 -2 -1 0 -5 -1\n", 0),
    ]
    for input_text, expected in official:
        assert int(run("noisg-19-feast", input_text)) == expected

    # Maximum N and a 1.5e14 answer exercise runtime and 64-bit arithmetic.
    n = 300_000
    k = n // 2
    values = " ".join(
        "1000000000" if index % 2 == 0 else "-1000000000"
        for index in range(n)
    )
    input_text = f"{n} {k}\n{values}\n"
    assert int(run("noisg-19-feast", input_text)) == k * 10**9


def verify_tall_barn() -> None:
    def exact_optimum(work: list[int], cow_count: int) -> Fraction:
        best = None

        # Enumerate every positive composition of cow_count into len(work)
        # parts.  Tiny randomized limits keep this independent oracle cheap.
        def search(index: int, remaining: int, total: Fraction) -> None:
            nonlocal best
            floors_left = len(work) - index
            if floors_left == 1:
                candidate = total + Fraction(work[index], remaining)
                if best is None or candidate < best:
                    best = candidate
                return

            maximum_here = remaining - (floors_left - 1)
            for assigned in range(1, maximum_here + 1):
                search(
                    index + 1,
                    remaining - assigned,
                    total + Fraction(work[index], assigned),
                )

        search(0, cow_count, Fraction(0, 1))
        assert best is not None
        return best

    def round_positive(value: Fraction) -> int:
        # floor(value + 1/2), matching llround for positive values.
        return (2 * value.numerator + value.denominator) // (
            2 * value.denominator
        )

    checked = 0
    while checked < 220:
        n = RNG.randint(1, 5)
        k = RNG.randint(n, n + 8)
        work = [RNG.randint(1, 35) for _ in range(n)]
        optimum = exact_optimum(work, k)

        # Official data guarantees a gap greater than 0.1 from every
        # half-integer.  Skip random cases outside that promise so floating
        # behavior at an explicitly excluded exact tie is not prescribed.
        fractional_part = Fraction(
            optimum.numerator % optimum.denominator,
            optimum.denominator,
        )
        distance_to_half = abs(fractional_part - Fraction(1, 2))
        if distance_to_half <= Fraction(1, 10):
            continue

        expected = round_positive(optimum)
        input_text = f"{n} {k}\n" + "\n".join(map(str, work)) + "\n"
        actual = int(run("usaco-697", input_text))
        assert actual == expected, (work, k, expected, actual)
        checked += 1

    assert int(run("usaco-697", "2 5\n10\n4\n")) == 5
    assert int(run("usaco-697", "1 1000000000000\n1000000000000\n")) == 1

    # Maximum N and K with an exactly even allocation.  Every floor receives
    # ten million cows, so each contributes 100,000 units of time.
    n = 100_000
    k = 10**12
    input_text = f"{n} {k}\n" + ("1000000000000\n" * n)
    assert int(run("usaco-697", input_text)) == 10_000_000_000


def verify_increasing_array_two() -> None:
    def exact_cost(values: list[int]) -> int:
        # An L1 isotonic-regression optimum can be chosen from the observed
        # values.  This small DP tries each such final height explicitly.
        candidates = sorted(set(values))
        previous = [abs(values[0] - height) for height in candidates]
        for value in values[1:]:
            current = []
            best_prefix = 10**30
            for index, height in enumerate(candidates):
                best_prefix = min(best_prefix, previous[index])
                current.append(best_prefix + abs(value - height))
            previous = current
        return min(previous)

    for _ in range(400):
        n = RNG.randint(1, 10)
        values = [RNG.randint(1, 12) for _ in range(n)]
        input_text = f"{n}\n" + " ".join(map(str, values)) + "\n"
        actual = int(run("cses-2132", input_text))
        assert actual == exact_cost(values), (values, actual)

    assert int(run("cses-2132", "5\n3 8 5 6 5\n")) == 4
    assert int(run("cses-2132", "4\n1 2 2 9\n")) == 0

    # A descending permutation has an optimal constant median.  For even n,
    # the sum of distances to either middle value is n^2/4.
    n = 200_000
    values = " ".join(map(str, range(n, 0, -1)))
    assert int(run("cses-2132", f"{n}\n{values}\n")) == n * n // 4


def verify_buy_low_sell_high() -> None:
    def exact_profit(prices: list[int]) -> int:
        # dp[shares] is the maximum cash after the processed days.  This is
        # independent of the heap proof and enforces one action per day.
        negative_infinity = -(10**30)
        dp = [0]
        for price in prices:
            next_dp = [negative_infinity] * (len(dp) + 1)
            for shares, cash in enumerate(dp):
                next_dp[shares] = max(next_dp[shares], cash)  # do nothing
                next_dp[shares + 1] = max(next_dp[shares + 1], cash - price)
                if shares > 0:
                    next_dp[shares - 1] = max(
                        next_dp[shares - 1], cash + price
                    )
            dp = next_dp
        return dp[0]

    for _ in range(400):
        n = RNG.randint(2, 12)
        prices = [RNG.randint(1, 20) for _ in range(n)]
        input_text = f"{n}\n" + " ".join(map(str, prices)) + "\n"
        actual = int(run("cf-866D", input_text))
        assert actual == exact_profit(prices), (prices, actual)

    first_sample = "9\n10 5 4 7 9 12 6 2 10\n"
    second_sample = (
        "20\n3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4\n"
    )
    assert int(run("cf-866D", first_sample)) == 20
    assert int(run("cf-866D", second_sample)) == 41
    assert int(run("cf-866D", "4\n9 7 4 1\n")) == 0

    # With strictly increasing prices, buy on the first half of the days and
    # sell on the last half.  This also verifies a profit above 32-bit range.
    n = 300_000
    prices = " ".join(map(str, range(1, n + 1)))
    half = n // 2
    assert int(run("cf-866D", f"{n}\n{prices}\n")) == half * (n - half)


def verify_shortest_path_three() -> None:
    infinity = 10**18

    def oracle(node_count, edges, source):
        # Floyd-Warshall is intentionally different from the submitted
        # Bellman-Ford plus BFS algorithm.  Negative diagonal entries identify
        # every cycle gateway that can make a source-target answer unbounded.
        distance = [[infinity] * node_count for _ in range(node_count)]
        for node in range(node_count):
            distance[node][node] = 0
        for first, second, weight in edges:
            distance[first][second] = min(distance[first][second], weight)
        for middle in range(node_count):
            for first in range(node_count):
                if distance[first][middle] == infinity:
                    continue
                for second in range(node_count):
                    if distance[middle][second] != infinity:
                        distance[first][second] = min(
                            distance[first][second],
                            distance[first][middle] + distance[middle][second],
                        )

        answers = []
        for target in range(node_count):
            is_unbounded = any(
                distance[source][gateway] != infinity
                and distance[gateway][gateway] < 0
                and distance[gateway][target] != infinity
                for gateway in range(node_count)
            )
            if is_unbounded:
                answers.append("-Infinity")
            elif distance[source][target] == infinity:
                answers.append("Impossible")
            else:
                answers.append(str(distance[source][target]))
        return answers

    for _ in range(220):
        node_count = RNG.randint(1, 8)
        edge_count = RNG.randint(0, 24)
        edges = [
            (
                RNG.randrange(node_count),
                RNG.randrange(node_count),
                RNG.randint(-7, 9),
            )
            for _ in range(edge_count)
        ]
        source = RNG.randrange(node_count)
        input_text = (
            f"{node_count} {edge_count} {node_count} {source}\n"
            + "".join(f"{a} {b} {w}\n" for a, b, w in edges)
            + "".join(f"{target}\n" for target in range(node_count))
            + "0 0 0 0\n"
        )
        actual = run("kattis-shortestpath3", input_text).strip().splitlines()
        assert actual == oracle(node_count, edges, source), (edges, source, actual)

    # Exercise all maximum input dimensions.  Reversed chain-edge order forces
    # distance information to advance only one step per Bellman-Ford pass.
    node_count = 1000
    edges = [(node, node + 1, 1) for node in range(node_count - 2, -1, -1)]
    edges.extend((0, 0, 1) for _ in range(5000 - len(edges)))
    input_text = (
        f"{node_count} {len(edges)} 1 0\n"
        + "".join(f"{a} {b} {w}\n" for a, b, w in edges)
        + f"{node_count - 1}\n0 0 0 0\n"
    )
    assert run("kattis-shortestpath3", input_text).strip() == str(node_count - 1)


def verify_cycle_finding() -> None:
    infinity = 10**18

    def has_negative_cycle(node_count, edges):
        distance = [[infinity] * node_count for _ in range(node_count)]
        for node in range(node_count):
            distance[node][node] = 0
        for first, second, weight in edges:
            first -= 1
            second -= 1
            distance[first][second] = min(distance[first][second], weight)
        for middle in range(node_count):
            for first in range(node_count):
                if distance[first][middle] == infinity:
                    continue
                for second in range(node_count):
                    if distance[middle][second] != infinity:
                        distance[first][second] = min(
                            distance[first][second],
                            distance[first][middle] + distance[middle][second],
                        )
        return any(distance[node][node] < 0 for node in range(node_count))

    def check_case(node_count, edges):
        input_text = (
            f"{node_count} {len(edges)}\n"
            + "".join(f"{a} {b} {w}\n" for a, b, w in edges)
        )
        tokens = run("cses-1197", input_text).split()
        exists = has_negative_cycle(node_count, edges)
        assert tokens and tokens[0] in ("YES", "NO")
        if tokens[0] == "NO":
            assert not exists, edges
            return

        assert exists, edges
        cycle = list(map(int, tokens[1:]))
        assert len(cycle) >= 2 and cycle[0] == cycle[-1]
        assert all(1 <= node <= node_count for node in cycle)

        # The output lists vertices rather than edge IDs.  With parallel edges,
        # choosing the lightest edge for each printed step can only make the
        # reconstructed cycle no heavier than the exact parent edges used.
        lightest = {}
        for first, second, weight in edges:
            key = (first, second)
            lightest[key] = min(lightest.get(key, infinity), weight)
        assert all((a, b) in lightest for a, b in zip(cycle, cycle[1:]))
        assert sum(lightest[a, b] for a, b in zip(cycle, cycle[1:])) < 0

    check_case(1, [(1, 1, -1)])
    check_case(4, [(3, 4, -5), (4, 3, 2)])
    check_case(3, [(1, 2, -3), (2, 3, 4), (3, 1, 0)])
    for _ in range(260):
        node_count = RNG.randint(1, 8)
        edges = [
            (
                RNG.randint(1, node_count),
                RNG.randint(1, node_count),
                RNG.randint(-8, 10),
            )
            for _ in range(RNG.randint(0, 25))
        ]
        check_case(node_count, edges)

    # Maximum n and m in an acyclic graph.  Large negative weights verify that
    # finite predecessor values use 64-bit arithmetic without inventing a cycle.
    node_count = 2500
    edges = []
    for first in range(1, node_count + 1):
        for second in range(first + 1, node_count + 1):
            edges.append((first, second, -1_000_000_000))
            if len(edges) == 5000:
                break
        if len(edges) == 5000:
            break
    input_text = (
        f"{node_count} {len(edges)}\n"
        + "".join(f"{a} {b} {w}\n" for a, b, w in edges)
    )
    assert run("cses-1197", input_text) == "NO\n"


def verify_all_pairs_path() -> None:
    infinity = 10**18

    def oracle(node_count, edges):
        adjacency = [[] for _ in range(node_count)]
        for first, second, weight in edges:
            adjacency[first].append(second)

        answers = []
        for source in range(node_count):
            # This per-source Bellman-Ford plus reachability flood is independent
            # of the submitted Floyd-Warshall matrix recurrence.
            distance = [infinity] * node_count
            distance[source] = 0
            for _ in range(node_count - 1):
                changed = False
                for first, second, weight in edges:
                    if (
                        distance[first] != infinity
                        and distance[first] + weight < distance[second]
                    ):
                        distance[second] = distance[first] + weight
                        changed = True
                if not changed:
                    break

            negative = [False] * node_count
            queue = deque()
            for first, second, weight in edges:
                if (
                    distance[first] != infinity
                    and distance[first] + weight < distance[second]
                ):
                    queue.append(second)
            while queue:
                node = queue.popleft()
                if negative[node]:
                    continue
                negative[node] = True
                queue.extend(adjacency[node])

            row = []
            for target in range(node_count):
                if negative[target]:
                    row.append("-Infinity")
                elif distance[target] == infinity:
                    row.append("Impossible")
                else:
                    row.append(str(distance[target]))
            answers.append(row)
        return answers

    cases = []
    for _ in range(110):
        node_count = RNG.randint(1, 8)
        edges = [
            (
                RNG.randrange(node_count),
                RNG.randrange(node_count),
                RNG.randint(-7, 9),
            )
            for _ in range(RNG.randint(0, 24))
        ]
        cases.append((node_count, edges))

    input_parts = []
    expected_parts = []
    for node_count, edges in cases:
        query_count = node_count * node_count
        input_parts.append(f"{node_count} {len(edges)} {query_count}\n")
        input_parts.extend(f"{a} {b} {w}\n" for a, b, w in edges)
        table = oracle(node_count, edges)
        for first in range(node_count):
            for second in range(node_count):
                input_parts.append(f"{first} {second}\n")
                expected_parts.append(table[first][second] + "\n")
        expected_parts.append("\n")
    input_parts.append("0 0 0\n")
    assert run("kattis-allpairspath", "".join(input_parts)) == "".join(expected_parts)

    # Maximum vertex and edge counts, with many harmless parallel self-loops.
    node_count = 150
    edges = [(node, node + 1, 1) for node in range(node_count - 1)]
    edges.extend((0, 0, 1) for _ in range(5000 - len(edges)))
    input_text = (
        f"{node_count} {len(edges)} 1\n"
        + "".join(f"{a} {b} {w}\n" for a, b, w in edges)
        + f"0 {node_count - 1}\n0 0 0\n"
    )
    assert run("kattis-allpairspath", input_text).strip() == str(node_count - 1)


def verify_de_bruijn_sequence() -> None:
    for substring_length in range(1, 16):
        sequence = run("cses-1692", f"{substring_length}\n").strip()
        expected_window_count = 1 << substring_length

        # A minimum string containing K length-n windows has K+n-1 symbols.
        assert len(sequence) == expected_window_count + substring_length - 1
        assert set(sequence) <= {"0", "1"}

        windows = {
            sequence[start : start + substring_length]
            for start in range(expected_window_count)
        }
        assert len(windows) == expected_window_count


def verify_mail_delivery() -> None:
    def route_exists(node_count, edges):
        degree = [0] * (node_count + 1)
        adjacency = [[] for _ in range(node_count + 1)]
        for first, second in edges:
            degree[first] += 1
            degree[second] += 1
            adjacency[first].append(second)
            adjacency[second].append(first)
        if any(value % 2 for value in degree):
            return False

        reached = {1}
        queue = deque([1])
        while queue:
            node = queue.popleft()
            for neighbor in adjacency[node]:
                if neighbor not in reached:
                    reached.add(neighbor)
                    queue.append(neighbor)
        return all(degree[node] == 0 or node in reached for node in range(1, node_count + 1))

    def check_case(node_count, edges):
        input_text = (
            f"{node_count} {len(edges)}\n"
            + "".join(f"{first} {second}\n" for first, second in edges)
        )
        tokens = run("cses-1691", input_text).split()
        exists = route_exists(node_count, edges)
        if tokens == ["IMPOSSIBLE"]:
            assert not exists, edges
            return

        assert exists, edges
        route = list(map(int, tokens))
        assert len(route) == len(edges) + 1
        assert route[0] == route[-1] == 1
        actual_edges = Counter(
            tuple(sorted((first, second)))
            for first, second in zip(route, route[1:])
        )
        expected_edges = Counter(tuple(sorted(edge)) for edge in edges)
        assert actual_edges == expected_edges

    check_case(3, [(1, 2), (2, 3), (3, 1)])
    check_case(6, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4)])
    check_case(3, [(1, 2), (2, 3)])

    for _ in range(220):
        node_count = RNG.randint(2, 8)
        possible_edges = list(combinations(range(1, node_count + 1), 2))
        edges = [edge for edge in possible_edges if RNG.random() < 0.32]
        if not edges:
            edges = [RNG.choice(possible_edges)]
        check_case(node_count, edges)

    # Maximum constraints: two circulant rings give every vertex degree four.
    node_count = 100_000
    edges = []
    for offset in (1, 2):
        edges.extend(
            (node, (node - 1 + offset) % node_count + 1)
            for node in range(1, node_count + 1)
        )
    check_case(node_count, edges)


def verify_teleporters_path() -> None:
    def brute_exists(node_count, edges):
        all_used = (1 << len(edges)) - 1

        @lru_cache(maxsize=None)
        def search(level, used_mask):
            if used_mask == all_used:
                return level == node_count
            for edge_index, (first, second) in enumerate(edges):
                if first == level and not used_mask & (1 << edge_index):
                    if search(second, used_mask | (1 << edge_index)):
                        return True
            return False

        return search(1, 0)

    def check_case(node_count, edges, expected_exists=None):
        input_text = (
            f"{node_count} {len(edges)}\n"
            + "".join(f"{first} {second}\n" for first, second in edges)
        )
        tokens = run("cses-1693", input_text).split()
        exists = brute_exists(node_count, edges) if expected_exists is None else expected_exists
        if tokens == ["IMPOSSIBLE"]:
            assert not exists, edges
            return

        assert exists, edges
        route = list(map(int, tokens))
        assert len(route) == len(edges) + 1
        assert route[0] == 1 and route[-1] == node_count
        assert Counter(zip(route, route[1:])) == Counter(edges)

    check_case(4, [(1, 2), (2, 3), (3, 4)])
    check_case(4, [(1, 2), (2, 3), (3, 2), (2, 4)])
    check_case(6, [(1, 2), (2, 6), (3, 4), (4, 3)])

    for _ in range(220):
        node_count = RNG.randint(2, 6)
        possible_edges = list(product(range(1, node_count + 1), repeat=2))
        edge_count = RNG.randint(1, min(8, len(possible_edges)))
        edges = RNG.sample(possible_edges, edge_count)
        check_case(node_count, edges)

    # Maximum constraints: a 1-to-n path plus balanced two-edge detours and a
    # self-loop.  All ordered pairs are distinct and the total is 200,000.
    node_count = 100_000
    edges = [(node, node + 1) for node in range(1, node_count)]
    edges.extend((node, node + 2) for node in range(1, 50_001))
    edges.extend((node + 2, node) for node in range(1, 50_001))
    edges.append((1, 1))
    assert len(edges) == 200_000
    check_case(node_count, edges, expected_exists=True)


def verify_postmen() -> None:
    def check_case(node_count, edges):
        input_text = (
            f"{node_count} {len(edges)}\n"
            + "".join(f"{first} {second}\n" for first, second in edges)
        )
        lines = [line for line in run("baltic-14-postmen", input_text).splitlines() if line]
        assert lines

        covered_edges = Counter()
        for line in lines:
            cycle = list(map(int, line.split()))
            # The graph is simple, so a legal cycle has at least three distinct
            # junctions.  Its start is implicit after the final printed vertex.
            assert len(cycle) >= 3
            assert len(cycle) == len(set(cycle))
            assert all(1 <= junction <= node_count for junction in cycle)
            closed_cycle = cycle + [cycle[0]]
            covered_edges.update(
                tuple(sorted((first, second)))
                for first, second in zip(closed_cycle, closed_cycle[1:])
            )

        expected_edges = Counter(tuple(sorted(edge)) for edge in edges)
        assert covered_edges == expected_edges

    check_case(3, [(1, 2), (2, 3), (3, 1)])
    check_case(
        5,
        [(1, 2), (2, 3), (3, 1), (1, 4), (4, 5), (5, 1)],
    )
    check_case(
        6,
        [
            (1, 2), (2, 3), (3, 1),
            (1, 4), (4, 5), (5, 1),
            (2, 5), (5, 6), (6, 2),
        ],
    )

    # Start with a random Hamiltonian cycle, then add edge-disjoint random
    # cycles.  Every addition contributes degree two at its chosen vertices,
    # so the resulting connected simple graph always satisfies the promise.
    for _ in range(220):
        node_count = RNG.randint(3, 9)
        order = list(range(1, node_count + 1))
        RNG.shuffle(order)
        edges = []
        used_edges = set()

        def add_cycle(cycle):
            candidate = [
                tuple(sorted((cycle[index], cycle[(index + 1) % len(cycle)])))
                for index in range(len(cycle))
            ]
            if len(set(candidate)) != len(candidate):
                return False
            if any(edge in used_edges for edge in candidate):
                return False
            used_edges.update(candidate)
            edges.extend(candidate)
            return True

        assert add_cycle(order)
        for _ in range(20):
            cycle_length = RNG.randint(3, node_count)
            candidate = RNG.sample(range(1, node_count + 1), cycle_length)
            add_cycle(candidate)
        RNG.shuffle(edges)
        check_case(node_count, edges)

    # Maximum constraints: one simple cycle through all 500,000 junctions.
    node_count = 500_000
    edges = [(node, node + 1) for node in range(1, node_count)]
    edges.append((node_count, 1))
    check_case(node_count, edges)


def verify_tanya_and_password() -> None:
    def brute_exists(fragments):
        all_used = (1 << len(fragments)) - 1

        @lru_cache(maxsize=None)
        def search(used_mask, required_prefix):
            if used_mask == all_used:
                return True
            for index, fragment in enumerate(fragments):
                if used_mask & (1 << index):
                    continue
                if required_prefix and fragment[:2] != required_prefix:
                    continue
                if search(used_mask | (1 << index), fragment[1:]):
                    return True
            return False

        return search(0, "")

    def check_case(fragments, expected_exists=None):
        input_text = str(len(fragments)) + "\n" + "\n".join(fragments) + "\n"
        tokens = run("cf-508D", input_text).split()
        exists = brute_exists(fragments) if expected_exists is None else expected_exists
        assert tokens
        if tokens == ["NO"]:
            assert not exists, fragments
            return

        assert exists, fragments
        assert len(tokens) == 2 and tokens[0] == "YES"
        password = tokens[1]
        assert len(password) == len(fragments) + 2
        actual_fragments = Counter(
            password[index : index + 3]
            for index in range(len(fragments))
        )
        assert actual_fragments == Counter(fragments)

    check_case(["aba", "bac", "aca"])
    check_case(["aaa"] * 7)
    check_case(["aaa", "bbb"])
    check_case(["abA", "bA0", "A0z", "0za"])

    alphabet = "ab0A"
    for _ in range(180):
        # Shuffled windows from a literal password guarantee a positive case.
        password = "".join(
            RNG.choice(alphabet) for _ in range(RNG.randint(3, 10))
        )
        fragments = [
            password[index : index + 3]
            for index in range(len(password) - 2)
        ]
        RNG.shuffle(fragments)
        check_case(fragments, expected_exists=True)

    all_fragments = ["".join(chars) for chars in product("ab0", repeat=3)]
    for _ in range(220):
        fragments = [
            RNG.choice(all_fragments) for _ in range(RNG.randint(1, 8))
        ]
        check_case(fragments)

    # Maximum constraints and maximum duplicate multiplicity.
    check_case(["aaa"] * 200_000, expected_exists=True)


def verify_two_edge_connected_components() -> None:
    def connected_count(vertex_count, edges, removed_edge=-1):
        graph = [[] for _ in range(vertex_count)]
        for edge_id, (first, second) in enumerate(edges):
            if edge_id == removed_edge:
                continue
            graph[first].append(second)
            graph[second].append(first)
        seen = [False] * vertex_count
        count = 0
        for start in range(vertex_count):
            if seen[start]:
                continue
            count += 1
            seen[start] = True
            stack = [start]
            while stack:
                vertex = stack.pop()
                for neighbor in graph[vertex]:
                    if not seen[neighbor]:
                        seen[neighbor] = True
                        stack.append(neighbor)
        return count

    def expected_partition(vertex_count, edges):
        baseline = connected_count(vertex_count, edges)
        bridges = {
            edge_id
            for edge_id in range(len(edges))
            if connected_count(vertex_count, edges, edge_id) > baseline
        }
        graph = [[] for _ in range(vertex_count)]
        for edge_id, (first, second) in enumerate(edges):
            if edge_id not in bridges:
                graph[first].append(second)
                graph[second].append(first)
        partition = []
        seen = [False] * vertex_count
        for start in range(vertex_count):
            if seen[start]:
                continue
            component = []
            seen[start] = True
            stack = [start]
            while stack:
                vertex = stack.pop()
                component.append(vertex)
                for neighbor in graph[vertex]:
                    if not seen[neighbor]:
                        seen[neighbor] = True
                        stack.append(neighbor)
            partition.append(tuple(sorted(component)))
        return sorted(partition)

    def check_case(vertex_count, edges):
        input_text = (
            f"{vertex_count} {len(edges)}\n"
            + "".join(f"{first} {second}\n" for first, second in edges)
        )
        lines = run("ys-TwoEdgeConnectedComponents", input_text).splitlines()
        assert lines
        component_count = int(lines[0])
        assert len(lines) == component_count + 1
        actual = []
        all_vertices = []
        for line in lines[1:]:
            values = list(map(int, line.split()))
            assert values[0] == len(values) - 1
            actual.append(tuple(sorted(values[1:])))
            all_vertices.extend(values[1:])
        assert sorted(all_vertices) == list(range(vertex_count))
        assert sorted(actual) == expected_partition(vertex_count, edges)

    check_case(1, [(0, 0)])
    check_case(4, [(0, 1), (0, 1), (1, 2), (2, 3), (3, 1)])
    check_case(6, [(0, 1), (1, 2), (2, 0), (3, 4)])
    for _ in range(350):
        vertex_count = RNG.randint(1, 9)
        edges = [
            (RNG.randrange(vertex_count), RNG.randrange(vertex_count))
            for _ in range(RNG.randint(1, 14))
        ]
        check_case(vertex_count, edges)

    # Long cycle checks maximum stack safety and keeps all vertices together.
    vertex_count = 200_000
    edges = [(vertex, (vertex + 1) % vertex_count) for vertex in range(vertex_count)]
    output = run(
        "ys-TwoEdgeConnectedComponents",
        f"{vertex_count} {len(edges)}\n"
        + "".join(f"{first} {second}\n" for first, second in edges),
    ).split()
    assert int(output[0]) == 1 and int(output[1]) == vertex_count
    assert len(output) == vertex_count + 2


def verify_one_way_streets() -> None:
    def reaches(vertex_count, edges, orientation, source, destination):
        graph = [[] for _ in range(vertex_count)]
        for edge_id, (first, second) in enumerate(edges):
            if orientation & (1 << edge_id):
                graph[first].append(second)
            else:
                graph[second].append(first)
        seen = [False] * vertex_count
        seen[source] = True
        stack = [source]
        while stack:
            vertex = stack.pop()
            for neighbor in graph[vertex]:
                if not seen[neighbor]:
                    seen[neighbor] = True
                    stack.append(neighbor)
        return seen[destination]

    def check_case(vertex_count, edges, requests):
        input_text = (
            f"{vertex_count} {len(edges)}\n"
            + "".join(f"{first + 1} {second + 1}\n" for first, second in edges)
            + f"{len(requests)}\n"
            + "".join(f"{source + 1} {destination + 1}\n" for source, destination in requests)
        )
        answer = run("ceoi-17-OneWayStreets", input_text).strip()
        assert len(answer) == len(edges)
        valid = [
            mask
            for mask in range(1 << len(edges))
            if all(
                reaches(vertex_count, edges, mask, source, destination)
                for source, destination in requests
            )
        ]
        assert valid
        expected = []
        for edge_id in range(len(edges)):
            directions = {(mask >> edge_id) & 1 for mask in valid}
            expected.append("B" if len(directions) == 2 else ("R" if 1 in directions else "L"))
        assert answer == "".join(expected), (edges, requests, answer, expected)

    sample_edges = [(0, 1), (0, 1), (3, 2), (1, 2), (0, 2), (4, 0)]
    check_case(5, sample_edges, [(3, 4), (0, 2)])
    for _ in range(280):
        vertex_count = RNG.randint(1, 7)
        edges = [
            (RNG.randrange(vertex_count), RNG.randrange(vertex_count))
            for _ in range(RNG.randint(1, 9))
        ]
        witness = RNG.randrange(1 << len(edges))
        reachable_pairs = [
            (source, destination)
            for source in range(vertex_count)
            for destination in range(vertex_count)
            if reaches(vertex_count, edges, witness, source, destination)
        ]
        requests = [RNG.choice(reachable_pairs) for _ in range(RNG.randint(1, 8))]
        check_case(vertex_count, edges, requests)

    # Maximum counts: one long bridge path, one harmless self-loop, and many
    # repeated requests forcing every path edge in the input direction.
    vertex_count = 100_000
    edges = [(vertex, vertex + 1) for vertex in range(vertex_count - 1)]
    edges.append((0, 0))
    request_count = 100_000
    input_text = (
        f"{vertex_count} {len(edges)}\n"
        + "".join(f"{first + 1} {second + 1}\n" for first, second in edges)
        + f"{request_count}\n"
        + f"1 {vertex_count}\n" * request_count
    )
    answer = run("ceoi-17-OneWayStreets", input_text).strip()
    assert answer == "R" * (vertex_count - 1) + "B"


def verify_strongly_connected_edges() -> None:
    def connected(vertex_count, edges, removed_edge=-1):
        graph = [[] for _ in range(vertex_count)]
        for edge_id, (first, second) in enumerate(edges):
            if edge_id == removed_edge:
                continue
            graph[first].append(second)
            graph[second].append(first)
        seen = {0}
        stack = [0]
        while stack:
            vertex = stack.pop()
            for neighbor in graph[vertex]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        return len(seen) == vertex_count

    def check_case(vertex_count, edges):
        input_text = (
            f"{vertex_count} {len(edges)}\n"
            + "".join(f"{first + 1} {second + 1}\n" for first, second in edges)
        )
        output = run("cses-2177", input_text).splitlines()
        exists = connected(vertex_count, edges) and all(
            connected(vertex_count, edges, edge_id) for edge_id in range(len(edges))
        )
        if output == ["IMPOSSIBLE"]:
            assert not exists
            return
        assert exists and len(output) == len(edges)
        directed = []
        for line in output:
            first, second = (int(value) - 1 for value in line.split())
            directed.append((first, second))
        assert Counter(frozenset(edge) for edge in directed) == Counter(
            frozenset(edge) for edge in edges
        )
        for reverse in (False, True):
            graph = [[] for _ in range(vertex_count)]
            for first, second in directed:
                if reverse:
                    first, second = second, first
                graph[first].append(second)
            seen = {0}
            stack = [0]
            while stack:
                vertex = stack.pop()
                for neighbor in graph[vertex]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append(neighbor)
            assert len(seen) == vertex_count

    check_case(3, [(0, 1), (1, 2), (2, 0)])
    check_case(4, [(0, 1), (1, 2), (2, 0), (2, 3)])
    check_case(6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)])
    for _ in range(350):
        vertex_count = RNG.randint(2, 9)
        possible = list(combinations(range(vertex_count), 2))
        RNG.shuffle(possible)
        edges = possible[: RNG.randint(1, min(len(possible), 15))]
        check_case(vertex_count, edges)

    # A large cycle has a valid orientation and exercises iterative DFS depth.
    vertex_count = 100_000
    edges = [(vertex, (vertex + 1) % vertex_count) for vertex in range(vertex_count)]
    output = run(
        "cses-2177",
        f"{vertex_count} {len(edges)}\n"
        + "".join(f"{first + 1} {second + 1}\n" for first, second in edges),
    ).splitlines()
    assert len(output) == len(edges) and output != ["IMPOSSIBLE"]


def verify_planets_and_kingdoms() -> None:
    def check_case(vertex_count, edges):
        graph = [[] for _ in range(vertex_count)]
        for first, second in edges:
            graph[first].append(second)

        # Literal reachability is intentionally independent of an SCC routine.
        reachability = []
        for start in range(vertex_count):
            seen = {start}
            stack = [start]
            while stack:
                vertex = stack.pop()
                for neighbor in graph[vertex]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append(neighbor)
            reachability.append(seen)

        input_text = (
            f"{vertex_count} {len(edges)}\n"
            + "".join(f"{first + 1} {second + 1}\n" for first, second in edges)
        )
        values = list(map(int, run("cses-1683", input_text).split()))
        assert len(values) == vertex_count + 1
        component_count, labels = values[0], values[1:]
        assert component_count == len(set(labels))
        assert all(1 <= label <= component_count for label in labels)
        for first in range(vertex_count):
            for second in range(vertex_count):
                mutually_reachable = (
                    second in reachability[first]
                    and first in reachability[second]
                )
                assert (labels[first] == labels[second]) == mutually_reachable

    check_case(1, [])
    check_case(5, [(0, 1), (1, 0), (1, 2), (2, 3), (3, 2)])
    for _ in range(320):
        vertex_count = RNG.randint(1, 10)
        possible = [
            (first, second)
            for first in range(vertex_count)
            for second in range(vertex_count)
        ]
        RNG.shuffle(possible)
        edges = possible[: RNG.randint(0, min(len(possible), 25))]
        check_case(vertex_count, edges)

    # Every vertex in a maximum-size directed cycle belongs to one component.
    vertex_count = 100_000
    edges = "".join(
        f"{vertex + 1} {(vertex + 1) % vertex_count + 1}\n"
        for vertex in range(vertex_count)
    )
    values = list(map(int, run(
        "cses-1683", f"{vertex_count} {vertex_count}\n" + edges
    ).split()))
    assert values[0] == 1 and len(set(values[1:])) == 1


def verify_coin_collector() -> None:
    def oracle(coins, edges):
        vertex_count = len(coins)
        graph = [[] for _ in range(vertex_count)]
        for first, second in edges:
            graph[first].append(second)

        # Explore every reachable (current room, collected-room mask) state.
        # Re-entering a room is allowed, but its coin bit is counted only once.
        states = set()
        stack = []
        for start in range(vertex_count):
            state = (start, 1 << start)
            states.add(state)
            stack.append(state)
        while stack:
            vertex, mask = stack.pop()
            for neighbor in graph[vertex]:
                following = (neighbor, mask | (1 << neighbor))
                if following not in states:
                    states.add(following)
                    stack.append(following)

        mask_value = [0] * (1 << vertex_count)
        for mask in range(1, 1 << vertex_count):
            least_bit = mask & -mask
            index = least_bit.bit_length() - 1
            mask_value[mask] = mask_value[mask ^ least_bit] + coins[index]
        return max(mask_value[mask] for _, mask in states)

    cases = [
        ([5], []),
        ([4, 5, 2, 7], [(0, 1), (1, 0), (0, 2), (3, 2)]),
        ([8, 1, 9], [(0, 1), (0, 2)]),
    ]
    for _ in range(220):
        vertex_count = RNG.randint(1, 8)
        coins = [RNG.randint(1, 30) for _ in range(vertex_count)]
        possible = [
            (first, second)
            for first in range(vertex_count)
            for second in range(vertex_count)
        ]
        RNG.shuffle(possible)
        edges = possible[: RNG.randint(0, min(len(possible), 20))]
        cases.append((coins, edges))

    for coins, edges in cases:
        input_text = (
            f"{len(coins)} {len(edges)}\n"
            + " ".join(map(str, coins))
            + "\n"
            + "".join(f"{first + 1} {second + 1}\n" for first, second in edges)
        )
        assert int(run("cses-1686", input_text)) == oracle(coins, edges)

    # A maximum directed chain checks 64-bit totals and iterative DFS depth.
    vertex_count = 100_000
    edges = "".join(f"{vertex} {vertex + 1}\n" for vertex in range(1, vertex_count))
    input_text = (
        f"{vertex_count} {vertex_count - 1}\n"
        + "1000000000 " * vertex_count
        + "\n"
        + edges
    )
    assert int(run("cses-1686", input_text)) == 100_000_000_000_000


def verify_bike_paths() -> None:
    def check_case(vertex_count, edges):
        graph = [[] for _ in range(vertex_count)]
        for first, second in edges:
            graph[first].append(second)

        expected = []
        for start in range(vertex_count):
            seen = {start}
            stack = [start]
            while stack:
                vertex = stack.pop()
                for neighbor in graph[vertex]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append(neighbor)
            expected.append(len(seen) - 1)

        input_text = (
            f"{vertex_count} {len(edges)}\n"
            + "".join(f"{first + 1} {second + 1}\n" for first, second in edges)
        )
        actual = list(map(int, run("poi-18-BikePaths", input_text).split()))
        assert actual == expected

    sample_edges = [(0, 3), (0, 5), (3, 1), (5, 1), (1, 0), (4, 2), (2, 6)]
    check_case(7, sample_edges)
    check_case(4, [(0, 1), (1, 2), (2, 3)])

    for _ in range(300):
        # A directed cycle is a strongly connected component with a unique
        # simple directed route between any two distinct vertices. Connecting
        # the components along an undirected tree preserves the fairness rule.
        component_count = RNG.randint(2, 7)
        sizes = [RNG.randint(1, 3) for _ in range(component_count)]
        starts = []
        vertex_count = 0
        edges = []
        for size in sizes:
            starts.append(vertex_count)
            if size > 1:
                for offset in range(size):
                    edges.append((
                        vertex_count + offset,
                        vertex_count + (offset + 1) % size,
                    ))
            vertex_count += size

        for component in range(1, component_count):
            parent = RNG.randrange(component)
            first = starts[component] + RNG.randrange(sizes[component])
            second = starts[parent] + RNG.randrange(sizes[parent])
            if RNG.random() < 0.5:
                first, second = second, first
            edges.append((first, second))
        check_case(vertex_count, edges)

    # Official maximum N and a path whose answers have an easy closed form.
    vertex_count = 50_000
    edges = "".join(f"{vertex} {vertex + 1}\n" for vertex in range(1, vertex_count))
    actual = list(map(int, run(
        "poi-18-BikePaths", f"{vertex_count} {vertex_count - 1}\n" + edges
    ).split()))
    assert actual == list(range(vertex_count - 1, -1, -1))


if __name__ == "__main__":
    for verifier in (
        verify_static_rmq,
        verify_angle_sort,
        verify_depq,
        verify_binomial_coefficients,
        verify_distributing_apples,
        verify_candy_lottery,
        verify_creating_strings_ii,
        verify_almost_identity_permutations,
        verify_close_tuples,
        verify_exponentiation_ii,
        verify_santas_bot,
        verify_and_array,
        verify_exponentiation,
        verify_counting_divisors,
        verify_div_game,
        verify_product_one_modulo_n,
        verify_power_products,
        verify_diluc_and_kaeya,
        verify_euler_totient,
        verify_permutation_rounds,
        verify_playing_with_gcd,
        verify_frog_one,
        verify_mortal_kombat_tower,
        verify_increasing_frequency,
        verify_hoof_paper_scissors_gold,
        verify_time_is_mooney,
        verify_coin_combinations_one,
        verify_coin_combinations_two,
        verify_subset_sum_queries,
        verify_book_shop,
        verify_money_sums,
        verify_two_sets_ii,
        verify_values_you_can_make,
        verify_glass_half_spilled,
        verify_fruit_feast,
        verify_grid_paths,
        verify_array_description,
        verify_edit_distance,
        verify_longest_common_subsequence,
        verify_cow_checklist,
        verify_radio_contact,
        verify_no_cross,
        verify_increasing_subsequence,
        verify_towers,
        verify_consecutive_subsequence,
        verify_hamiltonian_flights,
        verify_close_group_partition,
        verify_matching,
        verify_grouping,
        verify_team_building,
        verify_guard_mark,
        verify_moovie_mooving,
        verify_space_jazz,
        verify_modern_art_three,
        verify_tree_matching,
        verify_independent_set,
        verify_barn_painting,
        verify_tree_distances_one,
        verify_tree_painting,
        verify_subtree_queries,
        verify_distinct_colors,
        verify_company_queries_two,
        verify_distance_queries,
        verify_building_construction,
        verify_police_patrol,
        verify_restorer_distance,
        verify_game_with_triangles,
        verify_freefall,
        verify_searching_for_strings,
        verify_censoring,
        verify_palindromic_partitions,
        verify_check_transcription,
        verify_fullmetal_alchemist_two,
        verify_prefix_equality,
        verify_meet_in_the_middle,
        verify_maximum_subsequence,
        verify_robot_instructions,
        verify_xor_paths,
        verify_tenzing_and_balls,
        verify_island_travels,
        verify_set_to_max,
        verify_robot_collisions,
        verify_sinking_land,
        verify_cow_decathlon,
        verify_sports_festival,
        verify_game_on_tree,
        verify_count_sequences_two,
        verify_marbles,
        verify_underground_lab,
        verify_fibonacci_paths,
        verify_monocarp_and_set,
        verify_signs_of_prefix_sums,
        verify_prime_destruction,
        verify_hotel_queries,
        verify_ordered_set,
        verify_point_set_range_composite,
        verify_pizzeria_queries,
        verify_marathon,
        verify_bit_inversions,
        verify_zero_one_hard,
        verify_high_card_low_card,
        verify_intersection_points,
        verify_twin_permutations,
        verify_horrible_queries,
        verify_polynomial_queries,
        verify_range_updates_and_sums,
        verify_range_affine_range_sum,
        verify_counting_haybales,
        verify_prefix_sum_queries,
        verify_lazy_cow,
        verify_forest_queries_two,
        verify_secret,
        verify_product_on_segment,
        verify_points_on_plane,
        verify_containers,
        verify_holes,
        verify_ann_and_books,
        verify_company_queries_one,
        verify_planets_queries_one,
        verify_max_flow,
        verify_sloth_naptime,
        verify_path_queries_two,
        verify_cow_land,
        verify_query_on_a_tree_again,
        verify_ciel_the_commander,
        verify_village_maximum,
        verify_fixed_length_paths_one,
        verify_fixed_length_paths_two,
        verify_yin_and_yang,
        verify_point_location,
        verify_segment_intersection,
        verify_segment_distance,
        verify_point_in_polygon,
        verify_polygon_area,
        verify_max_points_on_line,
        verify_restaurant_customers,
        verify_square_overlap,
        verify_seeing_the_boundary,
        verify_antenna,
        verify_convex_hull,
        verify_robert_hood,
        verify_water_balance,
        verify_fair_nut_rectangles,
        verify_commando,
        verify_two_sawmills,
        verify_houses_and_schools,
        verify_feast_of_pigs,
        verify_fibonacci_numbers,
        verify_recursive_sequence,
        verify_graph_paths_one,
        verify_graph_paths_two,
        verify_xor_sequences,
        verify_school_excursion,
        verify_triangle,
        verify_reachable_nodes,
        verify_balancing_network,
        verify_tzaph_number_line,
        verify_vowels,
        verify_sos_bit_problem,
        verify_problem_setting,
        verify_deda,
        verify_culture_code,
        verify_child_and_sequence,
        verify_and_or_max,
        verify_range_queries_and_copies,
        verify_closest_equals,
        verify_count_on_a_tree,
        verify_cut_and_paste,
        verify_dynamic_sequence_affine_sum,
        verify_substring_reversals,
        verify_reversals_and_sums,
        verify_feast,
        verify_tall_barn,
        verify_increasing_array_two,
        verify_buy_low_sell_high,
        verify_shortest_path_three,
        verify_cycle_finding,
        verify_all_pairs_path,
        verify_de_bruijn_sequence,
        verify_mail_delivery,
        verify_teleporters_path,
        verify_postmen,
        verify_tanya_and_password,
        verify_two_edge_connected_components,
        verify_one_way_streets,
        verify_strongly_connected_edges,
        verify_planets_and_kingdoms,
        verify_coin_collector,
        verify_bike_paths,
    ):
        verifier()
        print(f"passed {verifier.__name__}")
    sys.exit(0)
