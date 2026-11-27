import sys
from pathlib import Path
from copy import deepcopy
import yaml
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.network import WirelessSensorNetwork
from topology.deployment import create_sink, deploy_sensors
from simulation.simulator import WSNSimulator
from environment.analyzer import EnvironmentalAnalyzer
from environment.degradation import ZoneHistoryTracker, calculate_zone_degradation

sys.stdout.reconfigure(encoding="utf-8")
plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Arial"]
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = Path("docs/figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_sim(base_cfg, alg, soft=False):
    cfg = deepcopy(base_cfg)
    cfg["routing"]["algorithm"] = alg
    cfg["routing"]["lb_ecmhr"]["allow_low_energy_fallback"] = bool(soft)
    if not soft:
        cfg["routing"]["lb_ecmhr"]["soft_energy_threshold_ratio"] = float(
            cfg["routing"]["energy_threshold_ratio"]
        )

    sensors = deploy_sensors(cfg)
    sink = create_sink(cfg)
    network = WirelessSensorNetwork(sensors=sensors, sink=sink)
    network.build_topology()
    return WSNSimulator(network=network, config=cfg, routing_algorithm=alg)


def snapshot_energy_vs_dist(sim: WSNSimulator):
    sx, sy = sim.network.sink.x, sim.network.sink.y
    dists = np.array([np.hypot(s.x - sx, s.y - sy) for s in sim.network.sensors])
    energies = np.array([max(0.0, float(s.remaining_energy)) for s in sim.network.sensors])
    return dists, energies


def binned_trend(dists, energies, bins=np.arange(0, 1450, 100)):
    centers, means = [], []
    for i in range(len(bins) - 1):
        mask = (dists >= bins[i]) & (dists < bins[i + 1])
        if np.any(mask):
            centers.append(0.5 * (bins[i] + bins[i + 1]))
            means.append(float(np.mean(energies[mask])))
    return np.array(centers), np.array(means)


def generate_fig4_1_energy_hole(base_cfg):
    print("Generating fixed Fig 4.1 (Energy Hole across FND, HND, 75% Dead, config.yaml)...")
    e0 = float(base_cfg["sensor"]["initial_energy_j"])
    max_rounds = int(base_cfg.get("simulation", {}).get("max_rounds", 10000))

    snaps = {"mh": {}, "lb": {}}
    rounds_hit = {"mh": {}, "lb": {}}

    for key, alg, soft in [("mh", "minimum_hop", False), ("lb", "lb_ecmhr", True)]:
        sim = make_sim(base_cfg, alg, soft=soft)
        n_total = len(sim.network.sensors)
        for r in range(1, max_rounds + 1):
            sim.run_round()
            dead = sum(1 for s in sim.network.sensors if s.state == "DEAD")
            if "fnd" not in snaps[key] and dead >= 1:
                snaps[key]["fnd"] = snapshot_energy_vs_dist(sim)
                rounds_hit[key]["fnd"] = r
            if "hnd" not in snaps[key] and dead >= n_total // 2:
                snaps[key]["hnd"] = snapshot_energy_vs_dist(sim)
                rounds_hit[key]["hnd"] = r
            if "d75" not in snaps[key] and dead >= int(0.75 * n_total):
                snaps[key]["d75"] = snapshot_energy_vs_dist(sim)
                rounds_hit[key]["d75"] = r
                break

        for st_key in ("fnd", "hnd", "d75"):
            if st_key not in snaps[key]:
                snaps[key][st_key] = snapshot_energy_vs_dist(sim)
                rounds_hit[key][st_key] = sim.current_round

    print("Milestones hit:", rounds_hit)

    fig, axes = plt.subplots(1, 3, figsize=(16.5, 5.2), dpi=300, sharey=True)
    stages = [
        ("fnd", "Mốc FND (First Node Dead)"),
        ("hnd", "Mốc HND (50% Nút Chết)"),
        ("d75", "Mốc TND (75% Nút Chết)"),
    ]

    r_m = float(base_cfg["sensor"]["transmission_range_m"])
    for ax, (st_key, title) in zip(axes, stages):
        dm, em = snaps["mh"][st_key]
        dl, el = snaps["lb"][st_key]
        rm, rl = rounds_hit["mh"][st_key], rounds_hit["lb"][st_key]

        ax.axvspan(0, r_m, color="#fee2e2", alpha=0.55, label=f"Vùng cận Sink (<{int(r_m)}m)\n[Energy Hole Zone]")
        ax.axvline(r_m, color="#ef4444", linestyle="--", lw=1.2)

        ax.scatter(dm, em, color="#dc2626", alpha=0.30, s=16, marker="o", label="Minimum-Hop Nodes")
        ax.scatter(dl, el, color="#2563eb", alpha=0.35, s=18, marker="^", label="LB-ECMHR Nodes")

        cm, tm = binned_trend(dm, em)
        cl, tl = binned_trend(dl, el)
        ax.plot(cm, tm, color="#991b1b", lw=2.3, marker="o", ms=4.5, label="Xu hướng Minimum-Hop")
        ax.plot(cl, tl, color="#1e40af", lw=2.3, marker="^", ms=5.0, label="Xu hướng LB-ECMHR")

        ax.set_title(f"{title}\n(MH: Round {rm} | LB-ECMHR: Round {rl})", fontsize=11, fontweight="bold")
        ax.set_xlabel("Khoảng cách tới Sink (m)", fontsize=10)
        ax.set_xlim(0, 1450)
        ax.set_ylim(-0.04 * e0, 1.07 * e0)
        ax.grid(True, linestyle=":", alpha=0.5)

    axes[0].set_ylabel(f"Năng lượng còn lại (Joules, E₀ = {e0:.1f} J)", fontsize=10.5, fontweight="bold")
    axes[0].legend(loc="lower right", fontsize=8.5, framealpha=0.92)
    fig.suptitle(
        "PHÂN TÍCH HIỆN TƯỢNG ENERGY HOLE: PHÂN BỐ NĂNG LƯỢNG CÒN LẠI THEO KHOẢNG CÁCH SINK",
        fontsize=13,
        fontweight="bold",
        y=1.02,
    )
    plt.tight_layout()
    out_path = OUT_DIR / "hinh_4_1_energy_hole_fixed.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_path}")


