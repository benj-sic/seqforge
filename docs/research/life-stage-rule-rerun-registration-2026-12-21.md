# Registration: sol and luna again, once the instructions name the life-stage rule

Dated 2026-12-21, and committed before either arm ran under the changed instructions. **This note
fixes what is measured when `gpt-6-sol` and `gpt-6-luna` read the 50 studies again with one rule added
to the writer's instructions. It holds no result.**

## Why again

[The run on the other 44 studies](luna-on-the-other-44-2026-12-21.md) was registered as the last look
at the two writers under the old instructions, and its result stands. That run showed a fault in the
instructions. They never said whether an age is enough to name a `development_stage`, while the
reading format's own example infers one from an age. This run measures the corrected job, reading
kind `2026.12.1` at commit `01b7ed49`. The rule is the format's, and it names no study.

**This is not an independent test.** The fault was found on these 50 studies, so a better figure here
is partly expected. It can show that the rule does what it says. It cannot confirm `gpt-6-luna` as a
writer: only studies that neither run has read could do that.

## What is run

Both writers, two replicates each, over all 50 studies, each in a new task. The settings, the closed
questions' model, the bounds, the stores, the measures, the judge and the margin of 0.05 are those of
the [first registration](writer-cost-pilot-registration-2026-12-21.md).

## What is measured

1. **Does the rule work?** Over the readings that give an age, the share of samples whose
   `development_stage` is a gap, for each writer. Under the old instructions it was 36.0% for `luna`
   and 8.1% for `sol`. The hypothesis is that `luna`'s share falls to 10% or less.
2. **Do the writers now agree on that label?** The part of the strict excess that comes from
   `development_stage`. It was 2.2 of 6.4 points. The hypothesis is that it falls below 1.0.
3. **Did anything else move?** The strict excess over the other 14 labels. It was 4.6 points. The
   hypothesis is that it stays within 1 point of that, since the rule concerns no other label.
4. **The headline figures.** The excess and its interval, strict and in meaning, over all 50, read by
   the decision table of the [second registration](luna-on-the-other-44-registration-2026-12-21.md).
   They were 6.4 (4.9 to 8.1) and 5.7 (4.4 to 7.2).

All four are reported whatever they show. The instructions are not changed again in response and run
on these studies a third time.

A change between the two runs mixes the effect of the rule with the writers' own run-to-run noise,
because every request is asked afresh.

## Spend

About $7 is expected. The run stops at $10, the judge included.
