# Repair shop

One fault at a time. A repair is finished only when it passes tests its author did not write.

| Step | What happens | Who |
|---|---|---|
| 1. Name the fault | Pass marks are saved before any code changes | Claude |
| 2. Repair | On a branch. The live version is untouched | Claude |
| 3. Freeze | The repair is saved and its commit id recorded | Claude |
| 4. Hidden cases | Written by a seat that has not seen the repair, and opened only after the freeze | A different seat |
| 5. Decide | Merge, or go back to step 2 | Dr. Agarwal |

If the hidden cases fail, they stay on the record. The next attempt needs new hidden cases, because the old ones are no longer hidden.

## Test for relevance

Passing a test is not enough. Each repair must also answer four questions:

| Question | How it is answered |
|---|---|
| Is it real? | The fault is tied to an event that has happened, with its source |
| Is it the repair? | Switch the repair off. The catch rate must fall by 40 points or more |
| Does it do harm? | Over 12 runs, no check that always passed may start to fail |
| Is it useful? | A person who runs a team reads the alert and says what they would look at first. Only people can answer this |

All data is invented. A pass does not show that DriftGuard finds real drift or reduces breaches.

Run a file of cases: `python validation/repair_shop/run_cases.py validation/repair_shop/cases/FILE.json`
