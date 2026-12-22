# sol and luna again, once the instructions name the life-stage rule

Dated 2026-12-21. **The rule does what it says: `gpt-6-luna` now leaves `development_stage` as a gap
in 5.4% of samples whose reading gives an age, against 36.0% before. It also has a side effect: some
studies whose text names a stage, such as "old", now get "adult" inferred from the age. `gpt-6-luna`
is still not shown to be non-inferior to `gpt-6-sol` within 5 points: the result is inconclusive on
both counts. The run paid $6.83.**

The measures were [registered](life-stage-rule-rerun-registration-2026-12-21.md) in commit `da8f146f`,
which is also the code both arms ran. **This is not an independent test**, because the fault was found
on these same 50 studies.

Evidence class: everything here is **measured** in one run on one laptop, unless a line says
**exploratory**. The reference is a model, so agreement with it is not correctness. The whole output
of `study compare`, with the figures per study and the gateway meter ids, is
[`compare.json`](life-stage-rule-rerun-2026-12-21/compare.json), SHA-256
`3e41ba98b65f12fdf5f9bd7eb38ec1e9a679383a84f03bc36644fff1dbc480f0`.

## The registered measures

| Measure | Old instructions | New instructions | Hypothesis | Held |
| --- | --- | --- | --- | --- |
| Stage left as a gap where an age is given, `luna` | 36.0% | 5.4% | 10% or less | Yes |
| The same, `sol` | 8.1% | 4.2% | None | |
| Strict excess from `development_stage`, points | 2.2 | 0.2 | Below 1.0 | Yes |
| Strict excess over the other 14 labels, points | 4.6 | 4.4 | Within 1 of 4.6 | Yes |

The headline figures, in points, over all 50 studies:

| Count | `sol` against itself | `luna` against `sol` | Excess | Interval | Reading | Excess before |
| --- | --- | --- | --- | --- | --- | --- |
| Strict | 5.7 | 10.0 | 4.3 | 2.7 to 6.1 | Inconclusive | 6.4 (4.9 to 8.1) |
| In meaning | 4.0 | 7.9 | 3.9 | 2.4 to 5.6 | Inconclusive | 5.7 (4.4 to 7.2) |

Nearly all of the fall in the strict excess, 1.9 of 2.1 points, is in `development_stage`. Every request
was asked afresh, so the change also holds the writers' run-to-run noise.

## The side effect

This section is **exploratory**. It was looked at because fewer stages were quoted than before.

The rule is written for text that names no stage, and the writers also use it where one is named. The
share of samples whose stage is quoted from words that name one fell from 50.0% to 34.8% for `sol` and
from 49.3% to 33.3% for `luna`, by a word filter that is only approximate.

- **Some values got worse.** In GSE100021 the text says "old female rats". Both writers gave `old`
  before, as the standard set's own reading does. Both now give `adult`, from an age of 28 months.
  [A later test](named-stage-first-2026-12-22.md) found that the reading format's own example treats
  "old" as an age, so whether this is worse is undecided.
- **Some only lost their quote.** In GSE235532 `sol` quoted "the adult fly brain" for `adult`, and now
  infers `adult` from the ages.
- **Some values got better.** In GSE112068 `sol` gave "16 weeks gestation" as the stage, and now gives
  `fetal`, as the standard set's own reading does.

So part of the better agreement comes from both writers making the same inference, which does not make
it right. The instructions need to say that a stage the text names comes first. By the registration
that change is not tested on these studies again, so it needs studies that no run has read.

## Cost and endings

| Arm | Writer | Closed questions | Total per study | Settled, of 100 readings | Unsettled |
| --- | --- | --- | --- | --- | --- |
| `sol` | $0.0633 | $0.0072 | $0.0704 | 45 | 55 |
| `luna` | $0.0039 | $0.0066 | $0.0105 | 63 | 37 |

Costs are without the prompt-cache discount. No reading was refused or left unfinished, and the
gateway recorded no error. The second replicate of `sol` sent 51 writer requests for its 50 studies.

## What is left

- `luna` differs from `sol` most on GSE335500, by 33 points: on cell type, cell line, genotype, strain
  and dose, in all 12 samples.
- No person has judged any claim that differs, before or after the rule.
- The standard set's committed job readings are from the old version, and were not written again.
