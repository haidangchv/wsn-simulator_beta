from __future__ import annotations

import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "outputs" / "lean_research"
FIG_DIR = ROOT / "docs" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 300
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["font.size"] = 12
plt.rcParams["axes.titlesize"] = 13.5
plt.rcParams["axes.labelsize"] = 13
plt.rcParams["xtick.labelsize"] = 11.5
plt.rcParams["ytick.labelsize"] = 11.5
plt.rcParams["legend.fontsize"] = 11

C_MH = "#D62728"
C_EC = "#FF7F0E"
C_LB = "#1F77B4"


def load_csv(path: Path) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_json(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def col_float(rows: list[dict], key: str) -> np.ndarray:
    return np.array([float(r[key]) if r[key] not in ("", "None", None) else np.nan for r in rows], dtype=float)


def col_int(rows: list[dict], key: str) -> np.ndarray:
    return np.array([int(float(r[key])) for r in rows], dtype=int)


def fig1_network_lifetime(mh_rows, lb_rows, main_sum):
    mh_r = col_int(mh_rows, "round")
    lb_r = col_int(lb_rows, "round")
    mh_alive = col_int(mh_rows, "alive_nodes")
    lb_alive = col_int(lb_rows, "alive_nodes")

    mh_s = main_sum["full_lifecycle_seed42"]["minimum_hop"]
    lb_s = main_sum["full_lifecycle_seed42"]["lb_ecmhr"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))

    # Left: Full lifecycle
    ax1.plot(mh_r, mh_alive, color=C_MH, linewidth=2.4, label="MH")
    ax1.plot(lb_r, lb_alive, color=C_LB, linewidth=2.4, label="LB-ECMHR")

    for name, val, color, (dx, dy) in [
        (f"FND={mh_s['fnd_round']}", mh_s["fnd_round"], C_MH, (14, 12)),
        (f"FND={lb_s['fnd_round']}", lb_s["fnd_round"], C_LB, (16, -24)),
        (f"HND={mh_s['hnd_round']}", mh_s["hnd_round"], C_MH, (-108, -22)),
        (f"HND={lb_s['hnd_round']}", lb_s["hnd_round"], C_LB, (12, 16)),
        (f"LND={mh_s['lnd_round']}", mh_s["lnd_round"], C_MH, (-110, 18)),
        (f"LND={lb_s['lnd_round']}", lb_s["lnd_round"], C_LB, (-105, 56)),
    ]:
        if val is not None:
            r_arr, a_arr = (mh_r, mh_alive) if color == C_MH else (lb_r, lb_alive)
            idx = min(val - 1, len(a_arr) - 1)
            ax1.scatter([r_arr[idx]], [a_arr[idx]], color=color, s=42, zorder=5)
            ax1.annotate(
                name,
                xy=(r_arr[idx], a_arr[idx]),
                xytext=(dx, dy),
                textcoords="offset points",
                fontsize=10.5,
                color=color,
                fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=color, lw=0.9),
            )

    ax1.axhline(250, color="#777777", linestyle=":", linewidth=1.2, label="HND (250)")
    ax1.set_title("(a) Toàn vòng đời (0–LND)", fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("Số nút sống")
    ax1.set_ylim(-15, 555)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="lower left")

    # Right: Zoom on active phase (0 - 2500 rounds)
    zoom_max = 2500
    mask_mh = mh_r <= zoom_max
    mask_lb = lb_r <= zoom_max
    ax2.plot(mh_r[mask_mh], mh_alive[mask_mh], color=C_MH, linewidth=2.5, label="MH")
    ax2.plot(lb_r[mask_lb], lb_alive[mask_lb], color=C_LB, linewidth=2.5, label="LB-ECMHR")

    if mh_s["fnd_round"] and mh_s["fnd_round"] <= zoom_max:
        idx = mh_s["fnd_round"] - 1
        ax2.axvline(mh_s["fnd_round"], color=C_MH, linestyle="--", alpha=0.65, linewidth=1.4)
        ax2.annotate(
            f"FND={mh_s['fnd_round']}",
            xy=(mh_s["fnd_round"], mh_alive[idx]),
            xytext=(12, 10),
            textcoords="offset points",
            fontsize=11,
            color=C_MH,
            fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C_MH, lw=1.0),
        )
    if lb_s["fnd_round"] and lb_s["fnd_round"] <= zoom_max:
        idx = lb_s["fnd_round"] - 1
        ax2.axvline(lb_s["fnd_round"], color=C_LB, linestyle="--", alpha=0.65, linewidth=1.4)
        ax2.annotate(
            f"FND={lb_s['fnd_round']}",
            xy=(lb_s["fnd_round"], lb_alive[idx]),
            xytext=(14, -22),
            textcoords="offset points",
            fontsize=11,
            color=C_LB,
            fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C_LB, lw=1.0),
        )

    y_min_zoom = min(int(np.min(mh_alive[mask_mh])), int(np.min(lb_alive[mask_lb]))) - 15
    ax2.set_title(f"(b) Giai đoạn đầu (0–{zoom_max:,} round)", fontweight="bold")
    ax2.set_xlabel("Round")
    ax2.set_ylabel("Số nút sống")
    ax2.set_ylim(max(0, y_min_zoom), 522)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="lower left")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig1_network_lifetime.png", bbox_inches="tight")
    plt.close(fig)


