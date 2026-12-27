# Grounding pack

## Grounding data

Treat these facts as true. The data is synthetic.

| # | Fact | Value | Source |
|---|---|---|---|
| 1 | Tier-2 districts scored | 107 | outputs/part_a_results.txt |
| 2 | Mean growth of the Tier-2 pool, percent | 11.3003 | outputs/part_a_results.txt |
| 3 | Blank internet values filled with the mean, out of 246 rows | 14 | outputs/part_a_results.txt |
| 4 | Districts with indicators but no demographic record | 10 | outputs/part_a_results.txt |
| 5 | Correlation of internet use and income (income gets no weight) | 0.8077 | outputs/part_b_results.txt |
| 6 | Correlation of growth and internet use | -0.0237 | outputs/part_b_results.txt |
| 7 | Ten shortlisted district_ids in rank order | 1225, 1130, 1150, 1146, 1123, 1148, 1210, 1125, 1142, 1167 | outputs/part_c_top10.csv |
| 8 | Rank 1: Jainagar (1225), West Bengal, score | 1.9207 | outputs/part_c_top10.csv |
| 9 | Rank 2: Jaigarh (1130), Tamil Nadu, score | 1.5845 | outputs/part_c_top10.csv |
| 10 | Rank 10: Ramwada (1167), Punjab, score | 0.8868 | outputs/part_c_top10.csv |
| 11 | Score of the eleventh district | 0.7915 | outputs/part_c_results.txt |
| 12 | District_ids stable under all four weightings | 1123, 1130, 1146, 1148, 1150, 1225 | outputs/part_c_results.txt |
| 13 | Base ten still in the top ten: growth, literacy, digital weights | 9, 9, 7 | outputs/part_c_results.txt |
| 14 | States covered by the ten | 5 | outputs/part_c_results.txt |

Score formula: 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet.

## Decision guidelines

1. [[WRITE: how a ranking is read]]
2. [[WRITE: when a difference between two districts counts as real]]
3. [[WRITE: what is never recommended on one number alone]]
4. [[WRITE: how a borderline district is handled]]
