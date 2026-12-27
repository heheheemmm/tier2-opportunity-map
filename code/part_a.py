"""Part A: load, fingerprint, clean, join and build the Tier-2 pool.
Run from the repository root: python3 code/part_a.py"""
import sys
sys.path.insert(0, ".")
import os
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

STATE_SYNONYMS = {"m.p.": "Madhya Pradesh", "u.p.": "Uttar Pradesh",
                  "tamilnadu": "Tamil Nadu", "w. bengal": "West Bengal"}


def clean_state(text):
    key = text.strip().lower()
    if key in STATE_SYNONYMS:
        return STATE_SYNONYMS[key]
    return key.title()


def write_results(path, results):
    """Write one 'key = value' line per result, in the order given."""
    with open(path, "w") as f:
        for key in results:
            f.write(key + " = " + fmt(results[key]) + "\n")


def fingerprint_lines(demo_raw, econ_raw):
    return ["demographics_raw.csv rows = " + str(len(demo_raw)),
            "digital_economy_raw.csv rows = " + str(len(econ_raw)),
            "sum of population_2011 = " + str(int(demo_raw["population_2011"].sum())),
            "sum of per_capita_income_inr = " + str(int(econ_raw["per_capita_income_inr"].sum()))]


def build_tier2_pool():
    """Apply the pinned cleaning rules in order. Returns (tier2 table, results, fingerprint lines)."""
    demo_raw = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")
    lines = fingerprint_lines(demo_raw, econ)
    r = {}

    # Rule 1: exact duplicates (keep the first occurrence)
    demo = drop_exact_duplicates(demo_raw).copy()
    r["raw_demographic_rows"] = len(demo_raw)
    r["duplicate_rows"] = len(demo_raw) - len(demo)
    r["demographic_rows_after_dedupe"] = len(demo)

    # Rule 2: count the defects before anything is replaced
    r["distinct_state_spellings_before"] = count_distinct(demo["state"])
    impossible = demo["literacy_pct"] > 100
    n_impossible = int(impossible.sum())
    n_zero_pop = int((demo["population_2021"] == 0).sum())
    blank_internet = int(econ["internet_users_pct"].isna().sum())
    blank_smartphone = int(econ["smartphone_users_pct"].isna().sum())

    # Rule 3: standardise the state spelling
    demo["state"] = demo["state"].map(clean_state)
    r["distinct_state_after"] = count_distinct(demo["state"])
    r["impossible_literacy"] = n_impossible
    r["zero_population_2021"] = n_zero_pop

    # Rule 4: impossible literacy -> median of the valid values (median computed first)
    median_literacy = float(demo[demo["literacy_pct"] <= 100]["literacy_pct"].median())
    demo.loc[impossible, "literacy_pct"] = median_literacy
    r["median_valid_literacy"] = median_literacy

    # Rule 5: blank digital indicators -> mean of the non-blank values (means computed first)
    mean_internet = float(econ["internet_users_pct"].mean())
    mean_smartphone = float(econ["smartphone_users_pct"].mean())
    econ["internet_users_pct"] = econ["internet_users_pct"].fillna(mean_internet)
    econ["smartphone_users_pct"] = econ["smartphone_users_pct"].fillna(mean_smartphone)
    r["blank_internet"] = blank_internet
    r["blank_smartphone"] = blank_smartphone
    r["mean_internet_observed"] = mean_internet
    r["mean_smartphone_observed"] = mean_smartphone

    # Rule 6: inner join on the district number
    joined = demo.merge(econ, on="district_id", how="inner")
    r["economy_rows"] = len(econ)
    r["inner_merge_rows"] = len(joined)
    r["economy_only_rows"] = len(econ) - len(joined)

    # Rule 7: drop districts with no recorded 2021 population
    df = joined[joined["population_2021"] > 0].copy()
    r["rows_after_dropping_zero_population"] = len(df)
    for n in (1, 2, 3):
        r["districts_Tier_" + str(n)] = int((df["city_tier"] == "Tier-" + str(n)).sum())

    # Rule 8: growth between the two population columns, in percent
    df["growth_pct"] = (df["population_2021"] - df["population_2011"]) / df["population_2011"] * 100

    # Rule 9: the Tier-2 pool
    tier2 = df[df["city_tier"] == "Tier-2"].copy()
    r["tier2_mean_growth_pct"] = float(tier2["growth_pct"].mean())
    r["tier2_mean_literacy_pct"] = float(tier2["literacy_pct"].mean())
    r["tier2_mean_internet_pct"] = float(tier2["internet_users_pct"].mean())
    r["tier2_mean_income_inr"] = float(tier2["per_capita_income_inr"].mean())
    return tier2, r, lines


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    tier2, results, lines = build_tier2_pool()
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    write_results("outputs/part_a_results.txt", results)
