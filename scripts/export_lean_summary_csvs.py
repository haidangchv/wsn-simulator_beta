from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "outputs" / "lean_research"


def write_rows(rows: list[dict], path: Path) -> None:
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    # 1. Main comparison CSV
    main_sum = json.loads((DATA_DIR / "main_comparison_seed42.json").read_text(encoding="utf-8"))
    main_rows = []
    for scope in ("full_lifecycle_seed42", "slice_round_1000_seed42", "slice_round_2000_seed42"):
        for alg in ("minimum_hop", "lb_ecmhr"):
            rec = {"scope": scope, "algorithm": alg, **main_sum[scope][alg]}
            main_rows.append(rec)
    write_rows(main_rows, DATA_DIR / "main_comparison_seed42.csv")

    # 2. Three-seed CSV
    seed_sum = json.loads((DATA_DIR / "three_seed_2000r_summary.json").read_text(encoding="utf-8"))
    seed_rows = []
    for alg in ("minimum_hop", "lb_ecmhr"):
        for seed in ("42", "101", "2024"):
            rec = {"row_type": "per_seed", "algorithm": alg, "seed": seed, **seed_sum["per_seed_2000r"][alg][seed]}
            seed_rows.append(rec)
    write_rows(seed_rows, DATA_DIR / "three_seed_2000r_summary.csv")

    agg_rows = []
    for alg in ("minimum_hop", "lb_ecmhr"):
        for metric, stats in seed_sum["aggregate_n3"][alg].items():
            agg_rows.append({"algorithm": alg, "metric": metric, **stats})
    write_rows(agg_rows, DATA_DIR / "three_seed_2000r_aggregate.csv")

    # 3. EC-only ablation CSV
    abl_sum = json.loads((DATA_DIR / "ablation_ec_only_2000r_summary.json").read_text(encoding="utf-8"))
    abl_rows = []
    for scope in ("round_1000_seed42", "round_2000_seed42"):
        for cfg_name in ("minimum_hop", "ec_only", "lb_ecmhr"):
            abl_rows.append({"scope": scope, "config": cfg_name, **abl_sum[scope][cfg_name]})
    write_rows(abl_rows, DATA_DIR / "ablation_ec_only_2000r_summary.csv")

    # 4. Crypto 50r CSV
    cry_sum = json.loads((DATA_DIR / "crypto_50r_summary.json").read_text(encoding="utf-8"))
    cry_rows = []
    for mode_key in ("plaintext_50r", "aes_128_ccm_8_50r"):
        d = {k: v for k, v in cry_sum[mode_key].items() if k != "extra"}
        ext = cry_sum[mode_key]["extra"]
        cry_rows.append({"mode": mode_key, **d, **ext})
    write_rows(cry_rows, DATA_DIR / "crypto_50r_summary.csv")
    print("Exported flat summary CSV tables to outputs/lean_research/ successfully!")


if __name__ == "__main__":
    main()
