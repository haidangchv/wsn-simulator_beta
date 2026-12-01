from __future__ import annotations

import csv
import json
from pathlib import Path
import sys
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

C_MH = "#D62728"
C_EC = "#FF7F0E"
C_LB = "#1F77B4"
C_PHYS = "#7F7F7F"
C_BASAL = "#9467BD"
C_CPU = "#2CA02C"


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
    ax1.plot(mh_r, mh_alive, color=C_MH, linewidth=2.0, label="Minimum-Hop")
    ax1.plot(lb_r, lb_alive, color=C_LB, linewidth=2.0, label="LB-ECMHR")

    for name, val, color, (dx, dy) in [
        (f"MH FND={mh_s['fnd_round']}", mh_s["fnd_round"], C_MH, (12, 16)),
        (f"LB FND={lb_s['fnd_round']}", lb_s["fnd_round"], C_LB, (14, -22)),
        (f"MH HND={mh_s['hnd_round']}", mh_s["hnd_round"], C_MH, (-105, -18)),
        (f"LB HND={lb_s['hnd_round']}", lb_s["hnd_round"], C_LB, (12, 18)),
        (f"MH LND={mh_s['lnd_round']}", mh_s["lnd_round"], C_MH, (-105, 18)),
        (f"LB LND={lb_s['lnd_round']}", lb_s["lnd_round"], C_LB, (-95, 58)),
    ]:
        if val is not None:
            r_arr, a_arr = (mh_r, mh_alive) if color == C_MH else (lb_r, lb_alive)
            idx = min(val - 1, len(a_arr) - 1)
            ax1.scatter([r_arr[idx]], [a_arr[idx]], color=color, s=36, zorder=5)
            ax1.annotate(
                name,
                xy=(r_arr[idx], a_arr[idx]),
                xytext=(dx, dy),
                textcoords="offset points",
                fontsize=8,
                color=color,
                fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=color, lw=0.75),
            )

    ax1.axhline(250, color="#888888", linestyle=":", linewidth=1.0, label="Ngưỡng HND (250 nút)")
    ax1.set_title("(a) Toàn vòng đời mạng (0 - LND)", fontsize=11, fontweight="bold")
    ax1.set_xlabel("Round (1 round = 1 giờ)")
    ax1.set_ylabel("Số nút còn sống (Alive Nodes)")
    ax1.set_ylim(-15, 525)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="lower left", fontsize=8.5)

    # Right: Zoom on active multi-hop communication phase (0 - 2500 rounds)
    zoom_max = 2500
    mask_mh = mh_r <= zoom_max
    mask_lb = lb_r <= zoom_max
    ax2.plot(mh_r[mask_mh], mh_alive[mask_mh], color=C_MH, linewidth=2.2, label="Minimum-Hop")
    ax2.plot(lb_r[mask_lb], lb_alive[mask_lb], color=C_LB, linewidth=2.2, label="LB-ECMHR")

    if mh_s["fnd_round"] and mh_s["fnd_round"] <= zoom_max:
        idx = mh_s["fnd_round"] - 1
        ax2.axvline(mh_s["fnd_round"], color=C_MH, linestyle="--", alpha=0.65, linewidth=1.2)
        ax2.annotate(
            f"MH FND = {mh_s['fnd_round']}",
            xy=(mh_s["fnd_round"], mh_alive[idx]),
            xytext=(12, -22),
            textcoords="offset points",
            fontsize=8.5,
            color=C_MH,
            fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C_MH, lw=0.8),
        )
    if lb_s["fnd_round"] and lb_s["fnd_round"] <= zoom_max:
        idx = lb_s["fnd_round"] - 1
        ax2.axvline(lb_s["fnd_round"], color=C_LB, linestyle="--", alpha=0.65, linewidth=1.2)
        ax2.annotate(
            f"LB FND = {lb_s['fnd_round']}",
            xy=(lb_s["fnd_round"], lb_alive[idx]),
            xytext=(12, 14),
            textcoords="offset points",
            fontsize=8.5,
            color=C_LB,
            fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C_LB, lw=0.8),
        )

    y_min_zoom = min(int(np.min(mh_alive[mask_mh])), int(np.min(lb_alive[mask_lb]))) - 15
    ax2.set_title(f"(b) Giai đoạn truyền tin tích cực (0 - {zoom_max} round)", fontsize=11, fontweight="bold")
    ax2.set_xlabel("Round (1 round = 1 giờ)")
    ax2.set_ylabel("Số nút còn sống (Alive Nodes)")
    ax2.set_ylim(max(0, y_min_zoom), 512)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="lower left", fontsize=8.5)

    fig.suptitle("Hình 1: Tuổi thọ mạng WSN theo round (Seed 42, E_basal = 0,002 J/round)", fontsize=12.5, fontweight="bold")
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

    ax1.plot(mh_r, mh_rem, color=C_MH, linewidth=2.0, label="MH: Năng lượng còn lại")
    ax1.plot(lb_r, lb_rem, color=C_LB, linewidth=2.0, label="LB: Năng lượng còn lại")
    ax1.plot(mh_r, mh_bas, color=C_MH, linestyle="--", linewidth=1.4, alpha=0.8, label="MH: Năng lượng nền lũy kế")
    ax1.plot(lb_r, lb_bas, color=C_LB, linestyle="--", linewidth=1.4, alpha=0.8, label="LB: Năng lượng nền lũy kế")
    ax1.plot(mh_r, mh_rad, color=C_MH, linestyle=":", linewidth=1.6, alpha=0.85, label="MH: Năng lượng radio lũy kế")
    ax1.plot(lb_r, lb_rad, color=C_LB, linestyle=":", linewidth=1.6, alpha=0.85, label="LB: Năng lượng radio lũy kế")

    ax1.set_title("(a) Diễn biến năng lượng toàn mạng theo thời gian", fontsize=11, fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("Năng lượng (J)")
    ax1.set_ylim(-200, 10400)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", fontsize=8)

    # Right: Stacked bar Radio vs Basal at R1000, R2000, LND
    s1000 = main_sum["slice_round_1000_seed42"]
    s2000 = main_sum["slice_round_2000_seed42"]
    sfull = main_sum["full_lifecycle_seed42"]

    categories = [
        "R1000\nMH", "R1000\nLB",
        "R2000\nMH", "R2000\nLB",
        f"LND ({sfull['minimum_hop']['lnd_round']})\nMH",
        f"LND ({sfull['lb_ecmhr']['lnd_round']})\nLB",
    ]
    items = [
        s1000["minimum_hop"], s1000["lb_ecmhr"],
        s2000["minimum_hop"], s2000["lb_ecmhr"],
        sfull["minimum_hop"], sfull["lb_ecmhr"],
    ]
    radio_vals = [it["radio_energy_consumed_j"] for it in items]
    basal_vals = [it["basal_energy_consumed_j"] for it in items]

    x = np.arange(len(categories))
    b1 = ax2.bar(x, radio_vals, width=0.58, color="#2B7BBA", label="Năng lượng Radio (TX+RX)")
    b2 = ax2.bar(x, basal_vals, bottom=radio_vals, width=0.58, color="#E6842A", label="Năng lượng Nền (Basal 0,002 J/r)")

    for i in range(len(x)):
        tot = radio_vals[i] + basal_vals[i]
        pct_rad = radio_vals[i] / tot * 100.0 if tot > 0 else 0.0
        ax2.text(x[i], tot + 140, f"{tot:.0f} J\n({pct_rad:.1f}% rad)", ha="center", va="bottom", fontsize=7.5)

    ax2.set_xticks(x)
    ax2.set_xticklabels(categories, fontsize=8.5)
    ax2.set_ylabel("Năng lượng tiêu thụ lũy kế (J)")
    ax2.set_ylim(0, 11400)
    ax2.set_title("(b) Phân rã Radio Energy và Basal Energy theo các mốc", fontsize=11, fontweight="bold")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=8.5)

    fig.suptitle("Hình 2: Ngân sách năng lượng toàn mạng và phân rã Radio vs Basal (10.000 J ban đầu)", fontsize=12.5, fontweight="bold")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig2_energy_and_breakdown.png", bbox_inches="tight")
    plt.close(fig)