def generate_fig4_6_7_8_zone_maps(base_cfg):
    print("Generating fixed Fig 4.6 (Degradation), Fig 4.7 (ELQI 100 Zones), Fig 4.8 (Confidence)...")
    # Kế thừa trực tiếp config.yaml (E0=20.0 J, R=250 m, payload=64 B, alpha=0.20)
    sim = make_sim(base_cfg, "lb_ecmhr", soft=True)
    analyzer = EnvironmentalAnalyzer(sim.config)
    tracker = ZoneHistoryTracker()

    # Run 192 rounds (8 days) and record zone snapshots every 24 rounds
    for r in range(1, 193):
        sim.run_round()
        if r in (24, 48, 72, 96, 120, 144, 168, 192):
            zs = analyzer.build_zone_snapshot(sim.environment_collector, r)
            tracker.record_snapshot(zs, r)

    hist_df = tracker.dataframe()
    deg_df = calculate_zone_degradation(hist_df, sim.config, current_round=192)
    z_latest = hist_df[hist_df["round"] == 192].copy().reset_index(drop=True)

    # Verify 10x10 completeness
    assert len(z_latest) == 100, f"Expected 100 zones, got {len(z_latest)}"

    # ---------------- FIG 4.7: ELQI 100 ZONES (Exact BoundaryNorm color mapping) ----------------
    elqi_mat = z_latest.pivot(index="row", columns="column", values="elqi").to_numpy()
    bounds = [0, 35, 50, 65, 80, 100.01]
    colors = ["#d73027", "#fc8d59", "#fee08b", "#91cf60", "#1a9850"]
    cmap_elqi = ListedColormap(colors)
    norm_elqi = BoundaryNorm(bounds, cmap_elqi.N)

    fig, ax = plt.subplots(figsize=(9.6, 8.2), dpi=300)
    im = ax.imshow(
        elqi_mat,
        extent=[0, 2000, 0, 2000],
        origin="lower",
        cmap=cmap_elqi,
        norm=norm_elqi,
        aspect="equal",
    )

    # Draw grid lines
    for pos in range(0, 2001, 200):
        ax.axhline(pos, color="#475569", lw=0.6, alpha=0.6)
        ax.axvline(pos, color="#475569", lw=0.6, alpha=0.6)

    for _, z in z_latest.iterrows():
        val = z["elqi"]
        txt_color = "white" if (val >= 80 or val < 35) else "#0f172a"
        ax.text(
            z["center_x"],
            z["center_y"],
            f"{z['zone_id']}\n{val:.1f}",
            ha="center",
            va="center",
            fontsize=7.8,
            fontweight="bold",
            color=txt_color,
        )

    ax.scatter(
        [1000],
        [1000],
        marker="*",
        s=280,
        color="#d946ef",
        edgecolor="black",
        lw=1.1,
        zorder=10,
        label="Trạm thu Sink (1000, 1000)",
    )
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=1, frameon=True, fontsize=9.5)

    cbar = fig.colorbar(im, ax=ax, ticks=[17.5, 42.5, 57.5, 72.5, 90.0], fraction=0.046, pad=0.04)
    cbar.ax.set_yticklabels(
        ["Rất kém\n(<35)", "Kém\n(35–50)", "Trung bình\n(50–65)", "Tốt\n(65–80)", "Rất tốt\n(80–100)"],
        fontsize=9.5,
    )
    cbar.set_label("Xếp hạng ELQI (Thang điểm 0 – 100)", fontsize=10.5, fontweight="bold")

    ax.set_title(
        "BẢN ĐỒ CHỈ SỐ ELQI 100 PHÂN KHU QUAN TRẮC (10×10 ZONES, ROUND 192)",
        fontsize=12.5,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    plt.tight_layout()
    p47 = OUT_DIR / "hinh_4_7_elqi_100_zones_fixed.png"
    plt.savefig(p47, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {p47} (min={elqi_mat.min():.1f}, max={elqi_mat.max():.1f})")

    # ---------------- FIG 4.6: DEGRADATION MAP (10x10 ZONES, delta_elqi vs 7 days ago) ----------------
    deg_merged = z_latest[["zone_id", "row", "column", "center_x", "center_y"]].merge(
        deg_df[["zone_id", "delta_elqi"]], on="zone_id", how="left"
    )
    deg_mat = deg_merged.pivot(index="row", columns="column", values="delta_elqi").to_numpy()
    vmax_abs = max(5.0, float(np.nanmax(np.abs(deg_mat))))

    fig, ax = plt.subplots(figsize=(9.4, 8.2), dpi=300)
    im = ax.imshow(
        deg_mat,
        extent=[0, 2000, 0, 2000],
        origin="lower",
        cmap="RdYlGn",
        vmin=-vmax_abs,
        vmax=vmax_abs,
        aspect="equal",
    )
    for pos in range(0, 2001, 200):
        ax.axhline(pos, color="#475569", lw=0.6, alpha=0.6)
        ax.axvline(pos, color="#475569", lw=0.6, alpha=0.6)

    for _, z in deg_merged.iterrows():
        dv = z["delta_elqi"]
        txt = f"{dv:+.1f}" if pd.notna(dv) else "N/A"
        ax.text(
            z["center_x"],
            z["center_y"],
            txt,
            ha="center",
            va="center",
            fontsize=8.5,
            fontweight="bold",
            color="#0f172a",
        )

    ax.scatter(
        [1000],
        [1000],
        marker="*",
        s=280,
        color="#2563eb",
        edgecolor="black",
        lw=1.1,
        zorder=10,
        label="Trạm thu Sink (1000, 1000)",
    )
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=1, frameon=True, fontsize=9.5)

    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Δ ELQI (So với 7 ngày trước — 168 rounds)", fontsize=10.5, fontweight="bold")
    ax.set_title(
        "BẢN ĐỒ XU HƯỚNG SUY GIẢM CHẤT LƯỢNG MÔI TRƯỜNG (DEGRADATION MAP 10×10)",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    plt.tight_layout()
    p46 = OUT_DIR / "hinh_4_6_degradation_map_fixed.png"
    plt.savefig(p46, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {p46}")

    # ---------------- FIG 4.8: CONFIDENCE MAP (10x10 ZONES) ----------------
    conf_mat = z_latest.pivot(index="row", columns="column", values="confidence").to_numpy()

    fig, ax = plt.subplots(figsize=(9.4, 8.2), dpi=300)
    im = ax.imshow(
        conf_mat,
        extent=[0, 2000, 0, 2000],
        origin="lower",
        cmap="Blues",
        vmin=0.40,
        vmax=1.00,
        aspect="equal",
    )
    for pos in range(0, 2001, 200):
        ax.axhline(pos, color="#475569", lw=0.6, alpha=0.5)
        ax.axvline(pos, color="#475569", lw=0.6, alpha=0.5)

    for _, z in z_latest.iterrows():
        cv = z["confidence"]
        txt_color = "white" if cv >= 0.72 else "#0f172a"
        ax.text(
            z["center_x"],
            z["center_y"],
            f"{cv * 100:.0f}%",
            ha="center",
            va="center",
            fontsize=8.5,
            fontweight="bold",
            color=txt_color,
        )

    ax.scatter(
        [1000],
        [1000],
        marker="*",
        s=280,
        color="#ef4444",
        edgecolor="black",
        lw=1.1,
        zorder=10,
        label="Trạm thu Sink (1000, 1000)",
    )
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=1, frameon=True, fontsize=9.5)

    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Độ tin cậy dữ liệu nội suy (Confidence 0.0 – 1.0)", fontsize=10.5, fontweight="bold")
    ax.set_title(
        "BẢN ĐỒ MỨC ĐỘ TIN CẬY DỮ LIỆU NỘI SUY (CONFIDENCE MAP 10×10 ZONES)",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    plt.tight_layout()
    p48 = OUT_DIR / "hinh_4_8_confidence_map_fixed.png"
    plt.savefig(p48, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {p48} (min={conf_mat.min()*100:.1f}%, max={conf_mat.max()*100:.1f}%)")


if __name__ == "__main__":
    with open("config.yaml", "r", encoding="utf-8") as f:
        base_cfg = yaml.safe_load(f)
    generate_fig4_1_energy_hole(base_cfg)
    generate_fig4_6_7_8_zone_maps(base_cfg)
    print("All fixed Chapter 4 figures generated successfully!")