def fig2_energy_and_breakdown(mh_rows, lb_rows, main_sum):
    mh_r = col_int(mh_rows, "round")
    lb_r = col_int(lb_rows, "round")
    mh_rem = col_float(mh_rows, "total_remaining_energy_j")
    lb_rem = col_float(lb_rows, "total_remaining_energy_j")
    mh_rad = col_float(mh_rows, "radio_energy_consumed_j")
    lb_rad = col_float(lb_rows, "radio_energy_consumed_j")
    mh_bas = col_float(mh_rows, "basal_energy_consumed_j")
    lb_bas = col_float(lb_rows, "basal_energy_consumed_j")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))

    ax1.plot(mh_r, mh_rem, color=C_MH, linewidth=2.4, label="MH còn lại")
    ax1.plot(lb_r, lb_rem, color=C_LB, linewidth=2.4, label="LB còn lại")
    ax1.plot(mh_r, mh_bas, color=C_MH, linestyle="--", linewidth=1.8, alpha=0.85, label="MH nền")
    ax1.plot(lb_r, lb_bas, color=C_LB, linestyle="--", linewidth=1.8, alpha=0.85, label="LB nền")
    ax1.plot(mh_r, mh_rad, color=C_MH, linestyle=":", linewidth=2.0, alpha=0.9, label="MH radio")
    ax1.plot(lb_r, lb_rad, color=C_LB, linestyle=":", linewidth=2.0, alpha=0.9, label="LB radio")

    ax1.set_title("(a) Diễn biến năng lượng", fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("Năng lượng (J)")
    ax1.set_ylim(-200, 10500)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", ncol=2, fontsize=10, columnspacing=0.9, handlelength=1.8)

    s1000 = main_sum["slice_round_1000_seed42"]
    s2000 = main_sum["slice_round_2000_seed42"]
    sfull = main_sum["full_lifecycle_seed42"]

    categories = ["R1000\nMH", "R1000\nLB", "R2000\nMH", "R2000\nLB", "LND\nMH", "LND\nLB"]
    items = [
        s1000["minimum_hop"], s1000["lb_ecmhr"],
        s2000["minimum_hop"], s2000["lb_ecmhr"],
        sfull["minimum_hop"], sfull["lb_ecmhr"],
    ]
    radio_vals = [it["radio_energy_consumed_j"] for it in items]
    basal_vals = [it["basal_energy_consumed_j"] for it in items]

    x = np.arange(len(categories))
    ax2.bar(x, radio_vals, width=0.58, color="#2B7BBA", label="Radio")
    ax2.bar(x, basal_vals, bottom=radio_vals, width=0.58, color="#E6842A", label="Nền (Basal)")

    for i in range(len(x)):
        tot = radio_vals[i] + basal_vals[i]
        pct_rad = radio_vals[i] / tot * 100.0 if tot > 0 else 0.0
        ax2.text(x[i], tot + 160, f"{tot:.0f} J\n{pct_rad:.0f}% rad", ha="center", va="bottom", fontsize=9.8, fontweight="bold")

    ax2.set_xticks(x)
    ax2.set_xticklabels(categories)
    ax2.set_ylabel("Năng lượng tiêu thụ (J)")
    ax2.set_ylim(0, 11800)
    ax2.set_title("(b) Phân rã Radio và Basal", fontweight="bold")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig2_energy_and_breakdown.png", bbox_inches="tight")
    plt.close(fig)


def fig3_connectivity(mh_rows, lb_rows, main_sum):
    mh_r = col_int(mh_rows, "round")
    lb_r = col_int(lb_rows, "round")
    mh_func_total = col_float(mh_rows, "connected_alive_nodes") / 500.0 * 100.0
    lb_func_total = col_float(lb_rows, "connected_alive_nodes") / 500.0 * 100.0
    mh_phys_total = col_float(mh_rows, "physical_connected_alive_nodes") / 500.0 * 100.0
    lb_phys_total = col_float(lb_rows, "physical_connected_alive_nodes") / 500.0 * 100.0

    mh_func_alive = col_float(mh_rows, "routing_connectivity_ratio") * 100.0
    lb_func_alive = col_float(lb_rows, "routing_connectivity_ratio") * 100.0
    mh_phys_alive = col_float(mh_rows, "physical_connectivity_ratio") * 100.0
    lb_phys_alive = col_float(lb_rows, "physical_connectivity_ratio") * 100.0

    mh_s = main_sum["full_lifecycle_seed42"]["minimum_hop"]
    lb_s = main_sum["full_lifecycle_seed42"]["lb_ecmhr"]

    zoom_r = 2500
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))

    m1 = mh_r <= zoom_r
    m2 = lb_r <= zoom_r
    ax1.plot(mh_r[m1], mh_func_total[m1], color=C_MH, linewidth=2.5, label="MH (Func)")
    ax1.plot(lb_r[m2], lb_func_total[m2], color=C_LB, linewidth=2.5, label="LB (Func)")
    ax1.plot(mh_r[m1], mh_phys_total[m1], color=C_MH, linestyle="--", linewidth=1.6, alpha=0.7, label="MH (Phys)")
    ax1.plot(lb_r[m2], lb_phys_total[m2], color=C_LB, linestyle="--", linewidth=1.6, alpha=0.7, label="LB (Phys)")
    ax1.axhline(50.0, color="#555555", linestyle=":", linewidth=1.4)

    for lbl, rval, col, dx, y_off in [
        (f"Func50={mh_s['functional_50_round']}", mh_s["functional_50_round"], C_MH, -125, 22),
        (f"Func50={lb_s['functional_50_round']}", lb_s["functional_50_round"], C_LB, 22, 24),
    ]:
        if rval is not None and rval <= zoom_r:
            arr = mh_func_total if col == C_MH else lb_func_total
            ax1.scatter([rval], [arr[rval - 1]], color=col, s=44, zorder=5)
            ax1.annotate(
                lbl,
                xy=(rval, arr[rval - 1]),
                xytext=(dx, y_off),
                textcoords="offset points",
                fontsize=10.5,
                color=col,
                fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=col, lw=1.0),
            )

    ax1.set_title(f"(a) Kết nối trên N=500 (0–{zoom_r:,}r)", fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("Tỷ lệ kết nối (%)")
    ax1.set_ylim(-4, 106)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", fontsize=10.5)

    ax2.plot(mh_r, mh_phys_alive, color=C_MH, linewidth=2.2, linestyle="-", label="MH (Phys)")
    ax2.plot(lb_r, lb_phys_alive, color=C_LB, linewidth=2.2, linestyle="-", label="LB (Phys)")
    ax2.plot(mh_r, mh_func_alive, color=C_MH, linewidth=1.6, linestyle="--", alpha=0.7, label="MH (Func)")
    ax2.plot(lb_r, lb_func_alive, color=C_LB, linewidth=1.6, linestyle="--", alpha=0.7, label="LB (Func)")
    if mh_s["zero_connectivity_round"]:
        ax2.axvline(mh_s["zero_connectivity_round"], color=C_MH, linestyle=":", linewidth=1.4, alpha=0.8)
    if lb_s["zero_connectivity_round"]:
        ax2.axvline(lb_s["zero_connectivity_round"], color=C_LB, linestyle=":", linewidth=1.4, alpha=0.8)
    ax2.set_title("(b) Kết nối trên nút sống (0–LND)", fontweight="bold")
    ax2.set_xlabel("Round")
    ax2.set_ylabel("Tỷ lệ trên nút sống (%)")
    ax2.set_ylim(-4, 106)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right", fontsize=10.5)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig3_connectivity.png", bbox_inches="tight")
    plt.close(fig)


