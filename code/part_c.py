"""Part C: launch score, shortlist and weight-sensitivity check.
Run from the repository root: python3 code/part_c.py"""
import sys
sys.path.insert(0, ".")
from helpers import count_distinct
from part_a import build_tier2_pool, write_results

CRITERIA = {"z_growth": "growth_pct", "z_literacy": "literacy_pct", "z_internet": "internet_users_pct"}
BASE = (0.40, 0.30, 0.30)                      # (w_growth, w_literacy, w_internet)
ALTERNATIVES = {"growth": (0.60, 0.20, 0.20),
                "literacy": (0.20, 0.50, 0.30),
                "digital": (0.25, 0.25, 0.50)}


def rank_with(df, weights):
    """Return a copy of df with a score column, best district first."""
    out = df.copy()
    out["score"] = (weights[0] * out["z_growth"] + weights[1] * out["z_literacy"]
                    + weights[2] * out["z_internet"])
    return out.sort_values(by="score", ascending=False)


if __name__ == "__main__":
    tier2, _, _ = build_tier2_pool()

    # C.1 z-scores across the Tier-2 pool (pandas std, no arguments), then the base score
    for z, col in CRITERIA.items():
        tier2[z] = (tier2[col] - tier2[col].mean()) / tier2[col].std()
    ranked = rank_with(tier2, BASE)
    top10 = ranked.head(10)
    top10[["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]].to_csv(
        "outputs/part_c_top10.csv", index=False, float_format="%.4f")

    r = {}
    for n in (1, 2, 3, 10):
        r["rank_" + str(n) + "_district_id"] = int(ranked["district_id"].iloc[n - 1])
        r["rank_" + str(n) + "_score"] = float(ranked["score"].iloc[n - 1])
    r["rank_11_score"] = float(ranked["score"].iloc[10])

    # C.2 how many of the base ten survive each alternative weight set
    base_ids = set(top10["district_id"])
    stable = set(base_ids)
    for name, weights in ALTERNATIVES.items():
        alt_ids = set(rank_with(tier2, weights).head(10)["district_id"])
        r["overlap_with_base_" + name] = len(base_ids & alt_ids)
        stable = stable & alt_ids
        print(name, "drops from the base ten:", sorted(int(i) for i in base_ids - alt_ids))
    r["stable_in_all_four_count"] = len(stable)
    r["stable_in_all_four_ids"] = "; ".join(str(int(i)) for i in sorted(stable)) if stable else "none"
    r["top10_states_distinct"] = count_distinct(top10["state"])
    write_results("outputs/part_c_results.txt", r)
