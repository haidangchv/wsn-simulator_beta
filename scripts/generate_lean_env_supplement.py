from __future__ import annotations

from collections import Counter
from copy import deepcopy
import csv
import json
from pathlib import Path
import sys
import time
import yaml

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.network import WirelessSensorNetwork
from environment.analyzer import EnvironmentalAnalyzer
from environment.degradation import ZoneHistoryTracker, calculate_zone_degradation
from environment.interpolation import create_idw_grid
from simulation.simulator import WSNSimulator
from topology.deployment import create_sink, deploy_sensors

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 300
plt.rcParams["savefig.dpi"] = 300

FIG_DIR = ROOT / "docs" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR = ROOT / "outputs" / "lean_research"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def load_base_config() -> dict:
    with open(ROOT / "config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def make_sim(
    base_cfg: dict,
    alg: str,
    env_enabled: bool = True,
    crypto_enabled: bool = True,
) -> WSNSimulator:
    cfg = deepcopy(base_cfg)
    cfg["routing"]["algorithm"] = alg
    cfg["environment"]["enabled"] = bool(env_enabled)
    cfg["packet_crypto"]["enabled"] = bool(crypto_enabled)
    cfg["checkpoint"]["auto_save"] = False

    sensors = deploy_sensors(cfg)
    sink = create_sink(cfg)
    net = WirelessSensorNetwork(sensors=sensors, sink=sink)
    net.build_topology()
    return WSNSimulator(network=net, config=cfg, routing_algorithm=alg)


def dist_band(d: float) -> int:
    if d < 300.0:
        return 0
    if d < 600.0:
        return 1
    if d < 1000.0:
        return 2
    return 3