def fig3_connectivity(mh_rows, lb_rows, main_sum):
    mh_r = col_int(mh_rows, "round")
    lb_r = col_int(lb_rows, "round")
    # Functional network connectivity normalized by N=500 (exact Func50 definition)
    mh_func_total = col_float(mh_rows, "connected_alive_nodes") / 500.0 * 100.0
    lb_func_total = col_float(lb_rows, "connected_alive_nodes") / 500.0 * 100.0
    mh_phys_total = col_float(mh_rows, "physical_connected_alive_nodes") / 500.0 * 100.0
    lb_phys_total = col_float(lb_rows, "physical_connected_alive_nodes") / 500.0 * 100.0

    # Conditional ratio among currently alive sensors (full-lifecycle context)
    mh_func_alive = col_float(mh_rows, "routing_connectivity_ratio") * 100.0
    lb_func_alive = col_float(lb_rows, "routing_connectivity_ratio") * 100.0
    mh_phys_alive = col_float(mh_rows, "physical_connectivity_ratio") * 100.0
    lb_phys_alive = col_float(lb_rows, "physical_connectivity_ratio") * 100.0

    mh_s = main_sum["full_lifecycle_seed42"]["minimum_hop"]
    lb_s = main_sum["full_lifecycle_seed42"]["lb_ecmhr"]

    zoom_r = 2500
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))

    # Left: Functional & Physical connectivity (% of N=500) on 0 - 2500 rounds
    m1 = mh_r <= zoom_r
    m2 = lb_r <= zoom_r
    ax1.plot(mh_r[m1], mh_func_total[m1], color=C_MH, linewidth=2.2, label="MH: Functional (% trên 500 nút)")
    ax1.plot(lb_r[m2], lb_func_total[m2], color=C_LB, linewidth=2.2, label="LB: Functional (% trên 500 nút)")
    ax1.plot(mh_r[m1], mh_phys_total[m1], color=C_MH, linestyle="--", linewidth=1.3, alpha=0.65, label="MH: Physical (% trên 500 nút)")
    ax1.plot(lb_r[m2], lb_phys_total[m2], color=C_LB, linestyle="--", linewidth=1.3, alpha=0.65, label="LB: Physical (% trên 500 nút)")
    ax1.axhline(50.0, color="#555555", linestyle=":", linewidth=1.2, label="Ngưỡng Func50 (250/500 nút = 50%)")

    for lbl, rval, col, dx, y_off in [
        (f"MH Func50={mh_s['functional_50_round']}", mh_s["functional_50_round"], C_MH, -125, 22),
        (f"LB Func50={lb_s['functional_50_round']}", lb_s["functional_50_round"], C_LB, 24, 24),
    ]:
        if rval is not None and rval <= zoom_r:
            arr = mh_func_total if col == C_MH else lb_func_total
            ax1.scatter([rval], [arr[rval - 1]], color=col, s=38, zorder=5)
            ax1.annotate(
                lbl,
                xy=(rval, arr[rval - 1]),
                xytext=(dx, y_off),
                textcoords="offset points",
                fontsize=8.2,
                color=col,
                fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=col, lw=0.8),
            )

    ax1.set_title(f"(a) Kết nối định tuyến & vật lý theo tổng N=500 nút (0 - {zoom_r}r)", fontsize=10.6, fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("Tỷ lệ nút kết nối tới Sink (% của 500 nút)")
    ax1.set_ylim(-4, 106)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", fontsize=7.6)

    # Right: Full lifecycle ratio over currently alive nodes
    ax2.plot(mh_r, mh_phys_alive, color=C_MH, linewidth=1.8, linestyle="-", label="MH: Physical (% trên Alive Nodes)")
    ax2.plot(lb_r, lb_phys_alive, color=C_LB, linewidth=1.8, linestyle="-", label="LB: Physical (% trên Alive Nodes)")
    ax2.plot(mh_r, mh_func_alive, color=C_MH, linewidth=1.3, linestyle="--", alpha=0.65, label="MH: Functional (% trên Alive Nodes)")
    ax2.plot(lb_r, lb_func_alive, color=C_LB, linewidth=1.3, linestyle="--", alpha=0.65, label="LB: Functional (% trên Alive Nodes)")
    if mh_s["zero_connectivity_round"]:
        ax2.axvline(mh_s["zero_connectivity_round"], color=C_MH, linestyle=":", alpha=0.7)
    if lb_s["zero_connectivity_round"]:
        ax2.axvline(lb_s["zero_connectivity_round"], color=C_LB, linestyle=":", alpha=0.7)
    ax2.set_title(
        f"(b) Tỷ lệ kết nối trên tập nút còn sống toàn vòng đời (ZeroConn: MH={mh_s['zero_connectivity_round']}, LB={lb_s['zero_connectivity_round']})",
        fontsize=10.0,
        fontweight="bold",
    )
    ax2.set_xlabel("Round")
    ax2.set_ylabel("Tỷ lệ trên số nút còn sống (%)")
    ax2.set_ylim(-4, 106)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right", fontsize=7.8)

    fig.suptitle("Hình 3: Khả năng kết nối chức năng (Func50) và kết nối vật lý (Seed 42)", fontsize=12.5, fontweight="bold")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig3_connectivity.png", bbox_inches="tight")
    plt.close(fig)


def compute_window_metrics(rows: list[dict], win: int = 100):
    r = col_int(rows, "round")
    gen = col_float(rows, "generated_packets")
    deliv = col_float(rows, "delivered_packets")
    dbytes = col_float(rows, "delivered_bytes")
    conn = col_int(rows, "connected_alive_nodes")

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

        # Strictly avoid fabricating 0% when generated_packets in window == 0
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
    ax1.plot(mh_c[m1], mh_wpdr[m1], color=C_MH, marker="o", markersize=2.8, linewidth=2.0, label="Minimum-Hop (PDR cửa sổ 50r)")
    ax1.plot(lb_c[m2], lb_wpdr[m2], color=C_LB, marker="s", markersize=2.8, linewidth=2.0, label="LB-ECMHR (PDR cửa sổ 50r)")
    ax1.plot(mh_r[mh_r <= x_lim], mh_pdr_cum[mh_r <= x_lim], color=C_MH, linestyle="--", alpha=0.55, label="MH (PDR tích lũy)")
    ax1.plot(lb_r[lb_r <= x_lim], lb_pdr_cum[lb_r <= x_lim], color=C_LB, linestyle="--", alpha=0.55, label="LB (PDR tích lũy)")

    if mh_s.get("functional_50_round") and mh_s["functional_50_round"] <= x_lim:
        ax1.axvline(mh_s["functional_50_round"], color=C_MH, linestyle=":", alpha=0.75, label=f"MH Func50={mh_s['functional_50_round']}")
    if lb_s.get("functional_50_round") and lb_s["functional_50_round"] <= x_lim:
        ax1.axvline(lb_s["functional_50_round"], color=C_LB, linestyle=":", alpha=0.75, label=f"LB Func50={lb_s['functional_50_round']}")

    ax1.set_title(f"(a) PDR theo cửa sổ 50 round và PDR tích lũy (0 - {x_lim}r)", fontsize=10.8, fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("Packet Delivery Ratio (%)")
    ax1.set_ylim(-3, 105)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", fontsize=7.6)

    ax2.plot(mh_c[m1], mh_wgp[m1], color=C_MH, marker="o", markersize=2.8, linewidth=2.0, label="Minimum-Hop (Goodput cửa sổ 50r)")
    ax2.plot(lb_c[m2], lb_wgp[m2], color=C_LB, marker="s", markersize=2.8, linewidth=2.0, label="LB-ECMHR (Goodput cửa sổ 50r)")
    ax2.set_title(f"(b) Thông lượng hữu ích tại Sink - Goodput (0 - {x_lim}r)", fontsize=10.8, fontweight="bold")
    ax2.set_xlabel("Round")
    ax2.set_ylabel("Goodput (bit/s)")
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right", fontsize=8.2)

    fig.suptitle("Hình 4: Hiệu năng truyền dữ liệu theo thời gian - PDR và Goodput (Seed 42)", fontsize=12.5, fontweight="bold")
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

    ax1.plot(mh_r, mh_mib, color=C_MH, linewidth=2.1, label=f"Minimum-Hop (Cuối: {mh_s['delivered_data_mib']:.2f} MiB)")
    ax1.plot(lb_r, lb_mib, color=C_LB, linewidth=2.1, label=f"LB-ECMHR (Cuối: {lb_s['delivered_data_mib']:.2f} MiB)")

    gain_pct = (lb_s["delivered_packets"] / mh_s["delivered_packets"] - 1.0) * 100.0
    ax1.annotate(
        f"+{gain_pct:.1f}% gói tin đến Sink\n({lb_s['delivered_packets']:,} vs {mh_s['delivered_packets']:,})",
        xy=(lb_r[-1] * 0.55, lb_mib[-1]),
        xytext=(0, -35),
        textcoords="offset points",
        ha="center",
        fontsize=8.5,
        color=C_LB,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="#EEF6FC", ec=C_LB, lw=0.8),
    )

    ax1.set_title("(a) Tổng lượng dữ liệu hữu ích về Sink lũy kế", fontsize=11, fontweight="bold")
    ax1.set_xlabel("Round")
    ax1.set_ylabel("Dữ liệu nhận tại Sink (MiB)")
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="lower right", fontsize=8.5)

    ax2.plot(mh_r, mh_sched, color=C_MH, linewidth=2.1, label=f"Minimum-Hop (Cuối LND: {mh_s['delivered_ratio_scheduled']*100:.2f}%)")
    ax2.plot(lb_r, lb_sched, color=C_LB, linewidth=2.1, label=f"LB-ECMHR (Cuối LND: {lb_s['delivered_ratio_scheduled']*100:.2f}%)")
    ax2.set_title("(b) Tỷ lệ đáp ứng lịch quan trắc lũy kế (500 gói/round)", fontsize=11, fontweight="bold")
    ax2.set_xlabel("Round")
    ax2.set_ylabel("Scheduled Delivery Ratio (%)")
    ax2.set_ylim(0, 105)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right", fontsize=8.5)

    fig.suptitle("Hình 5: Sản lượng dữ liệu thu thập và hiệu quả đáp ứng lịch quan trắc (Seed 42)", fontsize=12.5, fontweight="bold")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig5_cumulative_data_and_schedule.png", bbox_inches="tight")
    plt.close(fig)


