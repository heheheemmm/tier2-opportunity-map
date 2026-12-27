# India Tier-2 Opportunity Map

Decision Pack for the domain Consumer Brand Market Expansion (India). It scores the Tier-2 districts of a synthetic dataset and shortlists ten for a consumer-brand launch.

## Run order

Run everything from the repository root (Python 3.9 or newer).

```
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The first script writes the raw files to data/ (not committed). The other three write every file in outputs/.

## Fingerprint

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Why each cleaning rule is reasonable

1. Exact duplicate rows are dropped (12 rows): [[WRITE: why a duplicate is dropped]]
2. Defects are counted before anything is changed: [[WRITE: why counting comes first]]
3. State spellings are standardised (19 spellings become 12 states): [[WRITE: what goes wrong in a state table otherwise]]
4. Literacy above 100 is replaced by the median of the valid values, 75.4000 (3 cells): [[WRITE: why replace, and why the median]]
5. Blank internet and smartphone shares are filled with the column means, 27.9530 and 25.1102 (14 and 11 cells): [[WRITE: why a blank is kept and filled while a duplicate is dropped]]
6. The two tables are joined with an inner join (236 rows; 10 economy rows have no match): [[WRITE: why unmatched districts cannot be scored]]
7. Districts with a 2021 population of 0 are dropped (2 rows): [[WRITE: why 0 is not a real value and what growth would become]]
8. growth_pct is the percentage change from population_2011 to population_2021: [[WRITE: why a percentage and not a head count]]
9. Only Tier-2 districts are analysed (107 districts): [[WRITE: why this matches the decision]]

Values computed before they were used to replace anything: the literacy median 75.4000, the internet mean 27.9530 and the smartphone mean 25.1102.

## Where the answers are

- Part A: outputs/part_a_results.txt, docs/kpi_tree.md, docs/data_dictionary.md
- Part B: outputs/part_b_results.txt, outputs/part_b_state_table.csv, outputs/part_b_correlation.csv, docs/part_b_findings.md
- Part C: outputs/part_c_results.txt, outputs/part_c_top10.csv, docs/part_c_findings.md
- Part D: agent/agent_spec.md, agent/grounding_pack.md, agent/baseline_run.md, agent/run_1.md, agent/verification_log.md, docs/chart_spec.md, docs/executive_memo.md

## AI assistance

An AI assistant (Claude) drafted code/part_a.py, code/part_b.py and code/part_c.py. It also set up the layout of the Markdown files and copied values from outputs/ into their tables. generate_data.py and helpers.py are the provided files, unchanged.
[[WRITE: confirm in one or two sentences what you ran, checked and wrote yourself]]
