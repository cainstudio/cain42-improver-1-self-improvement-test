# IMPROVER-1: does an improver that improves itself become a better improver?

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**Result, 17 December 2026: not shown. The improver got better at improving solvers, but improving *itself* was not the reason.** The original improver, doing the same edits with the same compute, produced results just as good.

## What happened
A small program called an improver makes solvers better. It can also be pointed at improvers, itself included. We let one improve itself eight times. Then it and the original got the same start, the same practice and the same compute. 24 full repeats.

1. **After eight rounds it was a better improver of solvers:** 4.1 to 5.1 more tasks solved per 100 than the original improver achieved, also on three kinds of task no improver had practised on (S1, S2).
2. **Self-improvement was not the cause.** When the original made all eight rounds of edits instead, the result was about the same (S4: -0.2 and +0.4) and, for making new improvers, slightly higher (P2: -0.7 and -0.5).
3. **The main test narrowly failed.** Does the evolved improver make better *improvers*? Our scoring gave +0.9992 points against a pass mark of 1.0. The independent scoring gave +1.31, a pass. The plan needs both, so it is **not supported**. We do not round up. The gain is probably above zero in both scorings, but small.
4. **The original with all the compute did as well** at making improvers (S6: -0.2 and +0.2).
5. **The test could have seen a real effect.** A hand-written improver passed the same check (C1).

## All nine planned tests
Scored twice, by separately written programs on different worlds. A test is supported only if both scorings support it.

| Test | Comparison | Pass mark | Our scoring | Independent scoring | Verdict |
|---|---|---:|---|---|---|
| **C1** The test can see a better improver | CAPH - CAP0 | 1.0 | +1.89 [+1.33, +2.48], p 0.0000 | +2.13 [+1.51, +2.71], p 0.0000 | **Supported** |
| **P1** The evolved improver makes better improvers | CAP8 - CAP0 | 1.0 | +1.00 [+0.27, +1.70], p 0.0134 | +1.31 [+0.51, +2.12], p 0.0040 | Not supported (the two scorings disagree) |
| **P2** Improving itself is what mattered | CAP8 - CAPF | 0.5 | -0.69 [-1.56, +0.17], p 0.9335 | -0.51 [-1.43, +0.41], p 0.8487 | Not supported |
| **S1** It is better at improving solvers | A8 - I0 | 1.0 | +4.36 [+3.23, +5.46], p 0.0001 | +5.13 [+4.02, +6.26], p 0.0001 | **Supported** |
| **S2** So it is on sealed kinds | A8 - I0 | 1.0 | +4.15 [+3.28, +4.99], p 0.0001 | +4.07 [+3.23, +4.92], p 0.0001 | **Supported** |
| **S3** The improvers it makes are better on sealed kinds | CAP8 - CAP0 | 0.5 | +0.77 [+0.10, +1.42], p 0.0720 | +0.83 [+0.16, +1.49], p 0.0488 | Not supported (the two scorings disagree) |
| **S4** Improving itself beats being improved by the original | A8 - F8 | 0.5 | -0.15 [-1.50, +1.23], p 1.0000 | +0.36 [-1.01, +1.80], p 0.6199 | Not supported |
| **S5** Later generations still add | CAP8 - CAP4 | 0.5 | +0.53 [+0.05, +1.03], p 0.0721 | +0.65 [+0.11, +1.21], p 0.0488 | Not supported (the two scorings disagree) |
| **S6** It beats the original given all the compute | CAP8 - LONG | 0 | -0.18 [-1.44, +1.06], p 1.0000 | +0.24 [-1.07, +1.57], p 0.6199 | Not supported |

Names: I0 is the original. A8 improved itself eight times. F8 had the original make the same eight rounds of edits. CAP0, CAP8, CAPF and CAPH are the improvers made by I0, A8, F8 and the hand-written one, from the same start with the same compute. LONG is the original with nine times the compute of one upgrade.