def compute_window_metrics(rows: list[dict], win: int = 100):
    r = col_int(rows, "round")
    gen = col_float(rows, "generated_packets")
    deliv = col_float(rows, "delivered_packets")
    dbytes = col_float(rows, "delivered_bytes")

    centers, pdrs, goodputs = [], [], []
    n = len(rows)
    for start in range(0, n, win):
        end = min(start + win - 1, n - 1)
        prev_gen = gen[start - 1] if start > 0 else 0.0
        prev_del = deliv[start - 1] if start > 0 else 0.0
        prev_byt = dbytes[start - 1] if start > 0 else 0.0

        dg = gen[end] - prev_gen
        dd = deliv[end] - prev_del
        db = dbytes[end] - prev_byt
        w_rounds = end - start + 1
        centers.append(0.5 * (r[start] + r[end]))

        if dg > 0:
            pdrs.append(dd / dg * 100.0)
        else:
            pdrs.append(np.nan)
        goodputs.append((db * 8.0) / (w_rounds * 3600.0))

    return np.array(centers), np.array(pdrs), np.array(goodputs)


def fig4_pdr_and_goodput(mh_rows, lb_rows, main_sum):
    mh_c, mh_wpdr, mh_wgp = compute_window_metrics(mh_rows, 50)
    lb_c, lb_wpdr, lb_wgp = compute_window_metrics(lb_rows, 50)
    mh_pdr_cum = col_float(mh_rows, "pdr") * 100.0
    lb_pdr_cum = col_float(lb_rows, "pdr") * 100.0
    mh_r = col_int(mh_rows, "round")
    lb_r = col_int(lb_rows, "round")

    mh_s = main_sum["full_lifecycle_seed42"]["minimum_hop"]
    lb_s = main_sum["full_lifecycle_seed42"]["lb_ecmhr"]
    x_lim = 2500

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))

    m1 = mh_c <= x_lim
    m2 = lb_c <= x_lim
    ax1.plot(mh_c[m1], mh_wpdr[m1], color=C_MH, marker="o", markersize=3.5, linewidth=2.3, label="MH (50r)")
    ax1.plot(lb_c[m2], lb_wpdr[m2], color=C_LB, marker="s", markersize=3.5, linewidth=2.3, label="LB (50r)")
    ax1.plot(mh_r[mh_r <= x_lim], mh_pdr_cum[mh_r <= x_lim], color=C_MH, linestyle="--", linewidth=1.6, alpha=0.6, label="MH (tích lũy)")
    ax1.plot(lb_r[lb_r <= x_lim], lb_pdr_cum[lb_r <= x_lim], color=C_LB, linestyle="--", linewidth=1.6, alpha=0.6, label="LB (tích lũy)")

    if mh_s.get("functional_50_round") and mh_s["functional_50_round"] <= x_lim:
        ax1.axvline(mh_s["functional_50_round"], color=C_MH, linestyle=":", linewidth=1.3, alpha=0.75)
    if lb_s.get("functional_50_round") and lb_s["functional_50_round"] <= x_lim:
        ax1.axvline(lb_s["functional_50_round"], color=C_LB, linestyle=":", linewidth=1.3, alpha=0.75)

    ax1.set_title(f"(a) PDR (0–{x_lim:,}r)", fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("PDR (%)")
    ax1.set_ylim(-3, 105)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", fontsize=10.5)

    ax2.plot(mh_c[m1], mh_wgp[m1], color=C_MH, marker="o", markersize=3.5, linewidth=2.3, label="MH")
    ax2.plot(lb_c[m2], lb_wgp[m2], color=C_LB, marker="s", markersize=3.5, linewidth=2.3, label="LB-ECMHR")
    ax2.set_title(f"(b) Goodput (0–{x_lim:,}r)", fontweight="bold")
    ax2.set_xlabel("Round")
    ax2.set_ylabel("Goodput (bit/s)")
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig4_pdr_and_goodput.png", bbox_inches="tight")
    plt.close(fig)


def fig5_cumulative_data_and_schedule(mh_rows, lb_rows, main_sum):
    mh_r = col_int(mh_rows, "round")
    lb_r = col_int(lb_rows, "round")
    mh_mib = col_float(mh_rows, "delivered_data_mib")
    lb_mib = col_float(lb_rows, "delivered_data_mib")
    mh_sched = col_float(mh_rows, "delivered_ratio_scheduled") * 100.0
    lb_sched = col_float(lb_rows, "delivered_ratio_scheduled") * 100.0

    mh_s = main_sum["full_lifecycle_seed42"]["minimum_hop"]
    lb_s = main_sum["full_lifecycle_seed42"]["lb_ecmhr"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))

    ax1.plot(mh_r, mh_mib, color=C_MH, linewidth=2.5, label=f"MH ({mh_s['delivered_data_mib']:.2f} MiB)")
    ax1.plot(lb_r, lb_mib, color=C_LB, linewidth=2.5, label=f"LB ({lb_s['delivered_data_mib']:.2f} MiB)")

    ax1.set_title("(a) Dữ liệu về Sink lũy kế", fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("Dữ liệu (MiB)")
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="lower right")

    ax2.plot(mh_r, mh_sched, color=C_MH, linewidth=2.5, label=f"MH ({mh_s['delivered_ratio_scheduled']*100:.2f}%)")
    ax2.plot(lb_r, lb_sched, color=C_LB, linewidth=2.5, label=f"LB ({lb_s['delivered_ratio_scheduled']*100:.2f}%)")
    ax2.set_title("(b) Đáp ứng lịch quan trắc", fontweight="bold")
    ax2.set_xlabel("Round")
    ax2.set_ylabel("Tỷ lệ đáp ứng (%)")
    ax2.set_ylim(0, 105)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig5_cumulative_data_and_schedule.png", bbox_inches="tight")
    plt.close(fig)