def _plot_energy_vs_dist_panel(ax, mh_snap: dict, lb_snap: dict, title: str):
    mh_d = np.array([n["distance_to_sink_m"] for n in mh_snap["nodes"]])
    mh_e = np.array([n["remaining_energy_j"] for n in mh_snap["nodes"]])
    lb_d = np.array([n["distance_to_sink_m"] for n in lb_snap["nodes"]])
    lb_e = np.array([n["remaining_energy_j"] for n in lb_snap["nodes"]])

    ax.axvspan(0, 250, color="#FCE8E6", alpha=0.5, label="Vùng 1-hop (R <= 250 m)")
    ax.scatter(mh_d, mh_e, color=C_MH, alpha=0.28, s=11, label="MH (từng sensor)")
    ax.scatter(lb_d, lb_e, color=C_LB, alpha=0.28, s=11, label="LB (từng sensor)")

    bins = np.arange(0, 1550, 150)
    bc, mh_means, lb_means = [], [], []
    for i in range(len(bins) - 1):
        m_mh = (mh_d >= bins[i]) & (mh_d < bins[i + 1])
        m_lb = (lb_d >= bins[i]) & (lb_d < bins[i + 1])
        if np.any(m_mh) and np.any(m_lb):
            bc.append(0.5 * (bins[i] + bins[i + 1]))
            mh_means.append(np.mean(mh_e[m_mh]))
            lb_means.append(np.mean(lb_e[m_lb]))

    ax.plot(bc, mh_means, color=C_MH, marker="o", linewidth=2.2, markersize=4.5, label="MH (TB theo vùng khoảng cách)")
    ax.plot(bc, lb_means, color=C_LB, marker="s", linewidth=2.2, markersize=4.5, label="LB (TB theo vùng khoảng cách)")
    ax.axhline(4.0, color="#666666", linestyle=":", linewidth=1.0, label="Ngưỡng 20% E0 (4,0 J)")
    ax.set_title(title, fontsize=10.2, fontweight="bold")
    ax.set_xlabel("Khoảng cách tới Sink (m)")
    ax.set_ylabel("Năng lượng còn lại (J)")
    ax.set_xlim(0, 1480)
    ax.set_ylim(-0.6, 20.8)
    ax.grid(True, linestyle="--", alpha=0.35)


