# Data dictionary

Counts come from outputs/part_a_results.txt.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| demographics_raw | district_id | District number, the join key | Whole number | [[WRITE: role]] | Unmatched districts: economy_only_rows = 10 have indicators but no demographic record. [[WRITE: effect on the shortlist]] |
| demographics_raw | state | State of the district | One of 12 state names after cleaning | [[WRITE: role]] | Inconsistent spellings: 19 distinct spellings for 12 states. [[WRITE: effect]] |
| demographics_raw | district | District name | Text | [[WRITE: role]] | [[WRITE: one concrete risk of using this column]] |
| demographics_raw | city_tier | Size class of the district | Tier-1, Tier-2, Tier-3 | [[WRITE: role]] | [[WRITE: one concrete risk]] |
| demographics_raw | population_2011 | Population at the first census | People | [[WRITE: role]] | [[WRITE: one concrete risk]] |
| demographics_raw | population_2021 | Simulated 2021 population estimate | People; 0 means not recorded | [[WRITE: role]] | Missing values typed as 0: 2 districts. [[WRITE: effect on growth_pct]] |
| demographics_raw | literacy_pct | Literate share of the population | Percent, 0 to 100 | [[WRITE: role]] | Impossible values above 100: 3 districts, replaced by the median 75.4000. [[WRITE: effect]] |
| demographics_raw | urban_pct | Urban share of the population | Percent, 0 to 100 | [[WRITE: role]] | [[WRITE: one concrete risk]] |
| digital_economy_raw | district_id | District number, the join key | Whole number | [[WRITE: role]] | Unmatched districts: 10 of 246 rows find no demographic record (economy_only_rows = 10). [[WRITE: effect]] |
| digital_economy_raw | per_capita_income_inr | Average income per person per year | INR | [[WRITE: role]] | [[WRITE: one concrete risk; the 0.8077 correlation with internet use is relevant]] |
| digital_economy_raw | internet_users_pct | Share of people using the internet | Percent, 0 to 100 | [[WRITE: role]] | Blank cells: 14 of 246, filled with the mean 27.9530. [[WRITE: effect]] |
| digital_economy_raw | smartphone_users_pct | Share of people using a smartphone | Percent, 0 to 100 | [[WRITE: role]] | Blank cells: 11 of 246, filled with the mean 25.1102. [[WRITE: effect]] |