def _plot_energy_vs_dist_panel(ax, mh_snap: dict, lb_snap: dict, title: str):
    mh_d = np.array([n["distance_to_sink_m"] for n in mh_snap["nodes"]])
    mh_e = np.array([n["remaining_energy_j"] for n in mh_snap["nodes"]])
    lb_d = np.array([n["distance_to_sink_m"] for n in lb_snap["nodes"]])
    lb_e = np.array([n["remaining_energy_j"] for n in lb_snap["nodes"]])

    ax.axvspan(0, 250, color="#FCE8E6", alpha=0.55, label="1-hop")
    ax.scatter(mh_d, mh_e, color=C_MH, alpha=0.25, s=14)
    ax.scatter(lb_d, lb_e, color=C_LB, alpha=0.25, s=14)

    bins = np.arange(0, 1550, 150)
    bc, mh_means, lb_means = [], [], []
    for i in range(len(bins) - 1):
        m_mh = (mh_d >= bins[i]) & (mh_d < bins[i + 1])
        m_lb = (lb_d >= bins[i]) & (lb_d < bins[i + 1])
        if np.any(m_mh) and np.any(m_lb):
            bc.append(0.5 * (bins[i] + bins[i + 1]))
            mh_means.append(np.mean(mh_e[m_mh]))
            lb_means.append(np.mean(lb_e[m_lb]))

    ax.plot(bc, mh_means, color=C_MH, marker="o", linewidth=2.5, markersize=5.5, label="MH")
    ax.plot(bc, lb_means, color=C_LB, marker="s", linewidth=2.5, markersize=5.5, label="LB-ECMHR")
    ax.axhline(4.0, color="#666666", linestyle=":", linewidth=1.3, label="20% E0")
    ax.set_title(title, fontweight="bold")
    ax.set_xlabel("Khoảng cách tới Sink (m)")
    ax.set_ylabel("Năng lượng còn lại (J)")
    ax.set_xlim(0, 1480)
    ax.set_ylim(-0.6, 20.8)
    ax.grid(True, linestyle="--", alpha=0.35)


