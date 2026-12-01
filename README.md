# New lower bounds for maximum B_3 sets in {0,1}^n (OEIS A396704)

**Problem.** A set S of vectors in {0,1}^n is a *B_3 set* if all sums a+b+c (a, b, c in S, not necessarily distinct; vectors added componentwise as ordinary integers, so sums lie in {0,1,2,3}^n) are distinct for distinct multisets {a,b,c}. OEIS [A396704](https://oeis.org/A396704) gives the maximum size; it is the B_3 analogue of A309370.

**Previous records.** A396704 lists a(0..6) exactly and the lower bounds a(7) >= 16, a(8) >= 19. The witness repository linked from the entry ([willblair0708/verified-combinatorics/b3-binary](https://github.com/willblair0708/verified-combinatorics/tree/main/b3-binary), June 2026) also holds sets of sizes 23, 28, 36, 46 for n = 9, 10, 11, 12. We found no larger published sets (checked 2026-12-01: OEIS entry and its history, that repository).

**New lower bounds.**

| n | previous best | new | gain |
|---|---|---|---|
| 9 | 23 | **24** | +1 |
| 10 | 28 | **30** | +2 |
| 11 | 36 | **39** | +3 |
| 12 | 46 | **47** | +1 |

n = 7 and n = 8 were not improved (searches for 17 and 20 got stuck at 1-2 colliding pairs).

**Files.** b3_n<n>_size<k>.txt: one vector per line, written as an integer whose bit i is coordinate i. verify.py (Python, standard library) checks each set two ways: distinct coordinate tuples of all multiset sums, and distinct base-4 encodings (no carries occur since digits are at most 3). verify2.js (Node.js) is an independent third check. Run: python verify.py, node verify2.js (each takes seconds).

**How it was found.** Computer search run by an AI coding agent (Claude Code): tabu search at fixed size k minimising the number of colliding pairs of triple sums, removing an element chosen with probability proportional to its collisions and inserting the best non-tabu vector of {0,1}^n; each success raised k by one.