# ==============================================================================
# PART 1: 192-Round (8-Day) Integrated Environmental Analysis (LB-ECMHR + AES)
# ==============================================================================
def run_192r_env_analysis(base_cfg: dict) -> dict:
    print("[1/3] Running 192-round (8-day) environmental simulation (LB-ECMHR + AES-128-CCM-8, E_basal=0.002)...", flush=True)
    t0 = time.time()
    sim = make_sim(base_cfg, "lb_ecmhr", env_enabled=True, crypto_enabled=True)
    analyzer = EnvironmentalAnalyzer(sim.config)
    tracker = ZoneHistoryTracker()

    for r in range(1, 193):
        sim.run_round()
        if r in (24, 48, 72, 96, 120, 144, 168, 192):
            zs = analyzer.build_zone_snapshot(sim.environment_collector, r)
            tracker.record_snapshot(zs, r)

    m192 = sim.get_metrics()
    assert m192["crypto_auth_failures"] == 0
    assert m192["pdr"] == 1.0

    # --- Fig 4.5: 5 IDW Spatial Heatmaps at Round 192 ---
    fig, axes = plt.subplots(2, 3, figsize=(15.5, 9.8))
    panels = [
        ("temperature", "Nhiệt độ không khí (°C)", "RdYlBu_r", (20, 40), "°C"),
        ("humidity", "Độ ẩm tương đối (%)", "YlGnBu", (30, 95), "%"),
        ("pm25", "Nồng độ bụi mịn PM2.5 (µg/m³)", "YlOrRd", (10, 120), "µg/m³"),
        ("wind", "Tốc độ gió (m/s)", "Purples", (0.5, 7.0), "m/s"),
        ("water_quality", "Chất lượng nguồn nước (Điểm 0-100)", "Blues", (30, 95), "Điểm"),
    ]

    env_stats = {}
    for idx, (stype, title, cmap, (vmin, vmax), unit) in enumerate(panels):
        ax = axes[idx // 3][idx % 3]
        snap = analyzer.latest_sensor_snapshot(sim.environment_collector, 192, stype)
        gx, gy, gz = create_idw_grid(snap, 2000, 2000, resolution=70, power=2.0)
        im = ax.imshow(gz, extent=[0, 2000, 0, 2000], origin="lower", cmap=cmap, vmin=vmin, vmax=vmax, aspect="equal")
        ax.scatter([1000], [1000], marker="*", s=160, color="#ef4444", edgecolor="black", lw=0.8, zorder=5)
        ax.set_title(title, fontsize=11, fontweight="bold")
        ax.set_xlabel("Tọa độ X (m)", fontsize=9.5)
        ax.set_ylabel("Tọa độ Y (m)", fontsize=9.5)
        cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        cbar.set_label(unit, fontsize=9)
        env_stats[stype] = {
            "min": round(float(np.nanmin(gz)), 2),
            "max": round(float(np.nanmax(gz)), 2),
            "mean": round(float(np.nanmean(gz)), 2),
        }

    ax_info = axes[1][2]
    ax_info.axis("off")
    summary_box = (
        "CẤU HÌNH NỘI SUY 5 CHỈ SỐ MÔI TRƯỜNG\n"
        "-----------------------------------------\n"
        "- Thuật toán nội suy: IDW (p = 2, lưới 70x70)\n"
        "- Quy mô mạng: 500 cảm biến (100 nút/loại)\n"
        "- Bán kính R = 250 m | Hỗ trợ tin cậy: 450 m\n"
        "- E0 = 20,0 J | E_basal = 0,002 J/round\n"
        "- Bảo mật: AES-128-CCM-8 (0 lỗi xác thực)\n"
        "- Chu kỳ: 1 giờ/round (24 round/ngày)\n"
        "- Sink (ngôi sao đỏ): tâm (1000 m, 1000 m)\n"
        "- Trọng số ELQI (EPI): Nhiệt độ 44,4%, PM2.5\n"
        "  25,2%, Nước 13,3%, Gió 9,0%, Độ ẩm 8,1%"
    )
    ax_info.text(
        0.04, 0.5, summary_box, va="center", ha="left", fontsize=9.4,
        bbox=dict(boxstyle="round,pad=0.75", facecolor="#f8fafc", edgecolor="#94a3b8", lw=1.2)
    )
    fig.suptitle(
        "BẢN ĐỒ NỘI SUY KHÔNG GIAN IDW 5 CHỈ SỐ MÔI TRƯỜNG TẠI SINK (ROUND 192 - CẤU HÌNH 0,002 J)",
        fontsize=12.6, fontweight="bold", y=0.99
    )
    fig.tight_layout()
    fig.savefig(FIG_DIR / "hinh_4_5_env_5_heatmaps.png", bbox_inches="tight")
    plt.close(fig)

    # --- Fig 4.9: 192-hour Environmental Time Series at Sink ---
    df_rec = sim.environment_collector.received_dataframe()
    fig, axes = plt.subplots(2, 3, figsize=(15.5, 9.2))
    ts_panels = [
        ("temperature", "Nhiệt độ không khí (°C)", "#ea580c", "°C"),
        ("humidity", "Độ ẩm tương đối (%)", "#0284c7", "%"),
        ("pm25", "Nồng độ bụi mịn PM2.5 (µg/m³)", "#dc2626", "µg/m³"),
        ("wind", "Tốc độ gió (m/s)", "#7c3aed", "m/s"),
        ("water_quality", "Chất lượng nguồn nước (Điểm 0-100)", "#059669", "Điểm"),
    ]
    r_axis = np.arange(1, 193)
    ts_stats = {}
    for idx, (stype, title, col, unit) in enumerate(ts_panels):
        ax = axes[idx // 3][idx % 3]
        sub = df_rec[df_rec["sensor_type"] == stype]
        grp = sub.groupby("round")["value"]
        mean_s = grp.mean().reindex(r_axis)
        p10 = grp.quantile(0.10).reindex(r_axis)
        p90 = grp.quantile(0.90).reindex(r_axis)
        ax.fill_between(r_axis, p10, p90, color=col, alpha=0.16, label="Khoảng P10-P90 toàn mạng")
        ax.plot(r_axis, mean_s, color=col, lw=1.8, label="Trung bình tại Sink")
        ax.set_title(title, fontsize=11, fontweight="bold")
        ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)", fontsize=9.5)
        ax.set_ylabel(unit, fontsize=9.5)
        ax.grid(True, linestyle=":", alpha=0.5)
        ax.legend(loc="best", fontsize=8.5)
        ts_stats[stype] = {
            "hourly_mean_min": round(float(mean_s.min()), 2),
            "hourly_mean_max": round(float(mean_s.max()), 2),
            "overall_mean": round(float(sub["value"].mean()), 2),
        }

    ax_note = axes[1][2]
    ax_note.axis("off")
    note_txt = (
        "ĐẶC TÍNH CHUỖI THỜI GIAN MÔI TRƯỜNG (8 NGÀY)\n"
        "----------------------------------------------\n"
        "- Thời gian quan sát: 192 rounds (8 ngày liên tục)\n"
        "- Chu kỳ ngày-đêm 24h: Nhiệt độ đạt đỉnh ~14h,\n"
        "  độ ẩm biến thiên ngược pha với nhiệt độ.\n"
        "- Đỉnh giao thông: PM2.5 tăng lúc 08h & 18h,\n"
        "  cộng hưởng đợt ô nhiễm giữa tuần (ngày 3-4).\n"
        "- Quá trình AR(1) (ρ = 0,72): Chuyển tiếp vật lý\n"
        "  mượt mà giữa các giờ kế tiếp.\n"
        "- Mạng & Bảo mật: PDR = 100%, AES-128-CCM-8,\n"
        "  năng lượng nền E_basal = 0,002 J/nút/round."
    )
    ax_note.text(
        0.04, 0.5, note_txt, va="center", ha="left", fontsize=9.3,
        bbox=dict(boxstyle="round,pad=0.75", facecolor="#f8fafc", edgecolor="#94a3b8", lw=1.2)
    )
    fig.suptitle(
        "CHUỖI THỜI GIAN 5 CHỈ SỐ MÔI TRƯỜNG THU NHẬN TẠI SINK (192 ROUNDS = 8 NGÀY)",
        fontsize=12.8, fontweight="bold", y=0.99
    )
    fig.tight_layout()
    fig.savefig(FIG_DIR / "hinh_4_9_env_5_timeseries.png", bbox_inches="tight")
    plt.close(fig)

    # --- Zone Maps (Fig 4.7 ELQI, Fig 4.6 Degradation, Fig 4.8 Confidence) ---
    hist_df = tracker.dataframe()
    deg_df = calculate_zone_degradation(hist_df, sim.config, current_round=192)
    z_latest = hist_df[hist_df["round"] == 192].copy().reset_index(drop=True)
    assert len(z_latest) == 100

    # Fig 4.7: ELQI 100 Zones
    elqi_mat = z_latest.pivot(index="row", columns="column", values="elqi").to_numpy()
    bounds = [0, 35, 50, 65, 80, 100.01]
    colors = ["#d73027", "#fc8d59", "#fee08b", "#91cf60", "#1a9850"]
    cmap_elqi = ListedColormap(colors)
    norm_elqi = BoundaryNorm(bounds, cmap_elqi.N)

    fig, ax = plt.subplots(figsize=(9.6, 8.2))
    im = ax.imshow(
        elqi_mat, extent=[0, 2000, 0, 2000], origin="lower",
        cmap=cmap_elqi, norm=norm_elqi, aspect="equal"
    )
    for pos in range(0, 2001, 200):
        ax.axhline(pos, color="#475569", lw=0.6, alpha=0.6)
        ax.axvline(pos, color="#475569", lw=0.6, alpha=0.6)
    for _, z in z_latest.iterrows():
        val = z["elqi"]
        txt_color = "white" if (val >= 80 or val < 35) else "#0f172a"
        ax.text(
            z["center_x"], z["center_y"], f"{z['zone_id']}\n{val:.1f}",
            ha="center", va="center", fontsize=7.8, fontweight="bold", color=txt_color
        )
    ax.scatter(
        [1000], [1000], marker="*", s=280, color="#d946ef",
        edgecolor="black", lw=1.1, zorder=10, label="Trạm thu Sink (1000, 1000)"
    )
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=1, frameon=True, fontsize=9.5)
    cbar = fig.colorbar(im, ax=ax, ticks=[17.5, 42.5, 57.5, 72.5, 90.0], fraction=0.046, pad=0.04)
    cbar.ax.set_yticklabels(
        ["Rất kém\n(<35)", "Kém\n(35-50)", "Trung bình\n(50-65)", "Tốt\n(65-80)", "Rất tốt\n(80-100)"],
        fontsize=9.5
    )
    cbar.set_label("Xếp hạng ELQI (Trọng số EPI - Thang 0-100)", fontsize=10.5, fontweight="bold")
    ax.set_title("BẢN ĐỒ CHỈ SỐ ELQI 100 PHÂN KHU QUAN TRẮC (10x10 ZONES, TRỌNG SỐ EPI)", fontsize=12.0, fontweight="bold", pad=12)
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    fig.tight_layout()
    fig.savefig(FIG_DIR / "hinh_4_7_elqi_100_zones_fixed.png", bbox_inches="tight")
    plt.close(fig)

    # Fig 4.6: Degradation Map
    deg_merged = z_latest[["zone_id", "row", "column", "center_x", "center_y"]].merge(
        deg_df[["zone_id", "delta_elqi"]], on="zone_id", how="left"
    )
    deg_mat = deg_merged.pivot(index="row", columns="column", values="delta_elqi").to_numpy()
    vmax_abs = max(5.0, float(np.nanmax(np.abs(deg_mat))))
    fig, ax = plt.subplots(figsize=(9.4, 8.2))
    im = ax.imshow(
        deg_mat, extent=[0, 2000, 0, 2000], origin="lower",
        cmap="RdYlGn", vmin=-vmax_abs, vmax=vmax_abs, aspect="equal"
    )
    for pos in range(0, 2001, 200):
        ax.axhline(pos, color="#475569", lw=0.6, alpha=0.6)
        ax.axvline(pos, color="#475569", lw=0.6, alpha=0.6)
    for _, z in deg_merged.iterrows():
        dv = z["delta_elqi"]
        txt = f"{dv:+.1f}" if pd.notna(dv) else "N/A"
        ax.text(z["center_x"], z["center_y"], txt, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#0f172a")
    ax.scatter([1000], [1000], marker="*", s=280, color="#2563eb", edgecolor="black", lw=1.1, zorder=10, label="Trạm thu Sink (1000, 1000)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=1, frameon=True, fontsize=9.5)
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("ΔELQI (So với 7 ngày trước - 168 rounds)", fontsize=10.5, fontweight="bold")
    ax.set_title("BẢN ĐỒ XU HƯỚNG SUY GIẢM CHẤT LƯỢNG MÔI TRƯỜNG (DEGRADATION MAP 10x10)", fontsize=11.8, fontweight="bold", pad=12)
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    fig.tight_layout()
    fig.savefig(FIG_DIR / "hinh_4_6_degradation_map_fixed.png", bbox_inches="tight")
    plt.close(fig)

    # Fig 4.8: Confidence Map
    conf_mat = z_latest.pivot(index="row", columns="column", values="confidence").to_numpy()
    fig, ax = plt.subplots(figsize=(9.4, 8.2))
    im = ax.imshow(
        conf_mat, extent=[0, 2000, 0, 2000], origin="lower",
        cmap="Blues", vmin=0.40, vmax=1.00, aspect="equal"
    )
    for pos in range(0, 2001, 200):
        ax.axhline(pos, color="#475569", lw=0.6, alpha=0.5)
        ax.axvline(pos, color="#475569", lw=0.6, alpha=0.5)
    for _, z in z_latest.iterrows():
        cv = z["confidence"]
        txt_color = "white" if cv >= 0.72 else "#0f172a"
        ax.text(z["center_x"], z["center_y"], f"{cv*100:.0f}%", ha="center", va="center", fontsize=8.5, fontweight="bold", color=txt_color)
    ax.scatter([1000], [1000], marker="*", s=280, color="#ef4444", edgecolor="black", lw=1.1, zorder=10, label="Trạm thu Sink (1000, 1000)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=1, frameon=True, fontsize=9.5)
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Độ tin cậy dữ liệu nội suy (Confidence 0,0 - 1,0)", fontsize=10.5, fontweight="bold")
    ax.set_title("BẢN ĐỒ MỨC ĐỘ TIN CẬY DỮ LIỆU NỘI SUY (CONFIDENCE MAP 10x10 ZONES)", fontsize=11.8, fontweight="bold", pad=12)
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    fig.tight_layout()
    fig.savefig(FIG_DIR / "hinh_4_8_confidence_map_fixed.png", bbox_inches="tight")
    plt.close(fig)

    zone_stats = {
        "round": 192,
        "elqi_min": round(float(elqi_mat.min()), 2),
        "elqi_max": round(float(elqi_mat.max()), 2),
        "elqi_mean": round(float(elqi_mat.mean()), 2),
        "rating_counts": {str(k): int(v) for k, v in z_latest["rating"].value_counts().to_dict().items()},
        "good_zones_ids": sorted(z_latest[z_latest["elqi"] < 80.0]["zone_id"].tolist()),
        "delta_elqi_min": round(float(np.nanmin(deg_mat)), 2),
        "delta_elqi_max": round(float(np.nanmax(deg_mat)), 2),
        "confidence_min_pct": round(float(conf_mat.min() * 100.0), 1),
        "confidence_max_pct": round(float(conf_mat.max() * 100.0), 1),
        "confidence_mean_pct": round(float(conf_mat.mean() * 100.0), 1),
        "network_pdr_pct": round(float(m192["pdr"] * 100.0), 2),
        "network_delivered_packets": int(m192["delivered_packets"]),
        "network_total_energy_j": round(float(m192["total_energy_consumed_j"]), 2),
        "network_radio_energy_j": round(float(m192["radio_energy_consumed_j"]), 2),
        "network_basal_energy_j": round(float(m192["basal_energy_consumed_j"]), 2),
    }
    print(f"  Done 192r env analysis in {time.time()-t0:.1f}s | ELQI mean={zone_stats['elqi_mean']}", flush=True)
    return {"idw_stats_r192": env_stats, "timeseries_stats_192r": ts_stats, "zone_stats_r192": zone_stats}


# ==============================================================================
# PART 2: Full-Lifecycle Sensor-Type & Spatial-Band Delivery (0.002 J, Plaintext)
# ==============================================================================
def run_spatial_and_sensor_type_impact(base_cfg: dict) -> dict:
    print("[2/3] Running full-lifecycle environmental delivery breakdown by sensor type & distance (E_basal=0.002)...", flush=True)
    t0 = time.time()
    sensor_types_order = ["temperature", "humidity", "pm25", "wind", "water_quality"]
    st_labels = ["Nhiệt độ", "Độ ẩm", "Bụi PM2.5", "Gió", "Nước"]

    results = {}
    for key, alg in [("mh", "minimum_hop"), ("lb", "lb_ecmhr")]:
        sim = make_sim(base_cfg, alg, env_enabled=False, crypto_enabled=False)
        sx, sy = sim.network.sink.x, sim.network.sink.y
        sensor_band = {s.node_id: dist_band(np.hypot(s.x - sx, s.y - sy)) for s in sim.network.sensors}
        band_nodes_count = Counter(sensor_band.values())
        sensor_type_map = {s.node_id: s.sensor_type for s in sim.network.sensors}

        type_total_deliv = Counter()
        type_r2000_deliv = Counter()
        band_gen_p1 = Counter()   # Round 1 - 1000
        band_deliv_p1 = Counter()
        band_gen_p2 = Counter()   # Round 1001 - 2000
        band_deliv_p2 = Counter()
        band_gen_p3 = Counter()   # Round 2001 - LND
        band_deliv_p3 = Counter()

        phase = {"r": 0}
        orig_tx = sim.transmit_from_sensor

        def wrapped_tx(source_id: int):
            tr = orig_tx(source_id)
            r_now = phase["r"]
            b = sensor_band[source_id]
            st = sensor_type_map[source_id]
            if r_now <= 1000:
                band_gen_p1[b] += 1
                if tr.delivered:
                    band_deliv_p1[b] += 1
            elif r_now <= 2000:
                band_gen_p2[b] += 1
                if tr.delivered:
                    band_deliv_p2[b] += 1
            else:
                band_gen_p3[b] += 1
                if tr.delivered:
                    band_deliv_p3[b] += 1

            if tr.delivered:
                type_total_deliv[st] += 1
                if r_now <= 2000:
                    type_r2000_deliv[st] += 1
            return tr

        sim.transmit_from_sensor = wrapped_tx
        for r in range(1, 10051):
            phase["r"] = r
            sim.run_round()
            if sim.lnd_round is not None:
                break

        m = sim.get_metrics()
        assert sum(type_total_deliv.values()) == m["delivered_packets"]
        results[key] = {
            "fnd_round": m["fnd_round"],
            "lnd_round": m["lnd_round"],
            "delivered_packets": int(m["delivered_packets"]),
            "band_nodes_count": [int(band_nodes_count[b]) for b in range(4)],
            "type_total_deliv": {st: int(type_total_deliv[st]) for st in sensor_types_order},
            "type_r2000_deliv": {st: int(type_r2000_deliv[st]) for st in sensor_types_order},
            "band_pdr_r1_1000": [round(100.0 * band_deliv_p1[b] / max(1, band_gen_p1[b]), 2) for b in range(4)],
            "band_sched_r1_1000": [round(100.0 * band_deliv_p1[b] / max(1, band_nodes_count[b] * 1000), 2) for b in range(4)],
            "band_pdr_r1001_2000": [round(100.0 * band_deliv_p2[b] / max(1, band_gen_p2[b]), 2) for b in range(4)],
            "band_pdr_r2001_lnd": [round(100.0 * band_deliv_p3[b] / max(1, band_gen_p3[b]), 2) for b in range(4)],
        }
        print(f"  [{alg}] LND={m['lnd_round']} | Delivered={m['delivered_packets']} | P1_Sched={results[key]['band_sched_r1_1000']} | P2_PDR={results[key]['band_pdr_r1001_2000']}", flush=True)

    # Verify exact consistency with main_comparison_seed42.json
    main_cmp = json.loads((OUT_DIR / "main_comparison_seed42.json").read_text(encoding="utf-8"))
    assert results["mh"]["delivered_packets"] == main_cmp["full_lifecycle_seed42"]["minimum_hop"]["delivered_packets"]
    assert results["lb"]["delivered_packets"] == main_cmp["full_lifecycle_seed42"]["lb_ecmhr"]["delivered_packets"]

    # Plot Fig 4.2 (3 panels)
    fig, axes = plt.subplots(1, 3, figsize=(16.5, 5.2))
    x = np.arange(len(sensor_types_order))
    w = 0.36
    mh_tot = [results["mh"]["type_total_deliv"][st] for st in sensor_types_order]
    lb_tot = [results["lb"]["type_total_deliv"][st] for st in sensor_types_order]

    b1 = axes[0].bar(x - w / 2, mh_tot, width=w, color="#dc2626", alpha=0.85, label="Minimum-Hop")
    b2 = axes[0].bar(x + w / 2, lb_tot, width=w, color="#2563eb", alpha=0.88, label="LB-ECMHR")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(st_labels, fontsize=9)
    axes[0].set_ylabel("Tổng số mẫu nhận toàn vòng đời (gói)", fontsize=9.5)
    axes[0].set_ylim(0, max(mh_tot + lb_tot) * 1.18)
    axes[0].set_title("(A) Tổng mẫu nhận toàn vòng đời (0 - LND)\n(589.784 LB vs 582.656 MH)", fontsize=10.5, fontweight="bold")
    axes[0].grid(axis="y", linestyle=":", alpha=0.5)
    axes[0].legend(loc="lower right", fontsize=8.5)

    band_labels = ["<300m\n(Cận Sink)", "300-600m\n(Trung tâm)", "600-1000m\n(Ngoại vi)", ">1000m\n(Vùng biên)"]
    xb = np.arange(4)
    mh_sched = results["mh"]["band_sched_r1_1000"]
    lb_sched = results["lb"]["band_sched_r1_1000"]
    axes[1].bar(xb - w / 2, mh_sched, width=w, color="#dc2626", alpha=0.85, label="Minimum-Hop (R1-1000)")
    axes[1].bar(xb + w / 2, lb_sched, width=w, color="#2563eb", alpha=0.88, label="LB-ECMHR (R1-1000)")
    for i in range(4):
        mh_y = mh_sched[i] + 1.5
        lb_y = lb_sched[i] + (5.2 if abs(lb_sched[i] - mh_sched[i]) < 4.5 else 1.5)
        axes[1].text(i - w / 2 - 0.02, mh_y, f"{mh_sched[i]:.1f}%", ha="center", fontsize=7.4, color="#991b1b", fontweight="bold")
        axes[1].text(i + w / 2 + 0.02, lb_y, f"{lb_sched[i]:.1f}%", ha="center", fontsize=7.4, color="#1e40af", fontweight="bold")
    axes[1].set_xticks(xb)
    axes[1].set_xticklabels(band_labels, fontsize=8.8)
    axes[1].set_ylabel("Tỷ lệ đáp ứng lịch quan trắc (%)", fontsize=9.5)
    axes[1].set_ylim(0, 118)
    axes[1].set_title("(B) Tỷ lệ đáp ứng lịch quan trắc theo cự ly\n(Round 1 - Round 1.000, tính cả nút chết)", fontsize=10.3, fontweight="bold")
    axes[1].grid(axis="y", linestyle=":", alpha=0.5)
    axes[1].legend(loc="lower right", fontsize=8.2)

    axes[2].plot(xb, results["mh"]["band_pdr_r1001_2000"], color="#dc2626", marker="o", lw=2.2, linestyle="--", label="MH: Giai đoạn phân mảnh (R1001-2000)")
    axes[2].plot(xb, results["lb"]["band_pdr_r1001_2000"], color="#2563eb", marker="^", lw=2.2, label="LB: Giai đoạn phân mảnh (R1001-2000)")
    axes[2].plot(xb, results["mh"]["band_pdr_r2001_lnd"], color="#991b1b", marker="s", lw=1.4, linestyle=":", label="MH: Hậu phân mảnh (R2001-LND)")
    axes[2].plot(xb, results["lb"]["band_pdr_r2001_lnd"], color="#1e40af", marker="d", lw=1.4, linestyle=":", label="LB: Hậu phân mảnh (R2001-LND)")
    axes[2].set_xticks(xb)
    axes[2].set_xticklabels(band_labels, fontsize=8.8)
    axes[2].set_ylabel("Tỷ lệ nhận tin tại Sink (%)", fontsize=9.5)
    axes[2].set_ylim(-4, 108)
    axes[2].set_title("(C) Suy giảm theo vùng khi vào Energy Hole\n(Round 1.001-2.000 & R2.001-LND)", fontsize=10.5, fontweight="bold")
    axes[2].grid(True, linestyle=":", alpha=0.5)
    axes[2].legend(loc="upper right", fontsize=7.8)

    fig.suptitle(
        "ẢNH HƯỞNG CỦA ĐỊNH TUYẾN ĐẾN THU THẬP DỮ LIỆU MÔI TRƯỜNG (E0 = 20 J, R = 250 m, E_basal = 0,002 J/r)",
        fontsize=12.4, fontweight="bold", y=1.02
    )
    fig.tight_layout()
    fig.savefig(FIG_DIR / "hinh_4_2_network_env_impact.png", bbox_inches="tight")
    plt.close(fig)
    print(f"  Done full-lifecycle spatial env impact in {time.time()-t0:.1f}s", flush=True)
    return results


# ==============================================================================
# PART 3: 2,500-Round Integrated Routing + AES-128-CCM-8 Impact on ELQI
# ==============================================================================
def run_elqi_2500r_impact(base_cfg: dict) -> dict:
    print("[3/3] Running 2,500-round integrated AES-128-CCM-8 + Routing impact on ELQI & Zone Confidence...", flush=True)
    t0 = time.time()
    max_rounds = 2500
    sample_interval = 25
    sample_rounds = list(range(sample_interval, max_rounds + 1, sample_interval))

    from environment.zones import create_zones
    runs = {}
    for key, alg in [("mh", "minimum_hop"), ("lb", "lb_ecmhr")]:
        ts = time.time()
        sim = make_sim(base_cfg, alg, env_enabled=True, crypto_enabled=True)
        analyzer = EnvironmentalAnalyzer(sim.config)
        sx, sy = sim.network.sink.x, sim.network.sink.y
        zones_df = create_zones(sim.config)
        zone_dist = np.hypot(zones_df["center_x"] - sx, zones_df["center_y"] - sy)
        near_mask = (zone_dist < 400.0).to_numpy()
        far_mask = (zone_dist > 800.0).to_numpy()

        rounds_axis = []
        mean_elqi_all, mean_elqi_near, mean_elqi_far = [], [], []
        valid_zone_pct, confident_zone_pct = [], []
        sample_set = set(sample_rounds)

        for r in range(1, max_rounds + 1):
            sim.run_round()
            if r % 25 == 0 and sim.environment_collector is not None:
                cutoff = r - 7
                sim.environment_collector.generated_records = [
                    rec for rec in sim.environment_collector.generated_records if rec["round"] >= cutoff
                ]
                sim.environment_collector.received_records = [
                    rec for rec in sim.environment_collector.received_records if rec["round"] >= cutoff
                ]
            if r in sample_set:
                zs = analyzer.build_zone_snapshot(sim.environment_collector, r)
                valid_mask = zs["elqi"].notna().to_numpy()
                conf_mask = (~zs["low_confidence"]).to_numpy() & valid_mask

                rounds_axis.append(r)
                valid_zone_pct.append(100.0 * float(valid_mask.sum()) / len(zs))
                confident_zone_pct.append(100.0 * float(conf_mask.sum()) / len(zs))
                mean_elqi_all.append(float(zs.loc[conf_mask, "elqi"].mean()) if conf_mask.any() else np.nan)
                near_c = conf_mask & near_mask
                far_c = conf_mask & far_mask
                mean_elqi_near.append(float(zs.loc[near_c, "elqi"].mean()) if near_c.any() else np.nan)
                mean_elqi_far.append(float(zs.loc[far_c, "elqi"].mean()) if far_c.any() else np.nan)

        m = sim.get_metrics()
        runs[key] = {
            "rounds": rounds_axis,
            "mean_elqi_all": mean_elqi_all,
            "mean_elqi_near": mean_elqi_near,
            "mean_elqi_far": mean_elqi_far,
            "valid_zone_pct": valid_zone_pct,
            "confident_zone_pct": confident_zone_pct,
            "fnd_round": m["fnd_round"],
            "functional_50_round": m["functional_50_round"],
            "delivered_packets": int(m["delivered_packets"]),
            "pdr_pct": round(float(m["pdr"] * 100.0), 2),
        }
        print(f"  [{alg} + AES] 2500r in {time.time()-ts:.1f}s | FND={m['fnd_round']} Func50={m['functional_50_round']} Deliv={m['delivered_packets']}", flush=True)

    # Plot 2x2 Fig 4.3
    fig, axes = plt.subplots(2, 2, figsize=(14.5, 9.6))
    r_mh = np.array(runs["mh"]["rounds"])
    r_lb = np.array(runs["lb"]["rounds"])

    ax = axes[0][0]
    ax.plot(r_mh, runs["mh"]["mean_elqi_all"], color="#dc2626", lw=1.9, label="Minimum-Hop (ELQI TB vùng tin cậy)")
    ax.plot(r_lb, runs["lb"]["mean_elqi_all"], color="#2563eb", lw=2.0, label="LB-ECMHR (ELQI TB vùng tin cậy)")
    ax.set_title("(A) Điểm ELQI trung bình các phân khu đạt độ tin cậy", fontsize=11, fontweight="bold")
    ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)")
    ax.set_ylabel("Chỉ số ELQI (0 - 100)")
    ax.set_ylim(55, 96)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower right", fontsize=8.8)

    ax = axes[0][1]
    ax.plot(r_mh, runs["mh"]["mean_elqi_near"], color="#dc2626", lw=1.9, linestyle="--", label="MH: Vùng gần Sink (<400m)")
    ax.plot(r_mh, runs["mh"]["mean_elqi_far"], color="#6d28d9", lw=2.0, label="MH: Vùng xa Sink (>800m)")
    if runs["mh"]["fnd_round"]:
        ax.axvline(runs["mh"]["fnd_round"], color="#ef4444", linestyle=":", lw=1.4, label=f"FND MH+AES (Round {runs['mh']['fnd_round']})")
    ax.set_title("(B) Minimum-Hop: ELQI vùng gần Sink và vùng xa Sink", fontsize=11, fontweight="bold")
    ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)")
    ax.set_ylabel("Chỉ số ELQI (0 - 100)")
    ax.set_ylim(55, 96)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower right", fontsize=8.8)

    ax = axes[1][0]
    ax.plot(r_lb, runs["lb"]["mean_elqi_near"], color="#2563eb", lw=1.9, linestyle="--", label="LB-ECMHR: Vùng gần Sink (<400m)")
    ax.plot(r_lb, runs["lb"]["mean_elqi_far"], color="#d97706", lw=2.0, label="LB-ECMHR: Vùng xa Sink (>800m)")
    if runs["lb"]["fnd_round"]:
        ax.axvline(runs["lb"]["fnd_round"], color="#2563eb", linestyle=":", lw=1.4, label=f"FND LB+AES (Round {runs['lb']['fnd_round']})")
    ax.set_title("(C) LB-ECMHR: ELQI vùng gần Sink và vùng xa Sink", fontsize=11, fontweight="bold")
    ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)")
    ax.set_ylabel("Chỉ số ELQI (0 - 100)")
    ax.set_ylim(55, 96)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower right", fontsize=8.8)

    ax = axes[1][1]
    mh_cov = np.array(runs["mh"]["confident_zone_pct"])
    lb_cov = np.array(runs["lb"]["confident_zone_pct"])
    ax.plot(r_mh, mh_cov, color="#dc2626", lw=2.2, linestyle="--", label="Minimum-Hop (% Zone đủ tin cậy)")
    ax.plot(r_lb, lb_cov, color="#2563eb", lw=2.4, label="LB-ECMHR (% Zone đủ tin cậy)")
    ax.fill_between(r_lb, mh_cov, lb_cov, where=(lb_cov >= mh_cov), color="#bfdbfe", alpha=0.45, label="LB-ECMHR phủ cao hơn MH")
    ax.axhline(50.0, color="#64748b", linestyle=":", lw=1.1, label="Ngưỡng 50% diện tích bản đồ")
    ax.set_title("(D) Tỷ lệ phân khu đạt chuẩn tin cậy tính ELQI (Conf >= 45%)", fontsize=11, fontweight="bold")
    ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)")
    ax.set_ylabel("Tỷ lệ Zone đạt chuẩn (%)")
    ax.set_ylim(-5, 108)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="upper right", fontsize=8.4)

    fig.suptitle(
        "TÁC ĐỘNG CỦA ĐỊNH TUYẾN VÀ AES-128-CCM-8 ĐẾN CHỈ SỐ ELQI & ĐỘ PHỦ (2.500 ROUNDS, E_basal = 0,002 J/r)",
        fontsize=12.4, fontweight="bold", y=0.99
    )
    fig.tight_layout()
    fig.savefig(FIG_DIR / "hinh_4_3_elqi_routing_impact_way1.png", bbox_inches="tight")
    plt.close(fig)

    # Extract key checkpoint stats
    def val_at(arr_r, arr_v, target_r):
        if target_r in arr_r:
            return round(float(arr_v[arr_r.index(target_r)]), 1)
        return None

    mh_below50 = next((r for r, c in zip(r_mh, mh_cov) if c < 50.0), None)
    lb_below50 = next((r for r, c in zip(r_lb, lb_cov) if c < 50.0), None)
    # Last round keeping 100% confident zones
    mh_100_last = max((r for r, c in zip(r_mh, mh_cov) if c >= 99.9), default=0)
    lb_100_last = max((r for r, c in zip(r_lb, lb_cov) if c >= 99.9), default=0)

    print(f"  Done 2500r ELQI impact in {time.time()-t0:.1f}s | below50: MH={mh_below50}, LB={lb_below50}", flush=True)
    return {
        "max_rounds": max_rounds,
        "sample_interval": sample_interval,
        "minimum_hop_aes": {
            "fnd_round": runs["mh"]["fnd_round"],
            "functional_50_round": runs["mh"]["functional_50_round"],
            "delivered_packets": runs["mh"]["delivered_packets"],
            "pdr_pct": runs["mh"]["pdr_pct"],
            "last_100_pct_conf_round": int(mh_100_last),
            "first_below_50_conf_round": int(mh_below50) if mh_below50 is not None else None,
            "conf_pct_at_900": val_at(runs["mh"]["rounds"], runs["mh"]["confident_zone_pct"], 900),
            "conf_pct_at_1000": val_at(runs["mh"]["rounds"], runs["mh"]["confident_zone_pct"], 1000),
            "conf_pct_at_1200": val_at(runs["mh"]["rounds"], runs["mh"]["confident_zone_pct"], 1200),
            "conf_pct_at_1500": val_at(runs["mh"]["rounds"], runs["mh"]["confident_zone_pct"], 1500),
            "conf_pct_at_2500": val_at(runs["mh"]["rounds"], runs["mh"]["confident_zone_pct"], 2500),
        },
        "lb_ecmhr_aes": {
            "fnd_round": runs["lb"]["fnd_round"],
            "functional_50_round": runs["lb"]["functional_50_round"],
            "delivered_packets": runs["lb"]["delivered_packets"],
            "pdr_pct": runs["lb"]["pdr_pct"],
            "last_100_pct_conf_round": int(lb_100_last),
            "first_below_50_conf_round": int(lb_below50) if lb_below50 is not None else None,
            "conf_pct_at_900": val_at(runs["lb"]["rounds"], runs["lb"]["confident_zone_pct"], 900),
            "conf_pct_at_1000": val_at(runs["lb"]["rounds"], runs["lb"]["confident_zone_pct"], 1000),
            "conf_pct_at_1200": val_at(runs["lb"]["rounds"], runs["lb"]["confident_zone_pct"], 1200),
            "conf_pct_at_1500": val_at(runs["lb"]["rounds"], runs["lb"]["confident_zone_pct"], 1500),
            "conf_pct_at_2500": val_at(runs["lb"]["rounds"], runs["lb"]["confident_zone_pct"], 2500),
        },
    }


