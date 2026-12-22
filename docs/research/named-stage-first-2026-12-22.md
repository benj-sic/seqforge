# The named-stage wording failed its test, and the test's key was in doubt

Dated 2026-12-22. **The new wording fails: `gpt-6-sol` keeps the stage the text names in 53.8% of
samples and `gpt-6-luna` in 50.0%, against a target of 90%. The failures are all studies of young
against old animals. For those, this project's own documents disagree on whether "young" and "old" are
a `development_stage` at all, so the instruction cannot be fixed until that is decided. The test paid
$4.13.**

The studies, the right answers and the targets were
[registered](named-stage-first-registration-2026-12-22.md) in commit `f4190f8c`, before any model read
the studies. Evidence class: **measured** in one run on one laptop, unless a line says **exploratory**.

## The registered measures

| Measure | Writer | Previous wording | New wording | Target | Met |
| --- | --- | --- | --- | --- | --- |
| Named stage kept, 13 studies | `sol` | 26.9% | 53.8% | 90% or more | No |
| | `luna` | 26.9% | 50.0% | 90% or more | No |
| New wording keeps more | `sol` | | +26.9 points | Above 0 | Yes |
| | `luna` | | +23.1 points | Above 0 | Yes |
| Gap where only an age is given, 3 studies | `sol` | 0% | 0% | 10% or less | Yes |
| | `luna` | 0% | 0% | 10% or less | Yes |

Under the new wording a kept stage is nearly always quoted: 51.9 of the 53.8 points for `sol`, and all
50.0 for `luna`.

`luna` against `sol` over the 16 studies, in points of excess disagreement, with no verdict:

| Wording | Strict | In meaning |
| --- | --- | --- |
| Previous | 5.7 (2.9 to 8.6) | 4.2 (2.3 to 6.2) |
| New | 6.5 (3.1 to 10.2) | 5.9 (2.7 to 9.3) |

## Where it fails

This section is **exploratory**.

- **The three studies named "adult" were kept in every sample**, by both writers, under both wordings.
- **The ten studies of young against old were not.** The new wording kept their stage in 40.0% of
  samples for `sol` and 35.0% for `luna`, against 5.0% for both before. Otherwise the writers gave
  `adult` to young and old alike, with a reason such as "Mice aged 4 or 25 months are adults".
- **The new wording is unsteady.** `sol` read GSE227004 as `young` and `old` in one replicate, and as
  `adult` in the other. `luna` did the same with GSE239316 and GSE312430.

## The key was in doubt

The registered key took "young" and "old" as stages. The project's documents support both views:

- **They are ages.** The worked example in [the reading format](../formats/reading.md) is a study of
  young and old mice. It puts `young` and `old` under `age`, and gives every sample the stage `adult`.
- **They are stages.** The standard set's checked reading of GSE241718 gives `young` and `aged` as the
  `development_stage`, and its reading of GSE100021 gives `old`.

This should have been found before the key was registered. By the format's example, most of the answers
counted here as failures are right, and so is the change from `old` to `adult` in GSE100021 that
[the re-run](life-stage-rule-rerun-2026-12-21.md) counted as worse.

The key has one more fault. It has `young` for the 4-week mice of GSE207848, from the GEO record, but the
paper calls them "juvenile", which both writers quoted. Counting that as kept adds 3.8 points to every
share of the first measure, and changes no target's outcome.

## What has to be decided

Whether `development_stage` holds "young" and "old" is a choice for the people who own the format.

- **If they are ages**, the instruction should say so, and the standard set's readings that give them
  as stages should change.
- **If they are stages**, the format's worked example should change, and the instruction should name
  them.

## Run

All 128 readings ended, and the gateway recorded no error. The first replicate of `sol` stopped after 4
of the 16 studies under each wording, because the pass's own ceiling was set too low for the sums the
gateway holds for open calls. A second pass read the other 12. The whole outputs of `study compare`:

- [`compare-previous-wording.json`](named-stage-first-2026-12-22/compare-previous-wording.json), SHA-256
  `88143348980b1bd18b1c360f2b4533f068ea603a2b7a065392d6073811e17707`.
- [`compare-new-wording.json`](named-stage-first-2026-12-22/compare-new-wording.json), SHA-256
  `caf459d3004c1a226089b11e16841506ed35384cd47d1b10858b67993ea851c4`.
