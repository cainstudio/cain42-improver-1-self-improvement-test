# IMPROVER-1: does an improver that improves itself become a better improver?

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**Status: the plan is public and the final runs have not finished. There are no results yet.** They will be published here whatever they show.

A small program called an improver makes solvers better. It can also be pointed at improvers, itself included. Here the original improver and its descendant after eight rounds of improving itself each get the same starting improver, the same practice and the same compute. The study asks which one produces the better result.

- [PLAN.md](PLAN.md): the nine planned tests, their pass marks, the controls and the development numbers
- `FROZEN.sha256`: hashes of the frozen plan and code
- `dev/`: development rounds, including the ones that failed
- [Independent scorer and hidden-seed commitment](https://github.com/cainstudio/cain42-project-genesis-omega/tree/ac47e67/reviews/rescore), written by a second Claude session

An AI agent (Claude) wrote the design, the code, the original improver and the tasks. Nobody outside the project has checked this study.