def main():
    base_cfg = load_base_config()
    assert abs(float(base_cfg["energy"]["idle_energy_per_round_j"]) - 0.002) < 1e-12

    p1 = run_192r_env_analysis(base_cfg)
    p2 = run_spatial_and_sensor_type_impact(base_cfg)
    p3 = run_elqi_2500r_impact(base_cfg)

    out = {
        "config_sync": {
            "idle_energy_per_round_j": float(base_cfg["energy"]["idle_energy_per_round_j"]),
            "initial_energy_j": float(base_cfg["sensor"]["initial_energy_j"]),
            "transmission_range_m": float(base_cfg["sensor"]["transmission_range_m"]),
            "payload_size_bytes": int(base_cfg["packet"]["payload_size_bytes"]),
            "route_update_interval_rounds": int(base_cfg["routing"]["lb_ecmhr"]["route_update_interval_rounds"]),
        },
        "env_192r_aes": p1,
        "spatial_and_sensor_type_lifecycle": p2,
        "elqi_2500r_routing_aes_impact": p3,
    }
    (OUT_DIR / "env_supplement_metrics.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Also write compact CSV summary for the 2500r integrated ELQI comparison
    rows = []
    for k in ("minimum_hop_aes", "lb_ecmhr_aes"):
        rows.append({"config": k, **p3[k]})
    with open(OUT_DIR / "env_supplement_metrics.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print("ALL 7 ENVIRONMENTAL FIGURES AND METRICS GENERATED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
