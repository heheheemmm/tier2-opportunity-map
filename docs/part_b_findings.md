# Part B findings

Sources: outputs/part_b_results.txt, outputs/part_b_state_table.csv, outputs/part_b_correlation.csv.

## (a) Leading states

| Indicator | Top state | Value (percent) |
|---|---|---|
| Growth | Tamil Nadu | 15.7766 |
| Literacy | Tamil Nadu | 81.8444 |
| Internet use | Kerala | 46.9667 |

[[WRITE: what this says about whether one state dominates]]

## (b) The overlapping pair

internet_users_pct & per_capita_income_inr: correlation 0.8077, above the 0.70 warning level. It is the only such pair.

[[WRITE: which indicator gets no weight, why, and what would go wrong if both were weighted]]

## (c) Indicators that are close to independent

| Pair | Correlation |
|---|---|
| Growth and literacy | 0.1664 |
| Growth and internet use | -0.0237 |
| Literacy and internet use | 0.4018 |

[[WRITE: which are close to independent, which is only moderately related, and why independence is useful]]

## (d) A lurking variable

[[WRITE: one sentence naming a variable that could raise both literacy and internet use]]

## (e) A limitation of district averages

[[WRITE: one limitation of using an average for the shoppers the brand would reach]]
