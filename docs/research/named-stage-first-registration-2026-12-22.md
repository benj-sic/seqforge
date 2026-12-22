# Registration: does a named life stage now come before one inferred from an age?

Dated 2026-12-22, and committed before any model read these studies. **This note fixes the studies,
the right answers, the measures and the targets for a test of two wordings of one instruction. It
holds no result.**

## Why

[The re-run under the life-stage rule](life-stage-rule-rerun-2026-12-21.md) found that writers also
applied the rule where the text names a stage: "old female rats" became `adult`. The wording was
changed so that a named stage comes first. That note rules out testing the change on the same 50
studies, so this test uses 16 that no run has read.

- **Previous wording:** reading kind `2026.12.1`, at commit `da8f146f`.
- **New wording:** reading kind `2026.12.2`, at commit `df3f8490`. The code differs only in this
  instruction and the version.

## The studies and the right answers

**Thirteen name a stage and give an age**, all in their GEO records. The stages
below are the records' own words, read by the model that wrote this note. No person has checked them.

| Study | Stage by age |
| --- | --- |
| GSE207848 | 4 weeks young, 90 weeks aged |
| GSE227004 | 10 weeks young, 1 year old |
| GSE239316 | 6 months young, 24 months aged |
| GSE253849 | adult, in every sample |
| GSE255551 | 6 months young, 28 months old |
| GSE263427 | 2 to 3 months young, 22 to 24 months aged |
| GSE267091 | 8 to 12 weeks young, 22 to 24 months aged |
| GSE267529 | 4 months young, 25 months old |
| GSE290570 | 6 months young, 20 to 21 months aged |
| GSE293686 | adult, in every sample |
| GSE299877 | 119 and 129 days young, 574 to 668 days old |
| GSE312430 | 8 months young, 22 months old |
| GSE319463 | adult, in every sample |

**Three give an age and name no stage for the sequenced animals**, in the records or the paper:
GSE242153 (9.5 months), GSE248515 (90 days) and GSE272373 (9.5 months).

How they were picked:

- Eleven came from one GEO search: RNA-seq Series of 6 to 24 samples from human, mouse or rat, from
  2024 to June 2026, with a paper. They were read in the order of the SHA-256 of their accessions, and
  the first twelve whose every sample names a stage and gives an age were kept. One, GSE291215, was
  then dropped, since its "5 days" is a time after infection.
- Five are spares of the [standard set](https://github.com/liuhlab/seqforge/tree/main/evals/standard-set):
  GSE207848, GSE242153, GSE248515, GSE267091 and GSE272373.

The bounding job also kept a sister Series for GSE227004 and for GSE253849. The local store does not
hold those two, so both studies are read from the picked Series alone, under both wordings.

## What is run

`gpt-6-sol` and `gpt-6-luna` each read the 16 studies twice under each wording: 128 readings. The
settings and the closed questions' model are those of the
[first registration](writer-cost-pilot-registration-2026-12-21.md).

## What is measured

A sample's stage is **kept** when its `development_stage` text holds the right word: `young`, `adult`,
or, for the old, any of `old`, `aged` or `elderly`. A share is the mean over samples, then over the two
replicates, then over studies.

1. **The named stage is kept.** Target: 90% or more under the new wording, for each writer, over the 13.
2. **The new wording is why.** Target: a higher share than under the previous wording, for each writer.
   If the previous wording already keeps nearly all, this cannot be shown.
3. **Gaps are still filled.** Target: a gap in 10% of samples or less under the new wording, for each
   writer, over the 3.

The new wording passes if targets 1 and 3 hold for both writers. Also reported, with no target: how
often a kept stage is quoted, and `gpt-6-luna` against `gpt-6-sol` over the 16, with no verdict, since
16 studies are too few for one. Failures are reported whatever they show, by study.

## Spend

About $5 is expected. The run stops at $8, the bounds and the judge included.