def fig6_energy_hole(snaps: dict, main_sum: dict):
    mh_snaps = snaps["minimum_hop"]
    lb_snaps = snaps["lb_ecmhr"]

    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.4))

    mh_fnd = main_sum["full_lifecycle_seed42"]["minimum_hop"]["fnd_round"]
    key_fnd = f"round_{mh_fnd}"
    mh_at_mh_fnd = mh_snaps.get(key_fnd) or mh_snaps.get("milestone_FND")
    lb_at_mh_fnd = lb_snaps.get(key_fnd) or lb_snaps.get("round_100")
    if mh_at_mh_fnd and lb_at_mh_fnd and mh_at_mh_fnd["round"] == lb_at_mh_fnd["round"]:
        _plot_energy_vs_dist_panel(axes[0, 0], mh_at_mh_fnd, lb_at_mh_fnd, f"(a) Round {mh_fnd} (FND MH)")
    else:
        _plot_energy_vs_dist_panel(axes[0, 0], mh_snaps["round_500"], lb_snaps["round_500"], "(a) Round 500")
    axes[0, 0].legend(loc="lower right", ncol=2, fontsize=10.5)

    _plot_energy_vs_dist_panel(axes[0, 1], mh_snaps["round_1000"], lb_snaps["round_1000"], "(b) Round 1.000")
    _plot_energy_vs_dist_panel(axes[1, 0], mh_snaps["round_2000"], lb_snaps["round_2000"], "(c) Round 2.000")

    ax4 = axes[1, 1]
    bins = np.arange(0, 1550, 150)
    bc = [0.5 * (bins[i] + bins[i + 1]) for i in range(len(bins) - 1)]

    def binned_mean(snap):
        d = np.array([n["distance_to_sink_m"] for n in snap["nodes"]])
        e = np.array([n["remaining_energy_j"] for n in snap["nodes"]])
        return [np.mean(e[(d >= bins[i]) & (d < bins[i + 1])]) if np.any((d >= bins[i]) & (d < bins[i + 1])) else np.nan for i in range(len(bins) - 1)]

    mh_hnd_r = main_sum["full_lifecycle_seed42"]["minimum_hop"]["hnd_round"]
    lb_hnd_r = main_sum["full_lifecycle_seed42"]["lb_ecmhr"]["hnd_round"]
    lb_fnd_r = main_sum["full_lifecycle_seed42"]["lb_ecmhr"]["fnd_round"]

    ax4.axvspan(0, 250, color="#FCE8E6", alpha=0.55)
    ax4.plot(bc, binned_mean(mh_snaps["milestone_FND"]), color=C_MH, marker="o", linewidth=2.4, markersize=5.5, label=f"MH FND ({mh_fnd})")
    ax4.plot(bc, binned_mean(lb_snaps["milestone_FND"]), color=C_LB, marker="s", linewidth=2.4, markersize=5.5, label=f"LB FND ({lb_fnd_r})")
    ax4.plot(bc, binned_mean(mh_snaps["milestone_HND"]), color=C_MH, linestyle="--", marker="^", linewidth=2.2, markersize=5.5, label=f"MH HND ({mh_hnd_r})")
    ax4.plot(bc, binned_mean(lb_snaps["milestone_HND"]), color=C_LB, linestyle="--", marker="D", linewidth=2.2, markersize=5.5, label=f"LB HND ({lb_hnd_r})")
    ax4.set_title("(d) Mốc FND và HND", fontweight="bold")
    ax4.set_xlabel("Khoảng cách tới Sink (m)")
    ax4.set_ylabel("Năng lượng TB (J)")
    ax4.set_xlim(0, 1480)
    ax4.set_ylim(-0.4, 20.8)
    ax4.grid(True, linestyle="--", alpha=0.35)
    ax4.legend(loc="best", fontsize=10.5)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig6_energy_hole.png", bbox_inches="tight")
    plt.close(fig)


