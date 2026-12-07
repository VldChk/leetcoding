# leetcoding

A personal grind log of competitive-programming and interview-prep solutions
— mostly LeetCode, plus a sprinkling of HackerRank, Codeforces and CodeChef.

## Ground rules

1. **Every solution in this repo is mine, and every solution was written by
   a human.** The algorithm, the data structures and the control flow in
   each file are my own work, typed during a contest or a practice session.
2. **AI is used only as a documentation and testing pass.** Once a solution
   already works, an assistant adds the top-of-file docstring (restated
   problem, official samples, the "Solution idea" paragraph) and the
   `__main__` block of asserts, so the file still makes sense to me months
   later and can be re-run on its own. It also strips leftover debug prints
   and dead code, and checks the solution against the judge's own samples.
3. **The solving logic is never rewritten by AI.** If verification turns up
   a bug, it gets reported to me and I fix it myself. An unsolved problem
   stays out of the repo rather than being quietly repaired.
4. **Git history keeps the two apart.** Raw contest code lands in its own
   commit first and the documentation pass lands in the next one, so the
   diff between those two commits is exactly what the machine contributed.

## File layout convention

Each task lives in its own self-contained file under a topic directory
(`arrays/`, `dp/`, `two_pointets/`, …). Every file follows the same shape:

1. **Top-of-file docstring** with the problem URL, the full statement,
   sample cases, and a short "Solution idea" paragraph explaining the
   chosen approach.
2. **The solution itself** — for LeetCode that means a top-level
   `class Solution:` with the exact method signature the platform
   expects, so the file can be pasted back into leetcode.com unchanged.
   Multi-method "design" problems keep their problem-specific class
   name (e.g. `LRUCache`, `BrowserHistory`, `Trie`) under `design/`.
3. **A small `if __name__ == "__main__":` block** with two or three
   asserts taken from the problem's own published sample cases, so you
   can run a single file and immediately see "all tests passed".

HackerRank files (`hr_*.py`), Codeforces files (`codeforces/**/*.py`) and
CodeChef files (`codechef/**/*.py`) keep the platform-specific I/O harness (stdin/`OUTPUT_PATH`) intact. The
newer Codeforces and CodeChef files read stdin once and branch on it, so running the
file bare executes the asserts and exits 0, while piping the judge input
in runs `main()` with clean stdout:

```python
if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        ...asserts...
        print("2250a.py: all tests passed")
```

## Toolchain

- **Python 3.14** for everything under `.py`. A handful of solutions
  rely on the public `heapq.heapify_max` / `heappop_max` / `heappush_max`
  API that was promoted from private underscore-prefixed helpers in 3.14,
  so older interpreters will not work.
- **C++17** for the three files under `c++/`. Each is a standalone
  translation unit in LeetCode's `class Solution { public: ... };`
  shape; build with any reasonably modern compiler (`g++ -std=c++17`).

Running a single solution:

```bash
python3.14 arrays/koko_eats_bananas.py
# -> koko_eats_bananas.py: all tests passed
```

The package under `src/pandas_dataset_generator/` is unrelated to the
practice files; see `CLAUDE.md` for that.

## Stats

| Topic            | Easy | Medium | Hard | Total |
|------------------|-----:|-------:|-----:|------:|
| arrays           |    6 |     21 |    1 |    28 |
| backtrace        |    0 |      1 |    0 |     1 |
| bst              |    0 |      1 |    0 |     1 |
| c++              |    2 |      1 |    0 |     3 |
| codechef         |    — |      — |    — |     5 |
| codeforces       |    — |      — |    — |    87 |
| design           |    1 |     12 |    3 |    16 |
| dp               |    1 |      9 |    2 |    12 |
| graphs           |    0 |      1 |    1 |     2 |
| greedy           |    2 |      6 |    1 |     9 |
| heaps            |    1 |      1 |    1 |     3 |
| linked_lists     |    1 |      1 |    0 |     2 |
| math             |    1 |      1 |    0 |     2 |
| stacks           |    0 |      3 |    1 |     4 |
| strings          |    5 |     15 |    1 |    21 |
| trees            |    2 |      1 |    0 |     3 |
| two_pointets     |    5 |     13 |    1 |    19 |
| **TOTAL**        | **27** | **87** | **12** | **218** |

- 218 solution files covering 211 distinct problems (6 problems have an
  alternate solution under a different name — usually a faster/cleaner
  re-derivation: LC 1, LC 15, LC 146, LC 238, LC 1208, CF 2233B; LC 146
  has three variants — two Python and one C++).
- 124 LeetCode, 2 HackerRank, 87 Codeforces, 5 CodeChef.
- HackerRank entries are listed as "Medium" for stats purposes
  (HackerRank uses its own tagging; both included here are listed
  Medium on the platform).
- Codeforces and CodeChef problems do not have a fixed difficulty label,
  so they are excluded from the difficulty distribution.

## Codeforces contest record

Rated rounds entered so far, newest first (handle `vldchk`). "Solved" counts
only what was accepted inside the contest window — a few files here are
upsolves finished after the clock ran out, and those say so in their own
docstring.