def fig6_energy_hole(snaps: dict, main_sum: dict):
    mh_snaps = snaps["minimum_hop"]
    lb_snaps = snaps["lb_ecmhr"]

    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.6))

    # Panel A: Same-round at MH FND round (Round 101: MH FND vs LB intact)
    mh_fnd = main_sum["full_lifecycle_seed42"]["minimum_hop"]["fnd_round"]
    key_fnd = f"round_{mh_fnd}"
    mh_at_mh_fnd = mh_snaps.get(key_fnd) or mh_snaps.get("milestone_FND")
    lb_at_mh_fnd = lb_snaps.get(key_fnd) or lb_snaps.get("round_100")
    if mh_at_mh_fnd and lb_at_mh_fnd and mh_at_mh_fnd["round"] == lb_at_mh_fnd["round"]:
        _plot_energy_vs_dist_panel(
            axes[0, 0], mh_at_mh_fnd, lb_at_mh_fnd,
            f"(a) So sánh cùng Round {mh_fnd} (thời điểm MH đạt FND)",
        )
    else:
        _plot_energy_vs_dist_panel(
            axes[0, 0], mh_snaps["round_500"], lb_snaps["round_500"],
            "(a) So sánh cùng Round 500",
        )
    axes[0, 0].legend(loc="lower right", fontsize=7.5, ncol=2)

    # Panel B: Same-round at Round 1,000 (MH lost 77 nodes, LB still 500/500 alive)
    _plot_energy_vs_dist_panel(
        axes[0, 1], mh_snaps["round_1000"], lb_snaps["round_1000"],
        "(b) So sánh cùng Round 1.000 (MH chết 77 nút, LB còn 500/500)",
    )
    axes[0, 1].legend(loc="lower right", fontsize=7.5, ncol=2)

    # Panel C: Same-round at Round 2,000
    _plot_energy_vs_dist_panel(
        axes[1, 0], mh_snaps["round_2000"], lb_snaps["round_2000"],
        "(c) So sánh cùng Round 2.000 (hệ quả Energy Hole trên đường bao 1-hop)",
    )
    axes[1, 0].legend(loc="lower right", fontsize=7.5, ncol=2)

    # Panel D: Milestone comparison (Mean energy profile by distance at FND and HND)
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

    ax4.axvspan(0, 250, color="#FCE8E6", alpha=0.5, label="Vùng 1-hop (R <= 250 m)")
    ax4.plot(bc, binned_mean(mh_snaps["milestone_FND"]), color=C_MH, marker="o", linewidth=2.0, label=f"MH tại FND (r={mh_fnd})")
    ax4.plot(bc, binned_mean(lb_snaps["milestone_FND"]), color=C_LB, marker="s", linewidth=2.0, label=f"LB tại FND (r={lb_fnd_r})")
    ax4.plot(bc, binned_mean(mh_snaps["milestone_HND"]), color=C_MH, linestyle="--", marker="^", linewidth=1.8, label=f"MH tại HND (r={mh_hnd_r})")
    ax4.plot(bc, binned_mean(lb_snaps["milestone_HND"]), color=C_LB, linestyle="--", marker="D", linewidth=1.8, label=f"LB tại HND (r={lb_hnd_r})")
    ax4.set_title("(d) So sánh theo cột mốc FND và HND (ghi rõ số round)", fontsize=10.2, fontweight="bold")
    ax4.set_xlabel("Khoảng cách tới Sink (m)")
    ax4.set_ylabel("Năng lượng trung bình còn lại (J)")
    ax4.set_xlim(0, 1480)
    ax4.set_ylim(-0.4, 20.8)
    ax4.grid(True, linestyle="--", alpha=0.35)
    ax4.legend(loc="best", fontsize=8)

    fig.suptitle("Hình 6: Phân tích Energy Hole - Năng lượng còn lại theo khoảng cách tới Sink (Seed 42)", fontsize=12.5, fontweight="bold")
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

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15.5, 5.0))

    # Panel 1: 1-hop ring sorted load distribution at Round 2000
    ax1.plot(ranks, l1_mh, color=C_MH, marker="o", markersize=4, linewidth=2.0, label="Minimum-Hop")
    ax1.plot(ranks, l1_ec, color=C_EC, marker="^", markersize=4, linewidth=2.0, label="EC-only (tắt Load Balancing)")
    ax1.plot(ranks, l1_lb, color=C_LB, marker="s", markersize=4, linewidth=2.0, label="LB-ECMHR")
    ax1.set_title(f"(a) Phân bố tải trên {len(ranks)} nút vùng 1-hop (R2000)", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("Thứ hạng nút 1-hop (tải giảm dần)")
    ax1.set_ylabel("Số gói tin chuyển tiếp lũy kế")
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", fontsize=8)

    # Panel 2: Peak Relay Load (1-hop = network peak) at R1000 & R2000
    r1_sum = ablation_sum["round_1000_seed42"]
    r2_sum = ablation_sum["round_2000_seed42"]
    x = np.arange(2)
    w = 0.25
    mh_peaks = [r1_sum["minimum_hop"]["peak_relay_load_1hop"], r2_sum["minimum_hop"]["peak_relay_load_1hop"]]
    ec_peaks = [r1_sum["ec_only"]["peak_relay_load_1hop"], r2_sum["ec_only"]["peak_relay_load_1hop"]]
    lb_peaks = [r1_sum["lb_ecmhr"]["peak_relay_load_1hop"], r2_sum["lb_ecmhr"]["peak_relay_load_1hop"]]

    b1 = ax2.bar(x - w, mh_peaks, width=w, color=C_MH, label="Minimum-Hop")
    b2 = ax2.bar(x, ec_peaks, width=w, color=C_EC, label="EC-only")
    b3 = ax2.bar(x + w, lb_peaks, width=w, color=C_LB, label="LB-ECMHR")
    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 300, f"{int(h):,}", ha="center", va="bottom", fontsize=7.5)
    ax2.set_xticks(x)
    ax2.set_xticklabels(["Round 1.000", "Round 2.000"], fontsize=9)
    ax2.set_ylabel("Peak Relay Load (gói tin)")
    ax2.set_ylim(0, max(mh_peaks + ec_peaks + lb_peaks) * 1.18)
    ax2.set_title("(b) Đỉnh tải chuyển tiếp cực đại (Peak Load)", fontsize=10.5, fontweight="bold")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=8)

    # Panel 3: Relay Load CV on fixed 1-hop set and all 500 nodes at R2000
    cv_cats = ["CV 1-hop cố định\n(26 nút)", "CV toàn mạng\n(500 nút)"]
    mh_cvs = [r2_sum["minimum_hop"]["cumulative_relay_load_cv_1hop"], r2_sum["minimum_hop"]["cumulative_relay_load_cv_all"]]
    ec_cvs = [r2_sum["ec_only"]["cumulative_relay_load_cv_1hop"], r2_sum["ec_only"]["cumulative_relay_load_cv_all"]]
    lb_cvs = [r2_sum["lb_ecmhr"]["cumulative_relay_load_cv_1hop"], r2_sum["lb_ecmhr"]["cumulative_relay_load_cv_all"]]

    c1 = ax3.bar(x - w, mh_cvs, width=w, color=C_MH, label="Minimum-Hop")
    c2 = ax3.bar(x, ec_cvs, width=w, color=C_EC, label="EC-only")
    c3 = ax3.bar(x + w, lb_cvs, width=w, color=C_LB, label="LB-ECMHR")
    for bars in (c1, c2, c3):
        for bar in bars:
            h = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width() / 2, h + 0.03, f"{h:.3f}", ha="center", va="bottom", fontsize=7.5)
    ax3.set_xticks(x)
    ax3.set_xticklabels(cv_cats, fontsize=8.5)
    ax3.set_ylabel("Hệ số biến thiên tải chuyển tiếp (CV)")
    ax3.set_ylim(0, max(mh_cvs + ec_cvs + lb_cvs) * 1.20)
    ax3.set_title("(c) Relay Load CV tại Round 2.000 (càng thấp càng đều)", fontsize=10.5, fontweight="bold")
    ax3.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax3.legend(loc="upper left", fontsize=8)

    fig.suptitle("Hình 7: Cân bằng tải chuyển tiếp - So sánh Minimum-Hop, EC-only và LB-ECMHR (Seed 42)", fontsize=12.5, fontweight="bold")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "lean_fig7_relay_load_balancing.png", bbox_inches="tight")
    plt.close(fig)