def fig7_relay_load_balancing(mh_snaps, ec_snaps, lb_snaps, ablation_sum):
    r2_mh = mh_snaps["round_2000"]
    r2_ec = ec_snaps["round_2000"]
    r2_lb = lb_snaps["round_2000"]

    def sorted_1hop_loads(snap):
        return sorted([n["forwarded_packets"] for n in snap["nodes"] if n["is_1hop"]], reverse=True)

    l1_mh = sorted_1hop_loads(r2_mh)
    l1_ec = sorted_1hop_loads(r2_ec)
    l1_lb = sorted_1hop_loads(r2_lb)
    ranks = np.arange(1, len(l1_mh) + 1)

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16.0, 5.2))

    ax1.plot(ranks, l1_mh, color=C_MH, marker="o", markersize=4.5, linewidth=2.4, label="MH")
    ax1.plot(ranks, l1_ec, color=C_EC, marker="^", markersize=4.5, linewidth=2.4, label="EC-only")
    ax1.plot(ranks, l1_lb, color=C_LB, marker="s", markersize=4.5, linewidth=2.4, label="LB-ECMHR")
    ax1.set_title(f"(a) Tải {len(ranks)} nút 1-hop (R2000)", fontweight="bold")
    ax1.set_xlabel("Hạng nút 1-hop")
    ax1.set_ylabel("Gói chuyển tiếp")
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right")

    r1_sum = ablation_sum["round_1000_seed42"]
    r2_sum = ablation_sum["round_2000_seed42"]
    x = np.arange(2)
    w = 0.26
    mh_peaks = [r1_sum["minimum_hop"]["peak_relay_load_1hop"], r2_sum["minimum_hop"]["peak_relay_load_1hop"]]
    ec_peaks = [r1_sum["ec_only"]["peak_relay_load_1hop"], r2_sum["ec_only"]["peak_relay_load_1hop"]]
    lb_peaks = [r1_sum["lb_ecmhr"]["peak_relay_load_1hop"], r2_sum["lb_ecmhr"]["peak_relay_load_1hop"]]

    b1 = ax2.bar(x - w, mh_peaks, width=w, color=C_MH, label="MH")
    b2 = ax2.bar(x, ec_peaks, width=w, color=C_EC, label="EC-only")
    b3 = ax2.bar(x + w, lb_peaks, width=w, color=C_LB, label="LB-ECMHR")
    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 1200, f"{h/1000:.1f}k", ha="center", va="bottom", fontsize=10.2, fontweight="bold")
    ax2.set_xticks(x)
    ax2.set_xticklabels(["R1.000", "R2.000"])
    ax2.set_ylabel("Peak Load (gói)")
    ax2.set_ylim(0, max(mh_peaks + ec_peaks + lb_peaks) * 1.28)
    ax2.set_title("(b) Đỉnh tải (Peak Load)", fontweight="bold")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper center", ncol=3, fontsize=10, columnspacing=0.8, handlelength=1.4)

    cv_cats = ["1-hop\n(26 nút)", "Toàn mạng\n(500 nút)"]
    mh_cvs = [r2_sum["minimum_hop"]["cumulative_relay_load_cv_1hop"], r2_sum["minimum_hop"]["cumulative_relay_load_cv_all"]]
    ec_cvs = [r2_sum["ec_only"]["cumulative_relay_load_cv_1hop"], r2_sum["ec_only"]["cumulative_relay_load_cv_all"]]
    lb_cvs = [r2_sum["lb_ecmhr"]["cumulative_relay_load_cv_1hop"], r2_sum["lb_ecmhr"]["cumulative_relay_load_cv_all"]]

    c1 = ax3.bar(x - w, mh_cvs, width=w, color=C_MH, label="MH")
    c2 = ax3.bar(x, ec_cvs, width=w, color=C_EC, label="EC-only")
    c3 = ax3.bar(x + w, lb_cvs, width=w, color=C_LB, label="LB-ECMHR")
    for bars in (c1, c2, c3):
        for bar in bars:
            h = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width() / 2, h + 0.03, f"{h:.2f}", ha="center", va="bottom", fontsize=10.5, fontweight="bold")
    ax3.set_xticks(x)
    ax3.set_xticklabels(cv_cats)
    ax3.set_ylabel("Hệ số CV")
    ax3.set_ylim(0, max(mh_cvs + ec_cvs + lb_cvs) * 1.22)
    ax3.set_title("(c) Relay Load CV (R2000)", fontweight="bold")
    ax3.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax3.legend(loc="upper left")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig7_relay_load_balancing.png", bbox_inches="tight")
    plt.close(fig)


