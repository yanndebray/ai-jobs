"""
Build a compact JSON for the French website by merging CSV stats with AI exposure scores.

Reads occupations_fr.csv (for stats) and scores_fr.json (for AI exposure).
Writes site/data_fr.json.

Usage:
    uv run python build_site_data_fr.py
"""

import csv
import json


def main():
    # Load AI exposure scores
    with open("scores_fr.json") as f:
        scores_list = json.load(f)
    scores = {s["slug"]: s for s in scores_list}

    # Load CSV stats
    with open("occupations_fr.csv") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Merge
    data = []
    for row in rows:
        slug = row["slug"]
        score = scores.get(slug, {})
        data.append({
            "title": row["title"],
            "slug": slug,
            "category": row["category"],
            "rome_code": row["rome_code"],
            "rncp": row["rncp"],
            "pay": int(row["salaire_median_annuel"]) if row["salaire_median_annuel"] else None,
            "jobs": int(row["nb_emplois_2024"]) if row["nb_emplois_2024"] else None,
            "outlook": int(row["perspectives_pct"]) if row["perspectives_pct"] else None,
            "outlook_desc": row["perspectives_desc"],
            "education": row["niveau_diplome"],
            "exposure": score.get("exposure"),
            "exposure_rationale": score.get("rationale"),
            "url": row.get("url", ""),
        })

    import os
    os.makedirs("site", exist_ok=True)
    with open("site/data_fr.json", "w") as f:
        json.dump(data, f, ensure_ascii=False)

    print(f"Wrote {len(data)} métiers to site/data_fr.json")
    total_jobs = sum(d["jobs"] for d in data if d["jobs"])
    print(f"Total emplois représentés: {total_jobs:,}")


if __name__ == "__main__":
    main()
