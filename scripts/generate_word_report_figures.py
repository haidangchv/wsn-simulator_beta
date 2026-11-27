import sys
from pathlib import Path
from copy import deepcopy
import yaml
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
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


def build_network_and_sim(cfg):
    sensors = deploy_sensors(cfg)
    sink = create_sink(cfg)
    network = WirelessSensorNetwork(sensors=sensors, sink=sink)
    network.build_topology()
    sim = WSNSimulator(network=network, config=cfg, routing_algorithm="lb_ecmhr")
    return network, sim


def generate_topology_figures(cfg):
    network, sim = build_network_and_sim(cfg)
    stats = network.get_statistics()
    sx, sy = network.sink.x, network.sink.y
    r_m = float(cfg["sensor"]["transmission_range_m"])

    xs = np.array([s.x for s in network.sensors])
    ys = np.array([s.y for s in network.sensors])
    dists = np.hypot(xs - sx, ys - sy)
    is_1hop = dists <= r_m

    # --- Hình 3.2: Topology 500 nút WSN ---
    fig, ax = plt.subplots(figsize=(8.6, 8.0), dpi=300)
    # Vẽ nhẹ các cạnh nối trực tiếp 1-hop về Sink
    for s in network.sensors:
        if np.hypot(s.x - sx, s.y - sy) <= r_m:
            ax.plot([s.x, sx], [s.y, sy], color="#93c5fd", lw=0.7, alpha=0.55, zorder=1)

    ring = Circle(
        (sx, sy), r_m, fill=True, facecolor="#eff6ff", edgecolor="#3b82f6",
        linestyle="--", lw=1.4, alpha=0.45, zorder=1,
        label=f"Vùng 1-hop quanh Sink (R = {int(r_m)} m)"
    )
    ax.add_patch(ring)

    ax.scatter(
        xs[~is_1hop], ys[~is_1hop], s=26, color="#16a34a", edgecolor="#14532d",
        lw=0.35, alpha=0.88, zorder=3, label=f"Sensor đa chặng ({int((~is_1hop).sum())} nút)"
    )
    ax.scatter(
        xs[is_1hop], ys[is_1hop], s=42, color="#2563eb", edgecolor="#1e3a8a",
        lw=0.5, alpha=0.95, zorder=4, label=f"Sensor 1-hop trực tiếp ({int(is_1hop.sum())} nút)"
    )
    ax.scatter(
        [sx], [sy], marker="*", s=340, color="#dc2626", edgecolor="black",
        lw=1.0, zorder=5, label="Trạm thu Sink (1000, 1000)"
    )

    info_text = (
        f"Tổng số nút: {stats['num_sensors']} | Cạnh: {stats['num_edges']}\n"
        f"Kết nối tới Sink: {stats['connected_to_sink']}/{stats['num_sensors']} ({stats['connectivity_ratio']*100:.1f}%)\n"
        f"Bậc trung bình: {stats['average_sensor_degree']:.2f} | Nút 1-hop: {stats['direct_sink_neighbors']}"
    )
    ax.text(
        0.02, 0.98, info_text, transform=ax.transAxes, va="top", ha="left",
        fontsize=9.2, bbox=dict(boxstyle="round,pad=0.45", facecolor="white", edgecolor="#94a3b8", alpha=0.92)
    )

    ax.set_title(
        f"MÔ HÌNH TOPOLOGY MẠNG WSN 500 NÚT (2000 × 2000 m, R = {int(r_m)} m, SEED = 42)",
        fontsize=11.5, fontweight="bold", pad=12
    )
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xlim(-60, 2060)
    ax.set_ylim(-60, 2060)
    ax.set_aspect("equal")
    ax.grid(True, linestyle=":", alpha=0.45)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=2, frameon=True, fontsize=9.2)

    plt.tight_layout()
    p32 = OUT_DIR / "hinh_3_2_topology_500_nodes.png"
    plt.savefig(p32, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {p32} | stats={stats}")

    # --- Hình 3.3: Minh họa tuyến định tuyến đa chặng của Sensor 10 ---
    route_res = sim.find_current_route(10)
    route = route_res.path if hasattr(route_res, "path") else route_res
    sensor_map = {s.node_id: s for s in network.sensors}
    route_coords = []
    for node_id in route:
        if node_id == network.sink.node_id:
            route_coords.append((sx, sy))
        else:
            s = sensor_map[node_id]
            route_coords.append((s.x, s.y))

    hop_count = len(route) - 1
    total_dist = sum(
        np.hypot(route_coords[i + 1][0] - route_coords[i][0], route_coords[i + 1][1] - route_coords[i][1])
        for i in range(hop_count)
    )

    fig, ax = plt.subplots(figsize=(8.6, 8.0), dpi=300)
    ax.scatter(
        xs, ys, s=22, color="#86efac", edgecolor="#16a34a", lw=0.35, alpha=0.65,
        zorder=2, label="Các nút cảm biến khác (ALIVE)"
    )

    rx = [pt[0] for pt in route_coords]
    ry = [pt[1] for pt in route_coords]
    ax.plot(
        rx, ry, color="#7c3aed", lw=2.8, zorder=4,
        label=f"Tuyến LB-ECMHR từ Sensor 10 ({hop_count} hops, {total_dist:.1f} m)"
    )
    ax.scatter(
        rx[:-1], ry[:-1], s=75, color="#7c3aed", edgecolor="white", lw=1.0, zorder=5
    )
    ax.scatter(
        [rx[0]], [ry[0]], s=110, color="#f59e0b", edgecolor="black", lw=1.0, zorder=6,
        label="Nút nguồn (Sensor 10)"
    )
    ax.scatter(
        [sx], [sy], marker="*", s=340, color="#dc2626", edgecolor="black", lw=1.0, zorder=7,
        label="Trạm thu Sink (1000, 1000)"
    )

    for idx, (nid, (px, py)) in enumerate(zip(route, route_coords)):
        label_txt = "SINK" if nid == network.sink.node_id else f"Nút {nid}"
        dy_off = 48 if idx % 2 == 0 else -58
        ax.annotate(
            label_txt, (px, py), xytext=(px + 25, py + dy_off),
            fontsize=9.2, fontweight="bold", color="#1e1b4b",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#7c3aed", alpha=0.9),
            arrowprops=dict(arrowstyle="-", color="#7c3aed", lw=0.8),
            zorder=8
        )

    route_str = " → ".join(str(n) for n in route)
    ax.text(
        0.02, 0.98, f"Tuyến đường: {route_str}\nSố bước nhảy: {hop_count} hops | Tổng cự ly: {total_dist:.1f} m",
        transform=ax.transAxes, va="top", ha="left", fontsize=9.2,
        bbox=dict(boxstyle="round,pad=0.45", facecolor="white", edgecolor="#7c3aed", alpha=0.92)
    )

    ax.set_title(
        "MINH HỌA TUYẾN ĐỊNH TUYẾN ĐA CHẶNG LB-ECMHR TỪ SENSOR 10 VỀ SINK",
        fontsize=11.5, fontweight="bold", pad=12
    )
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xlim(-60, 2060)
    ax.set_ylim(-60, 2060)
    ax.set_aspect("equal")
    ax.grid(True, linestyle=":", alpha=0.45)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=2, frameon=True, fontsize=9.2)

    plt.tight_layout()
    p33 = OUT_DIR / "hinh_3_3_route_sensor_10.png"
    plt.savefig(p33, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {p33} | route={route_str} ({hop_count} hops, {total_dist:.1f} m)")


def generate_zone_maps_epi_weights(cfg):
    network, sim = build_network_and_sim(cfg)
    analyzer = EnvironmentalAnalyzer(sim.config)
    tracker = ZoneHistoryTracker()

    for r in range(1, 193):
        sim.run_round()
        if r in (24, 48, 72, 96, 120, 144, 168, 192):
            zs = analyzer.build_zone_snapshot(sim.environment_collector, r)
            tracker.record_snapshot(zs, r)

    hist_df = tracker.dataframe()
    deg_df = calculate_zone_degradation(hist_df, sim.config, current_round=192)
    z_latest = hist_df[hist_df["round"] == 192].copy().reset_index(drop=True)

    # --- Hình 4.7: ELQI 100 Zones (EPI weights) ---
    elqi_mat = z_latest.pivot(index="row", columns="column", values="elqi").to_numpy()
    bounds = [0, 35, 50, 65, 80, 100.01]
    colors = ["#d73027", "#fc8d59", "#fee08b", "#91cf60", "#1a9850"]
    cmap_elqi = ListedColormap(colors)
    norm_elqi = BoundaryNorm(bounds, cmap_elqi.N)

    fig, ax = plt.subplots(figsize=(9.6, 8.2), dpi=300)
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
        ["Rất kém\n(<35)", "Kém\n(35–50)", "Trung bình\n(50–65)", "Tốt\n(65–80)", "Rất tốt\n(80–100)"],
        fontsize=9.5
    )
    cbar.set_label("Xếp hạng ELQI (Trọng số EPI — Thang 0–100)", fontsize=10.5, fontweight="bold")
    ax.set_title(
        "BẢN ĐỒ CHỈ SỐ ELQI 100 PHÂN KHU QUAN TRẮC (10×10 ZONES, TRỌNG SỐ EPI)",
        fontsize=12.2, fontweight="bold", pad=12
    )
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    plt.tight_layout()
    p47 = OUT_DIR / "hinh_4_7_elqi_100_zones_fixed.png"
    plt.savefig(p47, dpi=300, bbox_inches="tight")
    plt.close(fig)

    # --- Hình 4.6: Degradation Map ---
    deg_merged = z_latest[["zone_id", "row", "column", "center_x", "center_y"]].merge(
        deg_df[["zone_id", "delta_elqi"]], on="zone_id", how="left"
    )
    deg_mat = deg_merged.pivot(index="row", columns="column", values="delta_elqi").to_numpy()
    vmax_abs = max(5.0, float(np.nanmax(np.abs(deg_mat))))

    fig, ax = plt.subplots(figsize=(9.4, 8.2), dpi=300)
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
    cbar.set_label("Δ ELQI (So với 7 ngày trước — 168 rounds)", fontsize=10.5, fontweight="bold")
    ax.set_title("BẢN ĐỒ XU HƯỚNG SUY GIẢM CHẤT LƯỢNG MÔI TRƯỜNG (DEGRADATION MAP 10×10)", fontsize=12, fontweight="bold", pad=12)
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    plt.tight_layout()
    p46 = OUT_DIR / "hinh_4_6_degradation_map_fixed.png"
    plt.savefig(p46, dpi=300, bbox_inches="tight")
    plt.close(fig)

    # --- Hình 4.8: Confidence Map ---
    conf_mat = z_latest.pivot(index="row", columns="column", values="confidence").to_numpy()
    fig, ax = plt.subplots(figsize=(9.4, 8.2), dpi=300)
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
    cbar.set_label("Độ tin cậy dữ liệu nội suy (Confidence 0.0 – 1.0)", fontsize=10.5, fontweight="bold")
    ax.set_title("BẢN ĐỒ MỨC ĐỘ TIN CẬY DỮ LIỆU NỘI SUY (CONFIDENCE MAP 10×10 ZONES)", fontsize=12, fontweight="bold", pad=12)
    ax.set_xlabel("Tọa độ X (m)", fontsize=10.5)
    ax.set_ylabel("Tọa độ Y (m)", fontsize=10.5)
    ax.set_xticks(range(0, 2001, 200))
    ax.set_yticks(range(0, 2001, 200))
    plt.tight_layout()
    p48 = OUT_DIR / "hinh_4_8_confidence_map_fixed.png"
    plt.savefig(p48, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(
        f"Updated EPI Zone Maps: ELQI min={elqi_mat.min():.1f}, max={elqi_mat.max():.1f}, "
        f"mean={elqi_mat.mean():.1f}, ratings={z_latest['rating'].value_counts().to_dict()}"
    )


if __name__ == "__main__":
    with open("config.yaml", "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    generate_topology_figures(cfg)
    generate_zone_maps_epi_weights(cfg)
    print("Done generating Word report figures!")
