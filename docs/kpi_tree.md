# KPI tree: launch attractiveness of the shortlist

## North Star

| Metric | Formula | Value | Source | Owner (role) |
|---|---|---|---|---|
| Launch attractiveness of the shortlist | mean of the ten score values | 1.2813 | outputs/part_c_top10.csv | [[WRITE: role]] |

Arithmetic: (1.9207 + 1.5845 + 1.5521 + 1.3984 + 1.2279 + 1.1946 + 1.0724 + 1.0523 + 0.9229 + 0.8868) / 10 = 12.8126 / 10 = 1.2813

## Influencing metrics

| Metric | Formula | Value | Source | How it moves the North Star | Owner (role) |
|---|---|---|---|---|---|
| Mean z_growth of the shortlist | mean of z_growth, ten rows | 1.5227 | outputs/part_c_top10.csv | [[WRITE: one sentence]] | [[WRITE: role]] |
| Mean z_literacy of the shortlist | mean of z_literacy, ten rows | 1.2624 | outputs/part_c_top10.csv | [[WRITE: one sentence]] | [[WRITE: role]] |
| Mean z_internet of the shortlist | mean of z_internet, ten rows | 0.9782 | outputs/part_c_top10.csv | [[WRITE: one sentence]] | [[WRITE: role]] |

Check: 0.40 × 1.5227 + 0.30 × 1.2624 + 0.30 × 0.9782 = 0.6091 + 0.3787 + 0.2935 = 1.2813, which equals the North Star.

Why raising the Tier-2 pool means (growth 11.3003, literacy 75.5271, internet 27.3951) would not raise the North Star: [[WRITE: one sentence using the idea that z-scores are centred on the pool means]]

## Guardrails

| Metric | Formula | Current value | Source | How pushing the North Star could damage it | Owner (role) |
|---|---|---|---|---|---|
| Tier-2 mean income per person | tier2_mean_income_inr | INR 85338.1682 | outputs/part_a_results.txt | [[WRITE: one sentence]] | [[WRITE: role]] |
| Share of imputed internet values | blank_internet / economy_rows = 14 / 246 | 0.0569 (5.69%) | outputs/part_a_results.txt | [[WRITE: one sentence]] | [[WRITE: role]] |
| Districts lost to the join | economy_only_rows | 10 | outputs/part_a_results.txt | [[WRITE: one sentence]] | [[WRITE: role]] |
| Districts lost to the zero-population rule | inner_merge_rows − rows_after_dropping_zero_population = 236 − 234 | 2 | outputs/part_a_results.txt | [[WRITE: one sentence]] | [[WRITE: role]] |

## Type of analysis

[[WRITE: one sentence: is this tree descriptive, predictive or prescriptive, and what does Part C add?]]