| #  | Round                                               | Date       | Rank  | Solved | Δ rating | Rating after |
|---:|-----------------------------------------------------|------------|------:|-------:|---------:|-------------:|
| 16 | Round 1139 (Div. 2)                                 | 2026-12-05 |   991 |      4 |      +77 |         1468 |
| 15 | Round 1137 (Div. 2)                                 | 2026-11-22 |  2271 |      3 |      −54 |         1391 |
| 14 | Round 1132 (Div. 2)                                 | 2026-11-06 |  1339 |      5 |      +61 |         1445 |
| 13 | Educational Round 196 (rated Div. 2)                | 2026-11-04 |  1834 |      4 |      +51 |         1384 |
| 12 | Round 1130 (Div. 2)                                 | 2026-10-26 |  3469 |      3 |      −10 |         1333 |
| 11 | Educational Round 195 (rated Div. 2)                | 2026-10-14 |  3090 |      4 |      +17 |         1343 |
| 10 | Round 1127 (Div. 2)                                 | 2026-10-11 |  1254 |      3 |      +38 |         1326 |
|  9 | Round 1125 (Div. 3)                                 | 2026-10-07 |  2964 |      4 |      +36 |         1288 |
|  8 | Round 1123 (Div. 2)                                 | 2026-09-25 |  6304 |      3 |      −31 |         1252 |
|  7 | Round 1122 (Div. 3)                                 | 2026-09-21 |  4625 |      4 |       +6 |         1283 |
|  6 | Educational Round 194 (rated Div. 2)                | 2026-09-08 |  5032 |      3 |      +45 |         1277 |
|  5 | Round 1117 (Div. 2)                                 | 2026-08-17 |  4430 |      3 |     +109 |         1232 |
|  4 | Round 1112 (Div. 2)                                 | 2026-07-26 |  8728 |      2 |      +57 |         1123 |
|  3 | Order Capital Round 2 (Round 1104, Div. 1 + Div. 2) | 2026-06-18 |  3218 |      4 |     +305 |         1066 |
|  2 | Round 1103 (Div. 3)                                 | 2026-06-12 | 10894 |      3 |     +265 |          761 |
|  1 | Educational Round 191 (rated Div. 2)                | 2026-06-09 |  4484 |      3 |     +496 |          496 |

Reached **Pupil** (1200+) at Round 1117 and **Specialist** (1400+) at Round 1132.

## Problem index

### Arrays