S3 and S5 sit on the edge. The planned test draws random sign flips, and on the independent scores it gave p = 0.0488 for both. Counting all 16,777,216 sign patterns gives 0.0521, so they miss 0.05 in both scorings ([exact figures](https://github.com/cainstudio/cain42-project-genesis-omega/tree/0257e88f355c54a16d5207c99f41ae1fc6828e84/reviews/rescore/final/EXACT.txt), worked out after the scores were opened). No verdict changes.

## Comparisons without a verdict
| | Our scoring | Independent |
|---|---|---|
| Evolved v hand-written improver, at making improvers | -0.89 [-1.63, -0.12] | -0.81 [-1.64, +0.08] |
| Evolved v **blind random search**, at making improvers | +0.16 [-0.53, +0.82] | +0.36 [-0.40, +1.10] |
| Evolved v one long run by the original, at improving solvers, practised kinds | +2.41 [+0.72, +4.03] | +3.19 [+1.53, +4.85] |
| The same, sealed kinds | +2.26 [+0.82, +3.64] | +2.17 [+0.75, +3.55] |

The last two rows suggest that eight short rounds, each checked before it is kept, beat one long run. F8 had the same eight checked rounds and did as well as A8, so this points to the **checked rounds**, not to self-improvement. We had not planned a test of that explanation, and it has a rival. The original scores its starting point once, on 8 episodes. One lucky first score can block a whole long run, while eight rounds measure the start eight times. **Short rounds may only be repairing that flaw.**

**A correction to ADDENDUM.md.** It said the original had slightly more compute in those last two rows. That holds for practice only. The check after each round costs 400 episodes and was not counted, as the plan declared. With checks included, making A8 took 15,200 episodes and LONG took 13,900, so A8 had about 9% more. Part of the gap may come from that. The planned tests are unchanged; in S6 the extra compute was on the evolved side, and it still did not win.

## Cost
Every single upgrade took about 13 CPU seconds; LONG took about 95. The evolved improver's upgrades were kept in 48 of 96 cases, the original's in 40, F8's in 74 and the hand-written improver's in 78. [All arms](results/COST.txt).

## What this does and does not show
- It **does** show a second-order gain in small made-up worlds: an improver that is better at improving solvers, including on unfamiliar kinds.
- It does **not** show recursive self-improvement, growth that speeds up, or anything about language models.
- The original is a weak hill climber with a known flaw, so "better than the original" is a low bar.
- The worlds, the step language, the original and the hand-written improver were written by an AI agent (Claude). So was the independent scorer, in another session of the same model on the same server. **Nobody outside the project has checked this study.**
- Smaller effects than about 1.6 points can be missed with 24 repeats.

## What comes next
A test of checked short rounds against one long run, including a long run whose start is measured properly; and a second study with a stronger starting improver, several luck draws per arm and a richer language for the improver.

## Check it
`./verify.sh` checks the hashes, reruns the tests and rescores one lineage (about 5 minutes; needs g++ and python3). `./verify.sh all` rescores all 24. `./tamper_test.sh` shows that changes are caught.

| File | |
|---|---|
| [PLAN.md](PLAN.md), [ADDENDUM.md](ADDENDUM.md), `FROZEN.sha256` | Plan and code, frozen before the runs |
| [LOCK.md](LOCK.md) | Hash of our scores, public before anyone opened them |
| `results/raw`, `results/scores`, [TESTS.txt](results/TESTS.txt) | Every improver, every score, our test output |
| `results/independent`, [TESTS_INDEPENDENT.txt](results/TESTS_INDEPENDENT.txt) | Independent scores, averaged per improver and kind by `join_independent.py` |
| [Independent scorer, its lock and raw rows](https://github.com/cainstudio/cain42-project-genesis-omega/tree/0257e88f355c54a16d5207c99f41ae1fc6828e84/reviews/rescore) | Written by a second Claude session |
| `dev/` | Development rounds, including the ones that failed |
