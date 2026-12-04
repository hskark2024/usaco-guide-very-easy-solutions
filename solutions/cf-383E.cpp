#include <iostream>
#include <string>
#include <vector>

using namespace std;

// Codeforces 383E - Vowels
//
// There are exactly 24 relevant letters, so a 24-bit mask can describe every
// distinct letter used by a word.  The central SOS-DP transform turns exact
// mask frequencies into "number of words whose masks are submasks of me."

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    constexpr int LETTERS = 24;
    constexpr int MASK_COUNT = 1 << LETTERS;
    constexpr int ALL_LETTERS = MASK_COUNT - 1;

    int word_count;
    cin >> word_count;

    // subset_count[mask] starts as an exact frequency table.  Repeated letters
    // in a word do not matter, so "aaa" has the one-bit mask for letter a.
    vector<int> subset_count(MASK_COUNT, 0);
    for (int index = 0; index < word_count; ++index) {
        string word;
        cin >> word;

        int used_letters = 0;
        for (char letter : word) {
            used_letters |= 1 << (letter - 'a');
        }
        ++subset_count[used_letters];
    }

    // Subset zeta transform (SOS DP).
    //
    // After processing every bit:
    //   subset_count[mask] = sum(exact[submask]) over all submask <= mask.
    //
    // Walking in contiguous blocks is equivalent to the usual
    // "if (mask has bit) dp[mask] += dp[mask without bit]" loop, but it avoids
    // a branch in this performance-sensitive 24 * 2^23 transform.
    for (int bit = 0; bit < LETTERS; ++bit) {
        const int half_block = 1 << bit;
        const int full_block = half_block << 1;
        for (int block_start = 0; block_start < MASK_COUNT;
             block_start += full_block) {
            for (int offset = 0; offset < half_block; ++offset) {
                subset_count[block_start + half_block + offset] +=
                    subset_count[block_start + offset];
            }
        }
    }

    int xor_answer = 0;

    // Let vowel_mask be one of the 2^24 questions.  A word is incorrect only
    // when all of its letters lie in the complement of vowel_mask.  The SOS
    // table answers that complement-submask count in O(1).
    for (int vowel_mask = 0; vowel_mask < MASK_COUNT; ++vowel_mask) {
        const int consonant_mask = ALL_LETTERS ^ vowel_mask;
        const int incorrect_words = subset_count[consonant_mask];
        const int correct_words = word_count - incorrect_words;

        // correct_words <= 10^4, so its square fits comfortably in int.
        xor_answer ^= correct_words * correct_words;
    }

    cout << xor_answer << '\n';
    return 0;
}