def fig8_aes_ccm_overhead(crypto_sum: dict):
    p = crypto_sum["plaintext_50r"]
    a = crypto_sum["aes_128_ccm_8_50r"]
    d = crypto_sum["deltas_pct"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))

    cats = ["Radio", "Basal", "Tổng E"]
    p_vals = [p["radio_energy_consumed_j"], p["basal_energy_consumed_j"], p["total_energy_consumed_j"]]
    a_vals = [a["radio_energy_consumed_j"], a["basal_energy_consumed_j"], a["total_energy_consumed_j"]]

    x = np.arange(len(cats))
    w = 0.35
    b1 = ax1.bar(x - w / 2, p_vals, width=w, color="#4C72B0", label="Plaintext (64 B)")
    b2 = ax1.bar(x + w / 2, a_vals, width=w, color="#DD8452", label="AES-CCM (72 B)")

    for bar in b1:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 2.5, f"{h:.1f} J", ha="center", va="bottom", fontsize=10.5)
    for i, bar in enumerate(b2):
        h = bar.get_height()
        if i == 0:
            lbl = f"{h:.1f} J\n(+{d['radio_energy_pct']:.1f}%)"
        elif i == 1:
            lbl = f"{h:.1f} J"
        else:
            lbl = f"{h:.1f} J\n(+{d['total_energy_pct']:.1f}%)"
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 2.5, lbl, ha="center", va="bottom", fontsize=10.2, fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(cats)
    ax1.set_ylabel("Năng lượng (J)")
    ax1.set_ylim(0, max(a_vals) * 1.28)
    ax1.set_title("(a) Năng lượng (50 round)", fontweight="bold")
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left")

    p_ext = p["extra"]
    a_ext = a["extra"]
    p_tx = p_ext["total_transmission_time_ms"] / p["delivered_packets"]
    p_prop_proc = (p_ext["total_propagation_delay_ms"] + p_ext["total_processing_delay_ms"]) / p["delivered_packets"]

    a_tx = a_ext["total_transmission_time_ms"] / a["delivered_packets"]
    a_crypto = (a_ext["crypto_total_enc_time_ms"] + a_ext["crypto_total_dec_time_ms"]) / a["delivered_packets"]
    a_prop_proc = (
        a_ext["total_propagation_delay_ms"] + a_ext["total_processing_delay_ms"]
    ) / a["delivered_packets"] - a_crypto

    modes = ["Plaintext", "AES-CCM"]
    xm = np.arange(2)
    tx_arr = np.array([p_tx, a_tx])
    pr_arr = np.array([p_prop_proc, a_prop_proc])
    cr_arr = np.array([0.0, a_crypto])

    ax2.bar(xm, tx_arr, width=0.44, color="#2B7BBA", label="Truyền dẫn")
    ax2.bar(xm, pr_arr, bottom=tx_arr, width=0.44, color="#55A868", label="Lan truyền + Xử lý")
    ax2.bar(xm, cr_arr, bottom=tx_arr + pr_arr, width=0.44, color="#C44E52", label="Mật mã (CPU)")

    totals_d = tx_arr + pr_arr + cr_arr
    ax2.text(0, totals_d[0] + 0.25, f"{p['average_delay_ms']:.2f} ms", ha="center", va="bottom", fontsize=11, fontweight="bold")
    ax2.text(
        1, totals_d[1] + 0.25,
        f"{a['average_delay_ms']:.2f} ms (+{d['delay_ms_pct']:.1f}%)",
        ha="center", va="bottom", fontsize=11, fontweight="bold",
    )

    ax2.set_xticks(xm)
    ax2.set_xticklabels(modes)
    ax2.set_ylabel("Độ trễ E2E (ms)")
    ax2.set_ylim(0, max(totals_d) * 1.32)
    ax2.set_title("(b) Độ trễ E2E (50 round)", fontweight="bold")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig8_aes_ccm_overhead.png", bbox_inches="tight")
    plt.close(fig)