def fig8_aes_ccm_overhead(crypto_sum: dict):
    p = crypto_sum["plaintext_50r"]
    a = crypto_sum["aes_128_ccm_8_50r"]
    d = crypto_sum["deltas_pct"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))

    # Panel A: Energy comparison (Radio, Basal, Total; note CPU is ~3.6e-4 J)
    cats = ["Radio Energy\n(TX + RX)", "Basal Energy\n(0,002 J/round)", "Tổng năng lượng\n(Radio + Basal + CPU)"]
    p_vals = [p["radio_energy_consumed_j"], p["basal_energy_consumed_j"], p["total_energy_consumed_j"]]
    a_vals = [a["radio_energy_consumed_j"], a["basal_energy_consumed_j"], a["total_energy_consumed_j"]]

    x = np.arange(len(cats))
    w = 0.34
    b1 = ax1.bar(x - w / 2, p_vals, width=w, color="#4C72B0", label="Plaintext (64 B payload)")
    b2 = ax1.bar(x + w / 2, a_vals, width=w, color="#DD8452", label="AES-128-CCM-8 (64 B + 8 B tag = 72 B)")

    for bar in b1:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{h:.2f} J", ha="center", va="bottom", fontsize=8)
    for i, bar in enumerate(b2):
        h = bar.get_height()
        if i == 0:
            lbl = f"{h:.2f} J\n(+{d['radio_energy_pct']:.2f}%)"
        elif i == 1:
            lbl = f"{h:.2f} J\n(0,00%)"
        else:
            lbl = f"{h:.2f} J\n(+{d['total_energy_pct']:.2f}%)"
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 1.5, lbl, ha="center", va="bottom", fontsize=7.8, fontweight="bold")

    ax1.text(
        0.35, 0.78,
        f"CPU Crypto Energy: {a['crypto_cpu_energy_j']*1000:.4f} mJ (~0,0002% tổng E)\n"
        f"Xác thực thất bại: {a['extra']['crypto_auth_failures']} gói | Hỏng giải mã: 0",
        transform=ax1.transAxes,
        ha="center", va="top", fontsize=8.0,
        bbox=dict(boxstyle="round,pad=0.35", fc="#F7F9FB", ec="#888888", lw=0.8),
    )
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=8.5)
    ax1.set_ylabel("Năng lượng tiêu thụ sau 50 round (J)")
    ax1.set_ylim(0, max(a_vals) * 1.34)
    ax1.set_title("(a) Phân rã năng lượng 50 round (có E_basal = 0,002 J/round)", fontsize=10.8, fontweight="bold")
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", fontsize=8)

    # Panel B: Delay & PDR comparison
    p_ext = p["extra"]
    a_ext = a["extra"]
    p_tx = p_ext["total_transmission_time_ms"] / p["delivered_packets"]
    p_prop_proc = (p_ext["total_propagation_delay_ms"] + p_ext["total_processing_delay_ms"]) / p["delivered_packets"]

    a_tx = a_ext["total_transmission_time_ms"] / a["delivered_packets"]
    a_crypto = (a_ext["crypto_total_enc_time_ms"] + a_ext["crypto_total_dec_time_ms"]) / a["delivered_packets"]
    a_prop_proc = (
        a_ext["total_propagation_delay_ms"] + a_ext["total_processing_delay_ms"]
    ) / a["delivered_packets"] - a_crypto

    modes = ["Plaintext\n(64 B)", "AES-128-CCM-8\n(72 B + AAD 12 B)"]
    xm = np.arange(2)
    tx_arr = np.array([p_tx, a_tx])
    pr_arr = np.array([p_prop_proc, a_prop_proc])
    cr_arr = np.array([0.0, a_crypto])

    ax2.bar(xm, tx_arr, width=0.46, color="#2B7BBA", label="Thời gian truyền dẫn (Serialization)")
    ax2.bar(xm, pr_arr, bottom=tx_arr, width=0.46, color="#55A868", label="Lan truyền + Xử lý chuyển tiếp tại hop")
    ax2.bar(xm, cr_arr, bottom=tx_arr + pr_arr, width=0.46, color="#C44E52", label="Xử lý mật mã (Enc + Dec CPU)")

    totals_d = tx_arr + pr_arr + cr_arr
    ax2.text(0, totals_d[0] + 0.18, f"Tổng: {p['average_delay_ms']:.3f} ms\nPDR: {p['pdr']*100:.2f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax2.text(
        1, totals_d[1] + 0.18,
        f"Tổng: {a['average_delay_ms']:.3f} ms (+{d['delay_ms_pct']:.2f}%)\n"
        f"Crypto: {a_crypto:.3f} ms | PDR: {a['pdr']*100:.2f}%",
        ha="center", va="bottom", fontsize=8.5, fontweight="bold",
    )

    ax2.set_xticks(xm)
    ax2.set_xticklabels(modes, fontsize=9)
    ax2.set_ylabel("Độ trễ đầu-cuối trung bình - E2E Delay (ms)")
    ax2.set_ylim(0, max(totals_d) * 1.32)
    ax2.set_title("(b) Phân rã độ trễ đầu-cuối (E2E Delay) và PDR", fontsize=10.8, fontweight="bold")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=8)

    fig.suptitle("Hình 8: Chi phí bảo mật nhẹ AES-128-CCM-8 so với Plaintext (LB-ECMHR, Seed 42, 50 round)", fontsize=12.5, fontweight="bold")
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
