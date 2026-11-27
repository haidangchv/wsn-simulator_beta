import sys
import json
import time
from pathlib import Path
from copy import deepcopy
from collections import Counter
import yaml
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.network import WirelessSensorNetwork
from topology.deployment import create_sink, deploy_sensors
from simulation.simulator import WSNSimulator
from environment.analyzer import EnvironmentalAnalyzer
from environment.interpolation import create_idw_grid

sys.stdout.reconfigure(encoding="utf-8")
plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Arial"]
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = Path("docs/figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)
METRICS_OUT = Path("outputs/way1_report_metrics.json")
METRICS_OUT.parent.mkdir(parents=True, exist_ok=True)


def make_sim(base_cfg, alg, env_enabled=False, crypto_enabled=False, route_interval=None):
    cfg = deepcopy(base_cfg)
    cfg["routing"]["algorithm"] = alg
    cfg["environment"]["enabled"] = bool(env_enabled)
    cfg["packet_crypto"]["enabled"] = bool(crypto_enabled)
    if route_interval is not None:
        cfg["routing"]["lb_ecmhr"]["route_update_interval_rounds"] = int(route_interval)

    sensors = deploy_sensors(cfg)
    sink = create_sink(cfg)
    net = WirelessSensorNetwork(sensors=sensors, sink=sink)
    net.build_topology()
    return WSNSimulator(network=net, config=cfg, routing_algorithm=alg)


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


def dist_band(d):
    if d < 300:
        return 0
    if d < 600:
        return 1
    if d < 1000:
        return 2
    return 3


def generate_env_heatmaps_and_timeseries(base_cfg):
    print("[1/2] Running 192-round (8-day) environmental simulation for Fig 4.5 & Fig 4.9...")
    t0 = time.time()
    sim = make_sim(base_cfg, "lb_ecmhr", env_enabled=True, crypto_enabled=True)
    sim.run(rounds=192)
    analyzer = EnvironmentalAnalyzer(sim.config)

    # --- Fig 4.5: 5 Environmental IDW Heatmaps (at Round 192) ---
    fig, axes = plt.subplots(2, 3, figsize=(15.5, 9.8), dpi=300)
    panels = [
        ("temperature", "Nhiệt độ không khí (°C)", "RdYlBu_r", (20, 40), "°C"),
        ("humidity", "Độ ẩm tương đối (%)", "YlGnBu", (30, 95), "%"),
        ("pm25", "Nồng độ bụi mịn PM2.5 (µg/m³)", "YlOrRd", (10, 120), "µg/m³"),
        ("wind", "Tốc độ gió (m/s)", "Purples", (0.5, 7.0), "m/s"),
        ("water_quality", "Chất lượng nguồn nước (Điểm 0–100)", "Blues", (30, 95), "Điểm"),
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
        "──────────────────────────────────────\n"
        "• Thuật toán nội suy: IDW (p = 2, lưới 70×70)\n"
        "• Quy mô mạng: 500 cảm biến (100 nút/loại)\n"
        "• Bán kính truyền vô tuyến: R = 250 m\n"
        "• Bán kính hỗ trợ tin cậy: 450 m\n"
        "• Chu kỳ cập nhật: 1 giờ/round (24 round/ngày)\n"
        "• Tọa độ trạm thu Sink (★): (1000 m, 1000 m)\n"
        "• Trọng số ELQI (EPI): Nhiệt độ 44.4%, PM2.5 25.2%,\n"
        "  Nước 13.3%, Gió 9.0%, Độ ẩm 8.1%"
    )
    ax_info.text(
        0.05, 0.5, summary_box, va="center", ha="left", fontsize=9.8,
        bbox=dict(boxstyle="round,pad=0.8", facecolor="#f8fafc", edgecolor="#94a3b8", lw=1.2)
    )

    fig.suptitle(
        "BẢN ĐỒ NỘI SUY KHÔNG GIAN IDW 5 CHỈ SỐ MÔI TRƯỜNG TẠI SINK (ROUND 192 — CẤU HÌNH CHUẨN)",
        fontsize=13, fontweight="bold", y=0.99
    )
    plt.tight_layout()
    p45 = OUT_DIR / "hinh_4_5_env_5_heatmaps.png"
    plt.savefig(p45, dpi=300, bbox_inches="tight")
    plt.close(fig)

    # --- Fig 4.9: 5 Environmental Time Series at Sink (192 hours = 8 days) ---
    df_rec = sim.environment_collector.received_dataframe()
    fig, axes = plt.subplots(2, 3, figsize=(15.5, 9.2), dpi=300)
    ts_panels = [
        ("temperature", "Nhiệt độ không khí (°C)", "#ea580c", "°C"),
        ("humidity", "Độ ẩm tương đối (%)", "#0284c7", "%"),
        ("pm25", "Nồng độ bụi mịn PM2.5 (µg/m³)", "#dc2626", "µg/m³"),
        ("wind", "Tốc độ gió (m/s)", "#7c3aed", "m/s"),
        ("water_quality", "Chất lượng nguồn nước (Điểm 0–100)", "#059669", "Điểm"),
    ]
    r_axis = np.arange(1, 193)
    for idx, (stype, title, col, unit) in enumerate(ts_panels):
        ax = axes[idx // 3][idx % 3]
        sub = df_rec[df_rec["sensor_type"] == stype]
        grp = sub.groupby("round")["value"]
        mean_s = grp.mean().reindex(r_axis)
        p10 = grp.quantile(0.10).reindex(r_axis)
        p90 = grp.quantile(0.90).reindex(r_axis)
        ax.fill_between(r_axis, p10, p90, color=col, alpha=0.16, label="Khoảng P10–P90 toàn mạng")
        ax.plot(r_axis, mean_s, color=col, lw=1.8, label="Trung bình tại Sink")
        ax.set_title(title, fontsize=11, fontweight="bold")
        ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)", fontsize=9.5)
        ax.set_ylabel(unit, fontsize=9.5)
        ax.grid(True, linestyle=":", alpha=0.5)
        ax.legend(loc="best", fontsize=8.5)

    ax_note = axes[1][2]
    ax_note.axis("off")
    note_txt = (
        "ĐẶC TÍNH CHUỖI THỜI GIAN MÔI TRƯỜNG (8 NGÀY)\n"
        "───────────────────────────────────────────\n"
        "• Thời gian quan sát: 192 rounds (8 ngày liên tục)\n"
        "• Chu kỳ ngày–đêm 24h: Nhiệt độ đạt đỉnh ~14h,\n"
        "  độ ẩm biến thiên ngược pha với nhiệt độ.\n"
        "• Đỉnh giao thông: PM2.5 tăng vào 08h & 18h,\n"
        "  cộng hưởng đợt ô nhiễm giữa tuần (ngày 3–4).\n"
        "• Quá trình AR(1) (ρ = 0.72): Đảm bảo chuyển tiếp\n"
        "  vật lý mượt mà, không nhảy ngẫu nhiên đột ngột.\n"
        "• Bảo mật: 100% mẫu đo xác thực AES-128-CCM-8."
    )
    ax_note.text(
        0.05, 0.5, note_txt, va="center", ha="left", fontsize=9.6,
        bbox=dict(boxstyle="round,pad=0.8", facecolor="#f8fafc", edgecolor="#94a3b8", lw=1.2)
    )
    fig.suptitle(
        "CHUỖI THỜI GIAN 5 CHỈ SỐ MÔI TRƯỜNG THU NHẬN TẠI SINK (192 ROUNDS = 8 NGÀY)",
        fontsize=13, fontweight="bold", y=0.99
    )
    plt.tight_layout()
    p49 = OUT_DIR / "hinh_4_9_env_5_timeseries.png"
    plt.savefig(p49, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"Saved {p45} & {p49} in {time.time() - t0:.1f}s | env_stats={env_stats}")
    return env_stats


def run_lifecycle_and_generate_network_figures(base_cfg, max_rounds=10000):
    print(f"[2/2] Running Way-1 Lifecycle (E0=20J, R=250m, 64B, max_rounds={max_rounds}) for MH vs LB-ECMHR...")
    t0 = time.time()
    sensor_types_order = ["temperature", "humidity", "pm25", "wind", "water_quality"]
    st_labels = ["Nhiệt độ", "Độ ẩm", "Bụi PM2.5", "Gió", "Nước"]

    results = {}
    for key, alg in [("mh", "minimum_hop"), ("lb", "lb_ecmhr")]:
        ts = time.time()
        sim = make_sim(base_cfg, alg, env_enabled=False, crypto_enabled=False, route_interval=12)
        sx, sy = sim.network.sink.x, sim.network.sink.y
        n_total = len(sim.network.sensors)

        sensor_band = {s.node_id: dist_band(np.hypot(s.x - sx, s.y - sy)) for s in sim.network.sensors}
        sensor_type_map = {s.node_id: s.sensor_type for s in sim.network.sensors}

        snaps = {}
        rounds_hit = {}
        gen_per_round = []
        deliv_per_round = []
        hop_counter = Counter()
        type_total_deliv = Counter()
        type_late_deliv = Counter()
        band_gen_early = Counter()
        band_deliv_early = Counter()
        band_gen_mid = Counter()
        band_deliv_mid = Counter()
        band_gen_late = Counter()
        band_deliv_late = Counter()

        prev_gen = 0
        prev_deliv = 0
        round_state = {"is_early": True, "is_late": False}

        orig_transmit = sim.transmit_from_sensor

        def tracked_transmit(source_id):
            tr = orig_transmit(source_id)
            b = sensor_band[source_id]
            st = sensor_type_map[source_id]
            if round_state["is_early"]:
                band_gen_early[b] += 1
                if tr.delivered:
                    band_deliv_early[b] += 1
            elif not round_state["is_late"]:
                band_gen_mid[b] += 1
                if tr.delivered:
                    band_deliv_mid[b] += 1
            else:
                band_gen_late[b] += 1
                if tr.delivered:
                    band_deliv_late[b] += 1

            if tr.delivered:
                hop_counter[tr.packet.hop_count] += 1
                type_total_deliv[st] += 1
                if round_state["is_late"]:
                    type_late_deliv[st] += 1
            return tr

        sim.transmit_from_sensor = tracked_transmit

        for r in range(1, max_rounds + 1):
            if sim.zero_connectivity_round is not None and r > sim.zero_connectivity_round + 20:
                break
            round_state["is_early"] = "fnd" not in snaps
            round_state["is_late"] = "hnd" in snaps
            sim.run_round()
            h = sim.history[-1]
            cur_gen = h["generated_packets"]
            cur_deliv = h["delivered_packets"]
            gen_per_round.append(cur_gen - prev_gen)
            deliv_per_round.append(cur_deliv - prev_deliv)
            prev_gen, prev_deliv = cur_gen, cur_deliv

            dead = h["dead_nodes"]
            if "fnd" not in snaps and dead >= 1:
                snaps["fnd"] = snapshot_energy_vs_dist(sim)
                rounds_hit["fnd"] = r
            if "hnd" not in snaps and dead >= n_total // 2:
                snaps["hnd"] = snapshot_energy_vs_dist(sim)
                rounds_hit["hnd"] = r
            if "tnd" not in snaps and dead >= int(0.75 * n_total):
                snaps["tnd"] = snapshot_energy_vs_dist(sim)
                rounds_hit["tnd"] = r

        for mk in ("fnd", "hnd", "tnd"):
            if mk not in snaps:
                snaps[mk] = snapshot_energy_vs_dist(sim)
                rounds_hit[mk] = sim.current_round

        m = sim.get_metrics()
        results[key] = {
            "metrics": m,
            "snaps": snaps,
            "rounds_hit": rounds_hit,
            "gen_per_round": gen_per_round,
            "deliv_per_round": deliv_per_round,
            "hop_counter": dict(hop_counter),
            "type_total_deliv": dict(type_total_deliv),
            "type_late_deliv": dict(type_late_deliv),
            "band_pdr_early": [100.0 * band_deliv_early[b] / max(1, band_gen_early[b]) for b in range(4)],
            "band_pdr_mid": [100.0 * band_deliv_mid[b] / max(1, band_gen_mid[b]) for b in range(4)],
            "band_pdr_late": [100.0 * band_deliv_late[b] / max(1, band_gen_late[b]) for b in range(4)],
        }
        print(
            f"  [{alg}] finished {sim.current_round} rounds in {time.time()-ts:.1f}s | "
            f"FND={m['fnd_round']}, HND={m['hnd_round']}, hits={rounds_hit}, "
            f"PDR={m['pdr']*100:.2f}%, Delivered={m['delivered_packets']}, AvgHop={m['average_hop_count']:.2f}"
        )

    e0 = float(base_cfg["sensor"]["initial_energy_j"])
    r_m = float(base_cfg["sensor"]["transmission_range_m"])

    # ---------------- FIG 4.1: Energy Hole (FND, HND, TND) on E0 = 20.0 J ----------------
    fig, axes = plt.subplots(1, 3, figsize=(16.5, 5.2), dpi=300, sharey=True)
    stages = [
        ("fnd", "Mốc FND (First Node Dead)"),
        ("hnd", "Mốc HND (50% Nút Chết / Cuối kỳ)"),
        ("tnd", "Mốc TND (75% Nút Chết / Cuối kỳ)"),
    ]
    for ax, (sk, title) in zip(axes, stages):
        dm, em = results["mh"]["snaps"][sk]
        dl, el = results["lb"]["snaps"][sk]
        rm = results["mh"]["rounds_hit"][sk]
        rl = results["lb"]["rounds_hit"][sk]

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
        ax.set_ylim(-0.6, e0 * 1.06)
        ax.grid(True, linestyle=":", alpha=0.5)

    axes[0].set_ylabel(f"Năng lượng còn lại (Joules, E₀ = {e0:.1f} J)", fontsize=10.5, fontweight="bold")
    axes[0].legend(loc="lower right", fontsize=8.3, framealpha=0.92)
    fig.suptitle(
        f"PHÂN TÍCH HIỆN TƯỢNG ENERGY HOLE (E₀ = {e0:.0f} J, R = {int(r_m)} m, PAYLOAD = 64 B)",
        fontsize=13, fontweight="bold", y=1.02
    )
    plt.tight_layout()
    p41 = OUT_DIR / "hinh_4_1_energy_hole_fixed.png"
    plt.savefig(p41, dpi=300, bbox_inches="tight")
    plt.close(fig)

    # ---------------- FIG 4.2: Impact on Environmental Data by Sensor Type & Distance ----------------
    fig, axes = plt.subplots(1, 3, figsize=(16.5, 5.2), dpi=300)
    x = np.arange(len(sensor_types_order))
    w = 0.36

    mh_tot = [results["mh"]["type_total_deliv"].get(st, 0) for st in sensor_types_order]
    lb_tot = [results["lb"]["type_total_deliv"].get(st, 0) for st in sensor_types_order]
    axes[0].bar(x - w / 2, mh_tot, width=w, color="#dc2626", alpha=0.85, label="Minimum-Hop")
    axes[0].bar(x + w / 2, lb_tot, width=w, color="#2563eb", alpha=0.88, label="LB-ECMHR")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(st_labels, fontsize=9)
    axes[0].set_ylabel("Tổng số mẫu nhận (gói tin)", fontsize=9.5)
    axes[0].set_title("(A) Tổng mẫu nhận toàn bộ chu kỳ\n(Đầy đủ 5 loại cảm biến)", fontsize=10.5, fontweight="bold")
    axes[0].grid(axis="y", linestyle=":", alpha=0.5)
    axes[0].legend(fontsize=8.5)

    mh_mid_pdr = results["mh"]["band_pdr_mid"]
    lb_mid_pdr = results["lb"]["band_pdr_mid"]
    band_labels = ["<300m\n(Cận Sink)", "300–600m\n(Trung tâm)", "600–1000m\n(Ngoại vi)", ">1000m\n(Vùng biên)"]
    xb = np.arange(4)
    axes[1].bar(xb - w / 2, mh_mid_pdr, width=w, color="#dc2626", alpha=0.85, label="Minimum-Hop (Sau FND)")
    axes[1].bar(xb + w / 2, lb_mid_pdr, width=w, color="#2563eb", alpha=0.88, label="LB-ECMHR (Sau FND)")
    axes[1].set_xticks(xb)
    axes[1].set_xticklabels(band_labels, fontsize=8.8)
    axes[1].set_ylabel("Tỷ lệ nhận tin PDR (%)", fontsize=9.5)
    axes[1].set_ylim(0, 110)
    axes[1].set_title("(B) Độ phủ nhận tin giai đoạn giữa\n(Từ mốc FND đến HND)", fontsize=10.5, fontweight="bold")
    axes[1].grid(axis="y", linestyle=":", alpha=0.5)
    axes[1].legend(fontsize=8.5)

    axes[2].plot(xb, results["mh"]["band_pdr_late"], color="#dc2626", marker="o", lw=2.2, linestyle="--", label="Minimum-Hop (Cuối kỳ)")
    axes[2].plot(xb, results["lb"]["band_pdr_late"], color="#2563eb", marker="^", lw=2.2, label="LB-ECMHR (Cuối kỳ)")
    axes[2].set_xticks(xb)
    axes[2].set_xticklabels(band_labels, fontsize=8.8)
    axes[2].set_ylabel("Tỷ lệ nhận tin tại Sink (%)", fontsize=9.5)
    axes[2].set_ylim(-5, 110)
    axes[2].set_title("(C) Độ phủ dữ liệu giai đoạn cuối\n(Sau mốc HND)", fontsize=10.5, fontweight="bold")
    axes[2].grid(True, linestyle=":", alpha=0.5)
    axes[2].legend(fontsize=8.5)

    fig.suptitle(
        "ẢNH HƯỞNG CỦA ĐỊNH TUYẾN ĐẾN THU THẬP DỮ LIỆU MÔI TRƯỜNG (CẤU HÌNH CHUẨN 20 J)",
        fontsize=12.5, fontweight="bold", y=1.02
    )
    plt.tight_layout()
    p42 = OUT_DIR / "hinh_4_2_network_env_impact.png"
    plt.savefig(p42, dpi=300, bbox_inches="tight")
    plt.close(fig)

    # ---------------- FIG 4.4: PDR by Distance Band ----------------
    fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=300)
    ax.plot(xb, results["mh"]["band_pdr_early"], color="#16a34a", marker="s", lw=2.2, linestyle="-", label=f"Cả 2 giao thức trước FND (MH R{results['mh']['rounds_hit']['fnd']})")
    ax.plot(xb, results["lb"]["band_pdr_mid"], color="#2563eb", marker="^", lw=2.5, label=f"LB-ECMHR giai đoạn giữa (R{results['lb']['rounds_hit']['fnd']} → R{results['lb']['rounds_hit']['hnd']})")
    ax.plot(xb, results["mh"]["band_pdr_mid"], color="#dc2626", marker="o", lw=2.5, linestyle="-.", label=f"Minimum-Hop giai đoạn giữa (R{results['mh']['rounds_hit']['fnd']} → R{results['mh']['rounds_hit']['hnd']})")
    for i in range(4):
        ax.text(i, results["lb"]["band_pdr_mid"][i] + 2.5, f"{results['lb']['band_pdr_mid'][i]:.1f}%", ha="center", fontsize=8.8, fontweight="bold", color="#1e40af")
        ax.text(i, max(2, results["mh"]["band_pdr_mid"][i] - 5.5), f"{results['mh']['band_pdr_mid'][i]:.1f}%", ha="center", fontsize=8.8, fontweight="bold", color="#991b1b")
    ax.set_xticks(xb)
    ax.set_xticklabels(band_labels, fontsize=9.8)
    ax.set_ylabel("Tỷ lệ nhận tin PDR (%)", fontsize=10.5, fontweight="bold")
    ax.set_ylim(0, 112)
    ax.set_title("SO SÁNH TỶ LỆ NHẬN TIN PDR THEO 4 VÙNG KHOẢNG CÁCH ĐỊA LÝ", fontsize=12, fontweight="bold", pad=10)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower left", fontsize=9)
    plt.tight_layout()
    p44 = OUT_DIR / "hinh_4_4_pdr_by_distance.png"
    plt.savefig(p44, dpi=300, bbox_inches="tight")
    plt.close(fig)

    # ---------------- FIG 4.10: Generated vs Delivered per Round & Hop Distribution ----------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 5.2), dpi=300)
    r_mh = np.arange(1, len(results["mh"]["deliv_per_round"]) + 1)
    r_lb = np.arange(1, len(results["lb"]["deliv_per_round"]) + 1)
    ax1.plot(r_mh, results["mh"]["gen_per_round"], color="#94a3b8", lw=1.2, linestyle="--", label="Gói sinh ra (MH)")
    ax1.plot(r_mh, results["mh"]["deliv_per_round"], color="#dc2626", lw=1.8, label=f"MH nhận thành công (FND R{results['mh']['rounds_hit']['fnd']})")
    ax1.plot(r_lb, results["lb"]["deliv_per_round"], color="#2563eb", lw=1.8, label=f"LB-ECMHR nhận thành công (FND R{results['lb']['rounds_hit']['fnd']})")
    ax1.set_title("(A) Số gói tin sinh ra và nhận thành công theo Round", fontsize=11, fontweight="bold")
    ax1.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)", fontsize=10)
    ax1.set_ylabel("Số gói tin / round", fontsize=10)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper right", fontsize=8.8)

    all_hops = sorted(set(results["mh"]["hop_counter"].keys()) | set(results["lb"]["hop_counter"].keys()))
    mh_h_tot = max(1, sum(results["mh"]["hop_counter"].values()))
    lb_h_tot = max(1, sum(results["lb"]["hop_counter"].values()))
    mh_hpct = [100.0 * results["mh"]["hop_counter"].get(hp, 0) / mh_h_tot for hp in all_hops]
    lb_hpct = [100.0 * results["lb"]["hop_counter"].get(hp, 0) / lb_h_tot for hp in all_hops]
    xh = np.arange(len(all_hops))
    ax2.bar(xh - 0.18, mh_hpct, width=0.36, color="#dc2626", alpha=0.85, label="Minimum-Hop")
    ax2.bar(xh + 0.18, lb_hpct, width=0.36, color="#2563eb", alpha=0.88, label="LB-ECMHR")
    ax2.set_xticks(xh)
    ax2.set_xticklabels([str(hp) for hp in all_hops], fontsize=9.5)
    ax2.set_title("(B) Phân bố số bước nhảy (Hop) của các tuyến hợp lệ", fontsize=11, fontweight="bold")
    ax2.set_xlabel("Số bước nhảy (Hop) đến Sink", fontsize=10)
    ax2.set_ylabel("Tỷ lệ phần trăm (%)", fontsize=10)
    ax2.grid(axis="y", linestyle=":", alpha=0.5)
    ax2.legend(fontsize=9)

    plt.tight_layout()
    p410 = OUT_DIR / "hinh_4_10_packets_and_hops.png"
    plt.savefig(p410, dpi=300, bbox_inches="tight")
    plt.close(fig)

    summary = {
        "config": {
            "initial_energy_j": e0,
            "transmission_range_m": r_m,
            "payload_size_bytes": int(base_cfg["packet"]["payload_size_bytes"]),
            "energy_threshold_ratio": float(base_cfg["routing"]["energy_threshold_ratio"]),
            "max_rounds": max_rounds,
        },
        "minimum_hop": {
            "rounds_hit": results["mh"]["rounds_hit"],
            "fnd_round": results["mh"]["metrics"]["fnd_round"],
            "hnd_round": results["mh"]["metrics"]["hnd_round"],
            "lnd_round": results["mh"]["metrics"]["lnd_round"],
            "pdr": round(results["mh"]["metrics"]["pdr"] * 100, 2),
            "delivered_packets": results["mh"]["metrics"]["delivered_packets"],
            "generated_packets": results["mh"]["metrics"]["generated_packets"],
            "average_hop_count": round(results["mh"]["metrics"]["average_hop_count"], 2),
            "total_energy_consumed_j": round(results["mh"]["metrics"]["total_energy_consumed_j"], 2),
            "energy_efficiency_bits_per_j": round(results["mh"]["metrics"]["energy_efficiency_bits_per_j"], 1),
            "dead_nodes": results["mh"]["metrics"]["dead_nodes"],
            "band_pdr_mid": [round(v, 1) for v in results["mh"]["band_pdr_mid"]],
            "band_pdr_late": [round(v, 1) for v in results["mh"]["band_pdr_late"]],
        },
        "lb_ecmhr": {
            "rounds_hit": results["lb"]["rounds_hit"],
            "fnd_round": results["lb"]["metrics"]["fnd_round"],
            "hnd_round": results["lb"]["metrics"]["hnd_round"],
            "lnd_round": results["lb"]["metrics"]["lnd_round"],
            "pdr": round(results["lb"]["metrics"]["pdr"] * 100, 2),
            "delivered_packets": results["lb"]["metrics"]["delivered_packets"],
            "generated_packets": results["lb"]["metrics"]["generated_packets"],
            "average_hop_count": round(results["lb"]["metrics"]["average_hop_count"], 2),
            "total_energy_consumed_j": round(results["lb"]["metrics"]["total_energy_consumed_j"], 2),
            "energy_efficiency_bits_per_j": round(results["lb"]["metrics"]["energy_efficiency_bits_per_j"], 1),
            "dead_nodes": results["lb"]["metrics"]["dead_nodes"],
            "band_pdr_mid": [round(v, 1) for v in results["lb"]["band_pdr_mid"]],
            "band_pdr_late": [round(v, 1) for v in results["lb"]["band_pdr_late"]],
        },
    }
    METRICS_OUT.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {p41}, {p42}, {p44}, {p410} & {METRICS_OUT} (elapsed {time.time()-t0:.1f}s)")


if __name__ == "__main__":
    with open("config.yaml", "r", encoding="utf-8") as f:
        base_cfg = yaml.safe_load(f)
    if "--all" in sys.argv or not (OUT_DIR / "hinh_4_5_env_5_heatmaps.png").exists():
        generate_env_heatmaps_and_timeseries(base_cfg)
    run_lifecycle_and_generate_network_figures(base_cfg, max_rounds=10000)