- LC 33 — [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) (Medium) — `arrays/search_in_rotated_array.py`
- LC 41 — [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) (Hard) — `arrays/missing_positive_integer.py`
- LC 59 — [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) (Medium) — `arrays/spatial_matrix_2.py`
- LC 73 — [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) (Medium) — `arrays/set_matrix_zeroes.py`
- LC 118 — [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) (Easy) — `arrays/pascal_triangle.py`
- LC 119 — [Pascal's Triangle II](https://leetcode.com/problems/pascals-triangle-ii/) (Easy) — `arrays/pascal_triangle_2.py`
- LC 153 — [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) (Medium) — `arrays/min_in_rotated_array.py`
- LC 162 — [Find Peak Element](https://leetcode.com/problems/find-peak-element/) (Medium) — `arrays/find_peak_element.py`
- LC 200 — [Number of Islands](https://leetcode.com/problems/number-of-islands/) (Medium) — `arrays/find_islands.py`
- LC 238 — [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) (Medium) — `arrays/product_except_self_fast.py`, `arrays/product_except_self_slow.py`
- LC 287 — [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) (Medium) — `arrays/find_duplicative_number.py`
- LC 289 — [Game of Life](https://leetcode.com/problems/game-of-life/) (Medium) — `arrays/game_of_life.py`
- LC 356 — [Line Reflection](https://leetcode.com/problems/line-reflection/) (Medium, Premium) — `arrays/line_reflection.py`
- LC 442 — [Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array/) (Medium) — `arrays/find_all_duplicates.py`
- LC 621 — [Task Scheduler](https://leetcode.com/problems/task-scheduler/) (Medium) — `arrays/task_scheduler.py`
- LC 760 — [Find Anagram Mappings](https://leetcode.com/problems/find-anagram-mappings/) (Easy, Premium) — `arrays/anagram_mapping.py`
- LC 875 — [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) (Medium) — `arrays/koko_eats_bananas.py`
- LC 973 — [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) (Medium) — `arrays/k_closest_origin.py`
- LC 1357 — [Apply Discount Every n Orders](https://leetcode.com/problems/apply-discount-every-n-orders/) (Medium) — `arrays/apply_discount_n_orders.py`
- LC 1426 — [Counting Elements](https://leetcode.com/problems/counting-elements/) (Easy, Premium) — `arrays/count_elements.py`
- LC 1605 — [Find Valid Matrix Given Row and Column Sums](https://leetcode.com/problems/find-valid-matrix-given-row-and-column-sums/) (Medium) — `arrays/reconstruct_matrix.py`
- LC 2221 — [Find Triangular Sum of an Array](https://leetcode.com/problems/find-triangular-sum-of-an-array/) (Medium) — `arrays/triangular_sum.py`
- LC 2365 — [Task Scheduler II](https://leetcode.com/problems/task-scheduler-ii/) (Medium) — `arrays/task_scheduler_2.py`
- LC 2951 — [Find the Peaks](https://leetcode.com/problems/find-the-peaks/) (Easy) — `arrays/find_peaks.py`
- LC 3496 — [Maximize Score After Pair Deletions](https://leetcode.com/problems/maximize-score-after-pair-deletions/) (Medium) — `arrays/maxing_score_after_deletions.py`
- LC 4120 — [Count Dominant Elements](https://leetcode.com/problems/count-dominant-elements/) (Easy) — `arrays/count_dominant_elements.py`
- LC 4121 — [Minimum Cost to Make All Array Elements Equal](https://leetcode.com/problems/minimum-cost-to-make-all-array-elements-equal/) (Medium) — `arrays/min_cost_to_equal.py`

### Backtracking

- LC 78 — [Subsets](https://leetcode.com/problems/subsets/) (Medium) — `backtrace/subsets.py`

### Binary Search Trees

- LC 98 — [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) (Medium) — `bst/validate_bst.py`

### C++

- LC 35 — [Search Insert Position](https://leetcode.com/problems/search-insert-position/) (Easy) — `c++/binary/search_insert_index.cpp`
- LC 69 — [Sqrt(x)](https://leetcode.com/problems/sqrtx/) (Easy) — `c++/generic/sqrt.cpp`
- LC 146 — [LRU Cache](https://leetcode.com/problems/lru-cache/) (Medium) — `c++/design/lru_cache.cpp`

### CodeChef

- CC CHDATA — [Cheaper Plan](https://www.codechef.com/DSAMONDAY032/problems/CHDATA) (Monday Munch, DSA Challenge 032) — `codechef/DSAMONDAY032/1_CHDATA.py`
- CC GEVILY19 — [Pen Switch](https://www.codechef.com/DSAMONDAY032/problems/GEVILY19) (Monday Munch, DSA Challenge 032) — `codechef/DSAMONDAY032/2_GEVILY.py`
- CC DEDET — [Delivery Detour](https://www.codechef.com/DSAMONDAY032/problems/DEDET) (Monday Munch, DSA Challenge 032) — `codechef/DSAMONDAY032/3_DEDET.py`
- CC STSUM — [Subtree Sum](https://www.codechef.com/DSAMONDAY032/problems/STSUM) (Monday Munch, DSA Challenge 032) — `codechef/DSAMONDAY032/4_STSUM.py`
- CC RSTRR — [Rearrange the String](https://www.codechef.com/DSAMONDAY032/problems/RSTRR) (Monday Munch, DSA Challenge 032) — `codechef/DSAMONDAY032/5_RSTRR.py`

### Codeforces

- CF 230B — [T-primes](https://codeforces.com/problemset/problem/230/B) — `codeforces/unrated/230b.py`
- CF 731B — [Coupons and Discounts](https://codeforces.com/problemset/problem/731/B) — `codeforces/unrated/731b.py`
- CF 1283C — [Friends and Gifts](https://codeforces.com/problemset/problem/1283/C) — `codeforces/unrated/1283c.py`
- CF 1352B — [Same Parity Summands](https://codeforces.com/problemset/problem/1352/B) — `codeforces/unrated/1352B.py`
- CF 1355B — [Young Explorers](https://codeforces.com/problemset/problem/1355/B) — `codeforces/unrated/1355b.py`
- CF 1369B — [AccurateLee](https://codeforces.com/problemset/problem/1369/B) — `codeforces/unrated/1369b.py`
- CF 1369C — [RationalLee](https://codeforces.com/problemset/problem/1369/C) — `codeforces/unrated/1369c.py`
- CF 1374D — [Zero Remainder Array](https://codeforces.com/problemset/problem/1374/D) — `codeforces/unrated/1374d.py`
- CF 1454D — [Number into Sequence](https://codeforces.com/problemset/problem/1454/D) — `codeforces/unrated/1454d.py`
- CF 1497B — [M-arrays](https://codeforces.com/problemset/problem/1497/B) — `codeforces/unrated/1497b.py`
- CF 1512C — [A-B Palindrome](https://codeforces.com/problemset/problem/1512/C) — `codeforces/unrated/1512C.py`
- CF 1514C — [Product 1 Modulo N](https://codeforces.com/problemset/problem/1514/C) — `codeforces/unrated/1514c.py`
- CF 1539C — [Stable Groups](https://codeforces.com/problemset/problem/1539/C) — `codeforces/unrated/1539c.py`
- CF 1593D1 — [All are Same](https://codeforces.com/problemset/problem/1593/D1) — `codeforces/unrated/1593d_1.py`
- CF 1594B — [Special Numbers](https://codeforces.com/problemset/problem/1594/B) — `codeforces/unrated/1594b.py`
- CF 1618C — [Paint the Array](https://codeforces.com/problemset/problem/1618/C) — `codeforces/unrated/1618c.py`
- CF 1703E — [Mirror Grid](https://codeforces.com/problemset/problem/1703/E) — `codeforces/unrated/1703e.py`
- CF 2143B — [Discounts](https://codeforces.com/problemset/problem/2143/B) — `codeforces/unrated/2143b.py`
- CF 2233A — [AI Project Development](https://codeforces.com/contest/2233/problem/A) (Educational Round 191) — `codeforces/educational_191/2233a.py`
- CF 2233B — [Different Distances](https://codeforces.com/contest/2233/problem/B) (Educational Round 191) — `codeforces/educational_191/2233b.py`, `codeforces/educational_191/2233b_random.py`
- CF 2233C — [Cost of a Bracket Sequence](https://codeforces.com/contest/2233/problem/C) (Educational Round 191) — `codeforces/educational_191/2233c.py`
- CF 2236A — [Games on the Train](https://codeforces.com/contest/2236/problem/A) (Round 1103, Div. 3) — `codeforces/1103_div_3/2236a.py`
- CF 2236B — [Tatar TV Show](https://codeforces.com/contest/2236/problem/B) (Round 1103, Div. 3) — `codeforces/1103_div_3/2236b.py`
- CF 2236C — [Omsk Programmers](https://codeforces.com/contest/2236/problem/C) (Round 1103, Div. 3) — `codeforces/1103_div_3/2236c.py`
- CF 2237A — [Destroying Towers](https://codeforces.com/contest/2237/problem/A) (Order Capital Round 2 / Round 1104, Div. 1 + Div. 2) — `codeforces/orbital_2/2237a.py`
- CF 2237B — [Annoying the Ghost](https://codeforces.com/contest/2237/problem/B) (Order Capital Round 2 / Round 1104, Div. 1 + Div. 2) — `codeforces/orbital_2/2237b.py`
- CF 2237C — [Duck Surplus](https://codeforces.com/contest/2237/problem/C) (Order Capital Round 2 / Round 1104, Div. 1 + Div. 2) — `codeforces/orbital_2/2237c.py`
- CF 2237D — [Fullmetal Bitchemist](https://codeforces.com/contest/2237/problem/D) (Order Capital Round 2 / Round 1104, Div. 1 + Div. 2) — `codeforces/orbital_2/2237d.py` *(brute force — passes the samples, too slow for the real limit)*
- CF 2237E — [Permutation Commutation](https://codeforces.com/contest/2237/problem/E) (Order Capital Round 2 / Round 1104, Div. 1 + Div. 2) — `codeforces/orbital_2/2237e.py`
- CF 2250A — [Threshold Movement](https://codeforces.com/contest/2250/problem/A) (Round 1112, Div. 2) — `codeforces/1112_div2/2250a.py`
- CF 2250B — [String Construction](https://codeforces.com/contest/2250/problem/B) (Round 1112, Div. 2) — `codeforces/1112_div2/2250b.py`
- CF 2257A — [Creating Abbreviations](https://codeforces.com/contest/2257/problem/A) (Round 1117, Div. 2) — `codeforces/1117_div2/2257A.py`
- CF 2257B — [Gigantomachy](https://codeforces.com/contest/2257/problem/B) (Round 1117, Div. 2) — `codeforces/1117_div2/2257B.py`
- CF 2257D — [Bermuda Rectangle](https://codeforces.com/contest/2257/problem/D) (Round 1117, Div. 2) — `codeforces/1117_div2/2257D.py`
- CF 2260A — [Monocarp's Contest](https://codeforces.com/contest/2260/problem/A) (Educational Round 194) — `codeforces/educative_194/2260a.py`
- CF 2260B — [Monocarp and Projects](https://codeforces.com/contest/2260/problem/B) (Educational Round 194) — `codeforces/educative_194/2260b.py`
- CF 2260C — [Maximize XOR, Minimize Operations](https://codeforces.com/contest/2260/problem/C) (Educational Round 194) — `codeforces/educative_194/2260c.py`
- CF 2266A — [Good Contest](https://codeforces.com/contest/2266/problem/A) (Round 1122, Div. 3) — `codeforces/1122_div3/2266a.py`
- CF 2266B — [Three Piles](https://codeforces.com/contest/2266/problem/B) (Round 1122, Div. 3) — `codeforces/1122_div3/2266b.py`
- CF 2266C — [AND, OR, Sort!](https://codeforces.com/contest/2266/problem/C) (Round 1122, Div. 3) — `codeforces/1122_div3/2266c.py`
- CF 2266D — [Falling Concrete](https://codeforces.com/contest/2266/problem/D) (Round 1122, Div. 3) — `codeforces/1122_div3/2266d.py`
- CF 2266E — [Prime Destruction](https://codeforces.com/contest/2266/problem/E) (Round 1122, Div. 3) — `codeforces/1122_div3/2266e.py`
- CF 2267A — [Turn Into a Palindrome](https://codeforces.com/contest/2267/problem/A) (Round 1123, Div. 2) — `codeforces/1123_div2/2267a.py`
- CF 2267B — [Fashionable Array](https://codeforces.com/contest/2267/problem/B) (Round 1123, Div. 2) — `codeforces/1123_div2/2267b.py`
- CF 2267C — [GCD Treasury](https://codeforces.com/contest/2267/problem/C) (Round 1123, Div. 2) — `codeforces/1123_div2/2267c.py`
- CF 2272A — [Maximize One MEX](https://codeforces.com/contest/2272/problem/A) (Round 1130, Div. 2) — `codeforces/1130_div2/2272a.py`
- CF 2272B — [Frogs Jump](https://codeforces.com/contest/2272/problem/B) (Round 1130, Div. 2) — `codeforces/1130_div2/2272b.py`
- CF 2272C — [Yet Another Black Cell Problem](https://codeforces.com/contest/2272/problem/C) (Round 1130, Div. 2) — `codeforces/1130_div2/2272c.py`
- CF 2274A — [The Projections of Paco](https://codeforces.com/contest/2274/problem/A) (Round 1127, Div. 2) — `codeforces/1127_div2/2274a.py`
- CF 2274B — [Prefix](https://codeforces.com/contest/2274/problem/B) (Round 1127, Div. 2) — `codeforces/1127_div2/2274b.py`
- CF 2275A — [In Search of Convenience](https://codeforces.com/contest/2275/problem/A) (Round 1125, Div. 3) — `codeforces/1125_div3/2275a.py`
- CF 2275B — [Did Not Go to Print](https://codeforces.com/contest/2275/problem/B) (Round 1125, Div. 3) — `codeforces/1125_div3/2275b.py`
- CF 2275C — [Unrequited Love](https://codeforces.com/contest/2275/problem/C) (Round 1125, Div. 3) — `codeforces/1125_div3/2275c.py`
- CF 2275D — [Precision Alignment](https://codeforces.com/contest/2275/problem/D) (Round 1125, Div. 3) — `codeforces/1125_div3/2275d.py`
- CF 2276A — [Perfect Sandwiches](https://codeforces.com/contest/2276/problem/A) (Educational Round 195) — `codeforces/educative_195/2276a.py`
- CF 2276B — [Replace and Compress](https://codeforces.com/contest/2276/problem/B) (Educational Round 195) — `codeforces/educative_195/2276b.py`
- CF 2276C — [Subarrays](https://codeforces.com/contest/2276/problem/C) (Educational Round 195) — `codeforces/educative_195/2276c.py`
- CF 2276D — [Caveman](https://codeforces.com/contest/2276/problem/D) (Educational Round 195) — `codeforces/educative_195/2276d.py`
- CF 2278A — [Fraction and Six](https://codeforces.com/contest/2278/problem/A) (Round 1131, Div. 3, virtual) — `codeforces/unrated/1131_div3/2278a.py`
- CF 2278B — [Stakes and Shapes](https://codeforces.com/contest/2278/problem/B) (Round 1131, Div. 3, virtual) — `codeforces/unrated/1131_div3/2278b.py`
- CF 2278C — [Math and Physics](https://codeforces.com/contest/2278/problem/C) (Round 1131, Div. 3, virtual) — `codeforces/unrated/1131_div3/2278c.py`
- CF 2278D — [Lock and Unlock](https://codeforces.com/contest/2278/problem/D) (Round 1131, Div. 3, virtual) — `codeforces/unrated/1131_div3/2278d.py`
- CF 2278E — [Swap and Negate](https://codeforces.com/contest/2278/problem/E) (Round 1131, Div. 3, virtual, upsolved) — `codeforces/unrated/1131_div3/2278e.py`
- CF 2283A — [Numbers on the Board](https://codeforces.com/contest/2283/problem/A) (Educational Round 196) — `codeforces/educative_196/2283a.py`
- CF 2283B — [Rhythmic String](https://codeforces.com/contest/2283/problem/B) (Educational Round 196) — `codeforces/educative_196/2283b.py`
- CF 2283C — [Big XOR](https://codeforces.com/contest/2283/problem/C) (Educational Round 196) — `codeforces/educative_196/2283c.py`
- CF 2283D — [Black, Gray and White](https://codeforces.com/contest/2283/problem/D) (Educational Round 196) — `codeforces/educative_196/2283d.py`
- CF 2284A1 — [15K4JR3B (Easy Version)](https://codeforces.com/contest/2284/problem/A1) (Round 1132, Div. 2) — `codeforces/1132_div2/2284a_1.py`
- CF 2284A2 — [15K4JR3B (Hard Version)](https://codeforces.com/contest/2284/problem/A2) (Round 1132, Div. 2) — `codeforces/1132_div2/2284a_2.py`
- CF 2284B — [Introduction to the Niche Internet](https://codeforces.com/contest/2284/problem/B) (Round 1132, Div. 2) — `codeforces/1132_div2/2284b.py`
- CF 2284C1 — [Disgusting + GCD (Constructive Version)](https://codeforces.com/contest/2284/problem/C1) (Round 1132, Div. 2) — `codeforces/1132_div2/2284c_1.py`
- CF 2284C2 — [Disgusting + GCD (Checker Version)](https://codeforces.com/contest/2284/problem/C2) (Round 1132, Div. 2) — `codeforces/1132_div2/2284c_2.py`
- CF 2289A — [Problem from Dolgoderevenskoye](https://codeforces.com/contest/2289/problem/A) (Round 1137, Div. 2) — `codeforces/1137_div2/2289a.py`
- CF 2289B — [Problem from Chebarkul](https://codeforces.com/contest/2289/problem/B) (Round 1137, Div. 2) — `codeforces/1137_div2/2289b.py`
- CF 2289C — [Problem from Ust-Katav](https://codeforces.com/contest/2289/problem/C) (Round 1137, Div. 2) — `codeforces/1137_div2/2289c.py`
- CF 2290A — [Three Piles](https://codeforces.com/contest/2290/problem/A) (Round 1134, Div. 4, virtual) — `codeforces/unrated/1134_div4/2290a.py`
- CF 2290B — [Stubborn Pen](https://codeforces.com/contest/2290/problem/B) (Round 1134, Div. 4, virtual) — `codeforces/unrated/1134_div4/2290b.py`
- CF 2290C — [Books on a Shelf](https://codeforces.com/contest/2290/problem/C) (Round 1134, Div. 4, virtual) — `codeforces/unrated/1134_div4/2290c.py`
- CF 2290D — [Letters Down](https://codeforces.com/contest/2290/problem/D) (Round 1134, Div. 4, virtual) — `codeforces/unrated/1134_div4/2290d.py`
- CF 2290E — [Avalanche](https://codeforces.com/contest/2290/problem/E) (Round 1134, Div. 4, virtual) — `codeforces/unrated/1134_div4/2290e.py`
- CF 2290F — [Value Counters](https://codeforces.com/contest/2290/problem/F) (Round 1134, Div. 4, virtual, upsolved) — `codeforces/unrated/1134_div4/2290f.py`
- CF 2290G1 — [Lakeside Trail (Easy Version)](https://codeforces.com/contest/2290/problem/G1) (Round 1134, Div. 4, virtual) — `codeforces/unrated/1134_div4/2290g_1.py`
- CF 2294A — [Domino String](https://codeforces.com/contest/2294/problem/A) (Round 1139, Div. 2) — `codeforces/1139_div2/2294a.py`
- CF 2294B — [Koshary II](https://codeforces.com/contest/2294/problem/B) (Round 1139, Div. 2) — `codeforces/1139_div2/2294b.py`
- CF 2294C — [Double Split Experiment](https://codeforces.com/contest/2294/problem/C) (Round 1139, Div. 2) — `codeforces/1139_div2/2294c.py`
- CF 2294D — [Drama](https://codeforces.com/contest/2294/problem/D) (Round 1139, Div. 2) — `codeforces/1139_div2/2294d.py`

### Design

- LC 146 — [LRU Cache](https://leetcode.com/problems/lru-cache/) (Medium) — `design/lru_cache.py`, `design/lru_cache_dict.py`
- LC 155 — [Min Stack](https://leetcode.com/problems/min-stack/) (Medium) — `design/min_stack.py`
- LC 208 — [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) (Medium) — `design/trie.py`
- LC 295 — [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) (Hard) — `design/median_of_stream.py`
- LC 346 — [Moving Average from Data Stream](https://leetcode.com/problems/moving-average-from-data-stream/) (Easy, Premium) — `design/moving_averages.py`
- LC 380 — [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) (Medium) — `design/random_set.py`
- LC 381 — [Insert Delete GetRandom O(1) - Duplicates allowed](https://leetcode.com/problems/insert-delete-getrandom-o1-duplicates-allowed/) (Hard) — `design/random_set_duplicate.py`
- LC 480 — [Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) (Hard) — `design/sliding_window_median.py`
- LC 609 — [Find Duplicate File in System](https://leetcode.com/problems/find-duplicate-file-in-system/) (Medium) — `design/find_duplicative_files.py`
- LC 981 — [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) (Medium) — `design/time_based_kv.py`
- LC 1236 — [Web Crawler](https://leetcode.com/problems/web-crawler/) (Medium, Premium) — `design/web_crawler.py`
- LC 1242 — [Web Crawler Multithreaded](https://leetcode.com/problems/web-crawler-multithreaded/) (Medium, Premium) — `design/web_crawler_multithreading.py`
- LC 1472 — [Design Browser History](https://leetcode.com/problems/design-browser-history/) (Medium) — `design/browser_history.py`
- LC 1756 — [Design Most Recently Used Queue](https://leetcode.com/problems/design-most-recently-used-queue/) (Medium, Premium) — `design/most_recent_queue.py`
- LC 2034 — [Stock Price Fluctuation](https://leetcode.com/problems/stock-price-fluctuation/) (Medium) — `design/stock_price.py`

### Dynamic Programming

- LC 62 — [Unique Paths](https://leetcode.com/problems/unique-paths/) (Medium) — `dp/unique_paths_1.py`
- LC 64 — [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) (Medium) — `dp/minimal_path_sum.py`
- LC 70 — [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) (Easy) — `dp/climb_stairs.py`
- LC 123 — [Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) (Hard) — `dp/best_buy_and_sell_stocks_3.py`
- LC 188 — [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) (Hard) — `dp/best_buy_and_sell_stocks_4.py`
- LC 309 — [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) (Medium) — `dp/best_buy_sell_stocks_cooldown.py`
- LC 322 — [Coin Change](https://leetcode.com/problems/coin-change/) (Medium) — `dp/coin_change.py`
- LC 494 — [Target Sum](https://leetcode.com/problems/target-sum/) (Medium) — `dp/target_sum.py`
- LC 518 — [Coin Change II](https://leetcode.com/problems/coin-change-ii/) (Medium) — `dp/coin_change_2.py`
- LC 714 — [Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) (Medium) — `dp/max_profit_with_transaction_fee.py`
- LC 2291 — [Maximum Profit From Trading Stocks](https://leetcode.com/problems/maximum-profit-from-trading-stocks/) (Medium, Premium) — `dp/max_profit_trading_stocks.py`
- HR — [Unbounded Knapsack](https://www.hackerrank.com/challenges/unbounded-knapsack/problem) (Medium) — `dp/hr_unbounded_knapsack.py`

### Graphs

- LC 133 — [Clone Graph](https://leetcode.com/problems/clone-graph/) (Medium) — `graphs/clone_graph.py`
- LC 2360 — [Longest Cycle in a Graph](https://leetcode.com/problems/longest-cycle-in-a-graph/) (Hard) — `graphs/longest_cycle_graph.py`

### Greedy

- LC 56 — [Merge Intervals](https://leetcode.com/problems/merge-intervals/) (Medium) — `greedy/merge_intervals.py`
- LC 121 — [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) (Easy) — `greedy/buy_and_sell_stock.py`
- LC 122 — [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) (Medium) — `greedy/buy_and_sell_stock_2.py`
- LC 202 — [Happy Number](https://leetcode.com/problems/happy-number/) (Easy) — `greedy/happy_number.py`
- LC 781 — [Rabbits in Forest](https://leetcode.com/problems/rabbits-in-forest/) (Medium) — `greedy/count_rabbits.py`
- LC 1094 — [Car Pooling](https://leetcode.com/problems/car-pooling/) (Medium) — `greedy/car_polling.py`
- LC 1665 — [Minimum Initial Energy to Finish Tasks](https://leetcode.com/problems/minimum-initial-energy-to-finish-tasks/) (Hard) — `greedy/minimal_energy.py`
- LC 2457 — [Minimum Addition to Make Integer Beautiful](https://leetcode.com/problems/minimum-addition-to-make-integer-beautiful/) (Medium) — `greedy/min_added_to_beauty.py`
- HR — [Stock Maximize](https://www.hackerrank.com/challenges/stockmax/problem) (Medium) — `greedy/hr_multiple_buy_one_sell.py`

### Heaps

- LC 239 — [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) (Hard) — `heaps/max_sliding_window.py`
- LC 347 — [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) (Medium) — `heaps/top_k_freq.py`
- LC 1086 — [High Five](https://leetcode.com/problems/high-five/) (Easy, Premium) — `heaps/high_five.py`

### Linked Lists

- LC 83 — [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) (Easy) — `linked_lists/remove_duplicates_sorted.py`
- LC 138 — [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) (Medium) — `linked_lists/copy_list_with_random_pointer.py`

### Math

- LC 204 — [Count Primes](https://leetcode.com/problems/count-primes/) (Medium) — `math/count_primes.py`
- LC 258 — [Add Digits](https://leetcode.com/problems/add-digits/) (Easy) — `math/add_digits.py`

### Stacks

- LC 150 — [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) (Medium) — `stacks/reverse_polish_notation.py`
- LC 739 — [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) (Medium) — `stacks/daily_temperature.py`
- LC 1106 — [Parsing A Boolean Expression](https://leetcode.com/problems/parsing-a-boolean-expression/) (Hard) — `stacks/parsing_boolean_expr.py`
- LC 1249 — [Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) (Medium) — `stacks/remove_brackets.py`

### Strings

- LC 9 — [Palindrome Number](https://leetcode.com/problems/palindrome-number/) (Easy) — `strings/palindrome.py`
- LC 17 — [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) (Medium) — `strings/letter_combinatorics_phn.py`
- LC 43 — [Multiply Strings](https://leetcode.com/problems/multiply-strings/) (Medium) — `strings/multiply_string.py`
- LC 49 — [Group Anagrams](https://leetcode.com/problems/group-anagrams/) (Medium) — `strings/group_anagrams.py`
- LC 68 — [Text Justification](https://leetcode.com/problems/text-justification/) (Hard) — `strings/text_justification.py`
- LC 271 — [Encode and Decode Strings](https://leetcode.com/problems/encode-and-decode-strings/) (Medium, Premium) — `strings/encode_decode.py`
- LC 394 — [Decode String](https://leetcode.com/problems/decode-string/) (Medium) — `strings/decode_strings.py`
- LC 415 — [Add Strings](https://leetcode.com/problems/add-strings/) (Easy) — `strings/add_strings.py`
- LC 443 — [String Compression](https://leetcode.com/problems/string-compression/) (Medium) — `strings/compress_string.py`
- LC 541 — [Reverse String II](https://leetcode.com/problems/reverse-string-ii/) (Easy) — `strings/reverse_string_k.py`
- LC 567 — [Permutation in String](https://leetcode.com/problems/permutation-in-string/) (Medium) — `strings/permutations_in_strings.py`
- LC 648 — [Replace Words](https://leetcode.com/problems/replace-words/) (Medium) — `strings/replace_word.py`
- LC 929 — [Unique Email Addresses](https://leetcode.com/problems/unique-email-addresses/) (Easy) — `strings/unique_strings.py`
- LC 1078 — [Occurrences After Bigram](https://leetcode.com/problems/occurrences-after-bigram/) (Easy) — `strings/after_bigram.py`
- LC 1087 — [Brace Expansion](https://leetcode.com/problems/brace-expansion/) (Medium, Premium) — `strings/brace_expansion.py`
- LC 1208 — [Get Equal Substrings Within Budget](https://leetcode.com/problems/get-equal-substrings-within-budget/) (Medium) — `strings/budget_replace.py`, `strings/budget_substring_replace.py`
- LC 2288 — [Apply Discount to Prices](https://leetcode.com/problems/apply-discount-to-prices/) (Medium) — `strings/apply_discount.py`
- LC 2390 — [Removing Stars From a String](https://leetcode.com/problems/removing-stars-from-a-string/) (Medium) — `strings/replace_stars.py`
- LC 3167 — [Better Compression of String](https://leetcode.com/problems/better-compression-of-string/) (Medium) — `strings/better_compression.py`
- LC 3751 — [Total Waviness of Numbers in Range I](https://leetcode.com/problems/total-waviness-of-numbers-in-range-i/) (Medium) — `strings/total_waviness_in_range_1.py`

### Trees

- LC 111 — [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) (Easy) — `trees/minimum_depth.py`
- LC 222 — [Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/) (Easy) — `trees/count_complete_tree_nodes.py`
- LC 450 — [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) (Medium) — `trees/detele_node_bst.py`

### Two Pointers

- LC 1 — [Two Sum](https://leetcode.com/problems/two-sum/) (Easy) — `two_pointets/2s_classic.py`, `two_pointets/2s_unorthodox.py`
- LC 11 — [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) (Medium) — `two_pointets/max_area.py`
- LC 15 — [3Sum](https://leetcode.com/problems/3sum/) (Medium) — `two_pointets/3s.py`, `two_pointets/zero_sum_triplets.py`
- LC 16 — [3Sum Closest](https://leetcode.com/problems/3sum-closest/) (Medium) — `two_pointets/closest_triplet_sum.py`
- LC 18 — [4Sum](https://leetcode.com/problems/4sum/) (Medium) — `two_pointets/4s.py`
- LC 26 — [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) (Easy) — `two_pointets/non_duplicate_array.py`
- LC 42 — [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) (Hard) — `two_pointets/trap_water.py`
- LC 75 — [Sort Colors](https://leetcode.com/problems/sort-colors/) (Medium) — `two_pointets/dutch_national_flag.py`
- LC 167 — [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) (Medium) — `two_pointets/two_sum_sorted.py`
- LC 170 — [Two Sum III - Data structure design](https://leetcode.com/problems/two-sum-iii-data-structure-design/) (Easy, Premium) — `two_pointets/two_sum_ds.py`
- LC 259 — [3Sum Smaller](https://leetcode.com/problems/3sum-smaller/) (Medium, Premium) — `two_pointets/triplets_with_smaller_sum.py`
- LC 532 — [K-diff Pairs in an Array](https://leetcode.com/problems/k-diff-pairs-in-an-array/) (Medium) — `two_pointets/k_diff_pairs.py`
- LC 844 — [Backspace String Compare](https://leetcode.com/problems/backspace-string-compare/) (Easy) — `two_pointets/backspaced_strings.py`
- LC 1679 — [Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs/) (Medium) — `two_pointets/k_sum_pairs.py`
- LC 1711 — [Count Good Meals](https://leetcode.com/problems/count-good-meals/) (Medium) — `two_pointets/good_meal_count.py`
- LC 2491 — [Divide Players Into Teams of Equal Skill](https://leetcode.com/problems/divide-players-into-teams-of-equal-skill/) (Medium) — `two_pointets/divide_players.py`
- LC 2958 — [Length of Longest Subarray With at Most K Frequency](https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/) (Medium) — `two_pointets/longest_subarray_with_k.py`

## License

MIT. See [LICENSE](./LICENSE).