def main():
    mh_rows = load_csv(DATA_DIR / "mh_seed42_full_per_round.csv")
    lb_rows = load_csv(DATA_DIR / "lb_seed42_full_per_round.csv")
    main_sum = load_json(DATA_DIR / "main_comparison_seed42.json")
    snaps = load_json(DATA_DIR / "snapshots_seed42.json")
    ec_snaps = load_json(DATA_DIR / "ec_only_snapshots_seed42.json")
    ablation_sum = load_json(DATA_DIR / "ablation_ec_only_2000r_summary.json")
    crypto_sum = load_json(DATA_DIR / "crypto_50r_summary.json")

    fig1_network_lifetime(mh_rows, lb_rows, main_sum)
    fig2_energy_and_breakdown(mh_rows, lb_rows, main_sum)
    fig3_connectivity(mh_rows, lb_rows, main_sum)
    fig4_pdr_and_goodput(mh_rows, lb_rows, main_sum)
    fig5_cumulative_data_and_schedule(mh_rows, lb_rows, main_sum)
    fig6_energy_hole(snaps, main_sum)
    fig7_relay_load_balancing(snaps["minimum_hop"], ec_snaps, snaps["lb_ecmhr"], ablation_sum)
    fig8_aes_ccm_overhead(crypto_sum)
    print("Generated all 8 official lean research figures in docs/figures/ successfully!")


if __name__ == "__main__":
    main()
