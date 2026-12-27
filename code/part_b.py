"""Part B: state-level view of the Tier-2 pool and the correlation check.
Run from the repository root: python3 code/part_b.py"""
import sys
sys.path.insert(0, ".")
import pandas as pd
from part_a import build_tier2_pool, write_results

INDICATORS = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]
LIMIT = 0.70

if __name__ == "__main__":
    tier2, _, _ = build_tier2_pool()
    r = {}

    # B.1 state table
    g = tier2.groupby("state")
    table = pd.DataFrame({"districts": g["district_id"].count(),
                          "mean_growth_pct": g["growth_pct"].mean(),
                          "mean_literacy_pct": g["literacy_pct"].mean(),
                          "mean_internet_pct": g["internet_users_pct"].mean()})
    table = table.sort_values(by="mean_growth_pct", ascending=False)
    table.to_csv("outputs/part_b_state_table.csv", index_label="state", float_format="%.4f")
    r["state_count_tier2"] = len(table)
    for name in ("growth", "literacy", "internet"):
        col = "mean_" + name + "_pct"
        ranked = table.sort_values(by=col, ascending=False)
        r["top_state_by_" + name] = ranked.index[0]
        r["top_state_" + name + "_pct"] = float(ranked[col].iloc[0])

    # B.2 correlation matrix
    corr = tier2[INDICATORS].corr()
    corr.to_csv("outputs/part_b_correlation.csv", index_label="indicator", float_format="%.4f")
    r["corr_growth_literacy"] = float(corr.loc["growth_pct", "literacy_pct"])
    r["corr_growth_internet"] = float(corr.loc["growth_pct", "internet_users_pct"])
    r["corr_literacy_internet"] = float(corr.loc["literacy_pct", "internet_users_pct"])
    r["corr_internet_income"] = float(corr.loc["internet_users_pct", "per_capita_income_inr"])
    r["corr_literacy_income"] = float(corr.loc["literacy_pct", "per_capita_income_inr"])

    # every pair is looked at once: j starts after i
    pairs = []
    for i in range(len(INDICATORS)):
        for j in range(i + 1, len(INDICATORS)):
            if abs(corr.loc[INDICATORS[i], INDICATORS[j]]) > LIMIT:
                pairs.append(INDICATORS[i] + " & " + INDICATORS[j])
    r["pairs_above_0_70"] = "; ".join(pairs) if pairs else "none"
    r["pairs_above_0_70_count"] = len(pairs)
    write_results("outputs/part_b_results.txt", r)
