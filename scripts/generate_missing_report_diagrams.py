import json
import sys
import time
from copy import deepcopy
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import yaml
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.network import WirelessSensorNetwork
from environment.analyzer import EnvironmentalAnalyzer
from simulation.simulator import WSNSimulator
from topology.deployment import create_sink, deploy_sensors

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Segoe UI"]
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = Path("docs/figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)
METRICS_PATH = Path("outputs/way1_elqi_2500r_metrics.json")
METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)


def _draw_box(ax, cx, cy, w, h, text, fc="#eff6ff", ec="#2563eb", lw=1.6, fs=9.8, fw="bold", tc="#0f172a", radius=0.02):
    box = FancyBboxPatch(
        (cx - w / 2, cy - h / 2),
        w,
        h,
        boxstyle=f"round,pad=0.008,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=3,
    )
    ax.add_patch(box)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, fontweight=fw, color=tc, zorder=4)


def _draw_diamond(ax, cx, cy, w, h, text, fc="#fef3c7", ec="#d97706", lw=1.6, fs=9.5, fw="bold"):
    pts = np.array([
        [cx, cy + h / 2],
        [cx + w / 2, cy],
        [cx, cy - h / 2],
        [cx - w / 2, cy],
    ])
    poly = Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
    ax.add_patch(poly)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, fontweight=fw, color="#0f172a", zorder=4)


def _draw_arrow(ax, p1, p2, label=None, label_pos=(0, 0), rad=0.0, col="#334155"):
    arr = FancyArrowPatch(
        p1,
        p2,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=6,head_width=3.8",
        color=col,
        linewidth=1.5,
        zorder=2,
    )
    ax.add_patch(arr)
    if label:
        ax.text(
            label_pos[0],
            label_pos[1],
            label,
            ha="center",
            va="center",
            fontsize=9.0,
            fontweight="bold",
            color="#1e293b",
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.85),
            zorder=5,
        )


def generate_bfs_flowchart():
    """Sinh Hình 2.1: Lưu đồ thuật toán BFS tìm đường ngắn nhất Minimum-Hop."""
    fig, ax = plt.subplots(figsize=(9.5, 9.2), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Nodes
    _draw_box(ax, 0.38, 0.94, 0.24, 0.055, "Bắt đầu", fc="#dcfce7", ec="#16a34a", radius=0.03)
    _draw_box(ax, 0.38, 0.84, 0.44, 0.068, "Nhập nút nguồn S, đích Sink (D)\nvà đồ thị láng giềng G = (V, E)", fc="#ede9fe", ec="#7c3aed")
    _draw_box(ax, 0.38, 0.72, 0.50, 0.068, "Đưa S vào hàng đợi (Queue)\nvà đánh dấu S đã được truy cập", fc="#dbeafe", ec="#2563eb")
    _draw_diamond(ax, 0.38, 0.58, 0.36, 0.11, "Hàng đợi có\nrỗng không?")
    _draw_box(ax, 0.38, 0.43, 0.46, 0.062, "Lấy nút u ở đầu hàng đợi\nvà duyệt các láng giềng v kề u", fc="#dbeafe", ec="#2563eb")
    _draw_diamond(ax, 0.38, 0.29, 0.34, 0.11, "v chưa thăm và\nv là Sink (D)?")
    _draw_box(ax, 0.38, 0.13, 0.50, 0.072, "Đánh dấu v đã thăm, lưu Parent[v] = u\nvà đưa v vào cuối hàng đợi Queue", fc="#dbeafe", ec="#2563eb")

    # Right branch outcomes
    _draw_box(ax, 0.81, 0.58, 0.28, 0.072, "Không tồn tại đường đi\n(Báo trạng thái NO_ROUTE)", fc="#fee2e2", ec="#dc2626")
    _draw_box(ax, 0.81, 0.43, 0.24, 0.055, "Kết thúc", fc="#dcfce7", ec="#16a34a", radius=0.03)
    _draw_box(ax, 0.81, 0.29, 0.28, 0.072, "Truy vết ngược mảng Parent\ntừ D về nguồn S", fc="#ede9fe", ec="#7c3aed")
    _draw_box(ax, 0.81, 0.13, 0.28, 0.072, "Trả về đường đi ngắn nhất\n(Số hop nhỏ nhất)", fc="#dcfce7", ec="#16a34a")

    # Arrows
    _draw_arrow(ax, (0.38, 0.908), (0.38, 0.878))
    _draw_arrow(ax, (0.38, 0.802), (0.38, 0.758))
    _draw_arrow(ax, (0.38, 0.682), (0.38, 0.635))
    _draw_arrow(ax, (0.38, 0.525), (0.38, 0.465), label="Không", label_pos=(0.33, 0.495))
    _draw_arrow(ax, (0.38, 0.395), (0.38, 0.345))
    _draw_arrow(ax, (0.38, 0.235), (0.38, 0.170), label="Không", label_pos=(0.33, 0.205))

    _draw_arrow(ax, (0.56, 0.58), (0.665, 0.58), label="Có", label_pos=(0.61, 0.60))
    _draw_arrow(ax, (0.81, 0.54), (0.81, 0.462))
    _draw_arrow(ax, (0.55, 0.29), (0.665, 0.29), label="Có", label_pos=(0.605, 0.31))
    _draw_arrow(ax, (0.81, 0.25), (0.81, 0.170))

    # Loop back line from bottom box to queue check
    ax.plot([0.125, 0.06, 0.06, 0.195], [0.13, 0.13, 0.58, 0.58], color="#334155", lw=1.5, zorder=2)
    _draw_arrow(ax, (0.16, 0.58), (0.20, 0.58))

    ax.set_title(
        "LƯU ĐỒ THUẬT TOÁN TÌM ĐƯỜNG NGẮN NHẤT MINIMUM-HOP (BFS)",
        fontsize=12.5,
        fontweight="bold",
        pad=10,
    )
    plt.tight_layout()
    out_path = OUT_DIR / "hinh_2_1_bfs_flowchart.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_path}")


def generate_env_pipeline_diagram():
    """Sinh Hình 3.4: Sơ đồ 8 bước Pipeline thu thập, bảo mật và phân tích dữ liệu môi trường (không Streamlit)."""
    fig, ax = plt.subplots(figsize=(13.2, 6.8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    _draw_box(
        ax,
        0.50,
        0.90,
        0.52,
        0.095,
        "CẤU HÌNH HỆ THỐNG & ĐỒ THỊ MẠNG\n(500 nút, 5 nhóm chỉ số, vị trí (x, y), round r, khóa AES-128)",
        fc="#e0f2fe",
        ec="#0284c7",
        fs=9.8,
    )

    # Row 1 (left -> right): Steps 1, 2
    _draw_box(
        ax,
        0.26,
        0.72,
        0.40,
        0.11,
        "1. Sinh & Đo dữ liệu môi trường tại nút\n(Trường Gaussian 2D + Chu kỳ 24h + AR(1) ρ=0,72)\nGhi last_value, unit, round",
        fc="#dcfce7",
        ec="#16a34a",
        fs=9.2,
    )
    _draw_box(
        ax,
        0.74,
        0.72,
        0.40,
        0.11,
        "2. Đóng gói & Mã hóa đầu-cuối tại nguồn\n(Packet 64B + Tag 8B, Nonce 13B zero-overhead)\nXác thực Header bất biến qua AAD 12B",
        fc="#ede9fe",
        ec="#7c3aed",
        fs=9.2,
    )

    # Row 2 (right -> left): Steps 3, 4
    _draw_box(
        ax,
        0.74,
        0.50,
        0.40,
        0.11,
        "3. Định tuyến đa chặng LB-ECMHR\n(Chuyển tiếp trong suốt qua Relay khỏe,\ntrừ năng lượng TX/RX theo mô hình Heinzelman)",
        fc="#ffedd5",
        ec="#ea580c",
        fs=9.2,
    )
    _draw_box(
        ax,
        0.26,
        0.50,
        0.40,
        0.11,
        "4. Tiếp nhận & Giải mã tại Sink\n(Kiểm tra Tag 8B/AAD; loại CRYPTO_AUTH_FAILED)\nChỉ gói hợp lệ (delivered) đi tiếp",
        fc="#dcfce7",
        ec="#15803d",
        fs=9.2,
    )

    # Row 3 (left -> right): Steps 5, 6
    _draw_box(
        ax,
        0.26,
        0.28,
        0.40,
        0.11,
        "5. Lưu trữ dữ liệu quan trắc\n(EnvironmentCollector: tách bạch\nGenerated vs Received theo loại & round)",
        fc="#e0f2fe",
        ec="#0284c7",
        fs=9.2,
    )
    _draw_box(
        ax,
        0.74,
        0.28,
        0.40,
        0.11,
        "6. Nội suy không gian IDW (p = 2)\n(Lọc bản tin tươi <= 6 giờ; tạo lưới 70×70\nvà ước lượng tâm 100 phân khu Z001–Z100)",
        fc="#ede9fe",
        ec="#7c3aed",
        fs=9.2,
    )

    # Row 4 (right -> left): Steps 7, 8
    _draw_box(
        ax,
        0.74,
        0.08,
        0.40,
        0.11,
        "7. Tính điểm ELQI & Độ tin cậy\n(Chuẩn hóa 5 chỉ số theo trọng số EPI;\ntính Confidence từ khoảng cách, độ tươi, PDR)",
        fc="#ecfdf5",
        ec="#059669",
        fs=9.2,
    )
    _draw_box(
        ax,
        0.26,
        0.08,
        0.40,
        0.11,
        "8. Phân tích suy giảm & Xuất kết quả\n(So sánh ΔELQI theo tuần, phát cảnh báo vùng,\nxuất CSV & đồ thị đánh giá khoa học)",
        fc="#f1f5f9",
        ec="#475569",
        fs=9.2,
    )

    # Arrows connecting the snake flow
    _draw_arrow(ax, (0.36, 0.85), (0.26, 0.78))
    _draw_arrow(ax, (0.465, 0.72), (0.535, 0.72))
    _draw_arrow(ax, (0.74, 0.66), (0.74, 0.56))
    _draw_arrow(ax, (0.535, 0.50), (0.465, 0.50))
    _draw_arrow(ax, (0.26, 0.44), (0.26, 0.34))
    _draw_arrow(ax, (0.465, 0.28), (0.535, 0.28))
    _draw_arrow(ax, (0.74, 0.22), (0.74, 0.14))
    _draw_arrow(ax, (0.535, 0.08), (0.465, 0.08))

    ax.set_title(
        "LUỒNG XỬ LÝ DỮ LIỆU MÔI TRƯỜNG TỪ ĐO LƯỜNG ĐẾN ĐÁNH GIÁ CHẤT LƯỢNG SỐNG ELQI",
        fontsize=12.5,
        fontweight="bold",
        pad=10,
    )
    plt.tight_layout()
    out_path = OUT_DIR / "hinh_3_4_env_pipeline.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_path}")


def generate_elqi_routing_impact_way1(base_cfg, max_rounds=2500, sample_interval=25):
    """Sinh Hình 4.3 theo đúng cấu hình config.yaml (20 J, 250 m, 64 B, trọng số EPI) qua 2.500 rounds."""
    print(f"Running Way-1 ELQI impact simulation ({max_rounds} rounds, sample every {sample_interval} rounds)...")
    t0 = time.time()

    sample_rounds = list(range(sample_interval, max_rounds + 1, sample_interval))
    if 1 not in sample_rounds:
        sample_rounds = [1] + sample_rounds

    runs = {}
    for key, alg in [("mh", "minimum_hop"), ("lb", "lb_ecmhr")]:
        ts = time.time()
        cfg = deepcopy(base_cfg)
        cfg["routing"]["algorithm"] = alg
        cfg["environment"]["enabled"] = True
        cfg["environment"]["analysis_interval_rounds"] = max_rounds + 100  # Avoid redundant internal rebuilds
        cfg["routing"]["lb_ecmhr"]["route_update_interval_rounds"] = 12

        sensors = deploy_sensors(cfg)
        sink = create_sink(cfg)
        net = WirelessSensorNetwork(sensors=sensors, sink=sink)
        net.build_topology()
        sim = WSNSimulator(network=net, config=cfg, routing_algorithm=alg)
        analyzer = EnvironmentalAnalyzer(cfg)
        sx, sy = sink.x, sink.y

        # Identify near (<400 m) and far (>800 m) zones once
        from environment.zones import create_zones

        zones_df = create_zones(cfg)
        zone_dist = np.hypot(zones_df["center_x"] - sx, zones_df["center_y"] - sy)
        near_mask = (zone_dist < 400.0).to_numpy()
        far_mask = (zone_dist > 800.0).to_numpy()

        rounds_axis = []
        mean_elqi_all = []
        mean_elqi_near = []
        mean_elqi_far = []
        valid_zone_pct = []
        confident_zone_pct = []

        sample_set = set(sample_rounds)
        for r in range(1, max_rounds + 1):
            sim.run_round()
            # Keep collector bounded to last 7 rounds (freshness_max_rounds + 1) for speed & low memory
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
                valid_pct = 100.0 * float(valid_mask.sum()) / len(zs)
                conf_pct = 100.0 * float(conf_mask.sum()) / len(zs)
                valid_zone_pct.append(valid_pct)
                confident_zone_pct.append(conf_pct)

                # Record mean ELQI when confident data exists in region
                mean_elqi_all.append(
                    float(zs.loc[conf_mask, "elqi"].mean()) if conf_mask.any() else np.nan
                )
                near_conf = conf_mask & near_mask
                far_conf = conf_mask & far_mask
                mean_elqi_near.append(
                    float(zs.loc[near_conf, "elqi"].mean()) if near_conf.any() else np.nan
                )
                mean_elqi_far.append(
                    float(zs.loc[far_conf, "elqi"].mean()) if far_conf.any() else np.nan
                )

        m = sim.get_metrics()
        runs[key] = {
            "rounds": rounds_axis,
            "mean_elqi_all": mean_elqi_all,
            "mean_elqi_near": mean_elqi_near,
            "mean_elqi_far": mean_elqi_far,
            "valid_zone_pct": valid_zone_pct,
            "confident_zone_pct": confident_zone_pct,
            "fnd_round": m["fnd_round"],
            "final_conf_pct": confident_zone_pct[-1],
            "final_valid_pct": valid_zone_pct[-1],
        }
        print(
            f"  [{alg}] {max_rounds}r in {time.time()-ts:.1f}s | FND={m['fnd_round']} | "
            f"final confident zones={confident_zone_pct[-1]:.1f}% | final valid zones={valid_zone_pct[-1]:.1f}%"
        )

    # Plot 2x2 figure
    fig, axes = plt.subplots(2, 2, figsize=(14.5, 9.6), dpi=300)
    r_mh = np.array(runs["mh"]["rounds"])
    r_lb = np.array(runs["lb"]["rounds"])

    # (A) Mean ELQI across whole network
    ax = axes[0][0]
    ax.plot(r_mh, runs["mh"]["mean_elqi_all"], color="#dc2626", lw=1.9, label="Minimum-Hop (ELQI TB vùng tin cậy)")
    ax.plot(r_lb, runs["lb"]["mean_elqi_all"], color="#2563eb", lw=2.0, label="LB-ECMHR (ELQI TB vùng tin cậy)")
    ax.set_title("(A) Điểm ELQI trung bình các phân khu đạt độ tin cậy", fontsize=11, fontweight="bold")
    ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)")
    ax.set_ylabel("Chỉ số ELQI (0 – 100)")
    ax.set_ylim(55, 96)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower right", fontsize=8.8)

    # (B) Minimum-Hop Near vs Far
    ax = axes[0][1]
    ax.plot(r_mh, runs["mh"]["mean_elqi_near"], color="#dc2626", lw=1.9, linestyle="--", label="MH: Vùng gần Sink (<400m)")
    ax.plot(r_mh, runs["mh"]["mean_elqi_far"], color="#6d28d9", lw=2.0, label="MH: Vùng xa Sink (>800m)")
    if runs["mh"]["fnd_round"]:
        ax.axvline(runs["mh"]["fnd_round"], color="#ef4444", linestyle=":", lw=1.3, label=f"FND MH (Round {runs['mh']['fnd_round']})")
    ax.set_title("(B) Minimum-Hop: ELQI vùng gần Sink và vùng xa Sink", fontsize=11, fontweight="bold")
    ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)")
    ax.set_ylabel("Chỉ số ELQI (0 – 100)")
    ax.set_ylim(55, 96)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower right", fontsize=8.8)

    # (C) LB-ECMHR Near vs Far
    ax = axes[1][0]
    ax.plot(r_lb, runs["lb"]["mean_elqi_near"], color="#2563eb", lw=1.9, linestyle="--", label="LB-ECMHR: Vùng gần Sink (<400m)")
    ax.plot(r_lb, runs["lb"]["mean_elqi_far"], color="#d97706", lw=2.0, label="LB-ECMHR: Vùng xa Sink (>800m)")
    if runs["lb"]["fnd_round"]:
        ax.axvline(runs["lb"]["fnd_round"], color="#2563eb", linestyle=":", lw=1.3, label=f"FND LB-ECMHR (Round {runs['lb']['fnd_round']})")
    ax.set_title("(C) LB-ECMHR: ELQI vùng gần Sink và vùng xa Sink", fontsize=11, fontweight="bold")
    ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)")
    ax.set_ylabel("Chỉ số ELQI (0 – 100)")
    ax.set_ylim(55, 96)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower right", fontsize=8.8)

    # (D) Confident Zone Coverage % (confidence >= 0.45 and >= 3/5 indicators)
    ax = axes[1][1]
    mh_cov = np.array(runs["mh"]["confident_zone_pct"])
    lb_cov = np.array(runs["lb"]["confident_zone_pct"])
    ax.plot(r_mh, mh_cov, color="#dc2626", lw=2.2, linestyle="--", label="Minimum-Hop (% Zone đủ tin cậy)")
    ax.plot(r_lb, lb_cov, color="#2563eb", lw=2.4, label="LB-ECMHR (% Zone đủ tin cậy)")
    ax.fill_between(r_lb, mh_cov, lb_cov, where=(lb_cov >= mh_cov), color="#bfdbfe", alpha=0.45, label="Vùng LB-ECMHR duy trì độ phủ cao hơn")
    ax.axhline(50.0, color="#64748b", linestyle=":", lw=1.1, label="Ngưỡng 50% diện tích bản đồ")
    ax.set_title("(D) Tỷ lệ phân khu đạt chuẩn tin cậy tính ELQI (Conf >= 45%)", fontsize=11, fontweight="bold")
    ax.set_xlabel("Round mô phỏng (1 Round = 1 Giờ)")
    ax.set_ylabel("Tỷ lệ Zone đạt chuẩn (%)")
    ax.set_ylim(-5, 108)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower left", fontsize=8.6)

    fig.suptitle(
        "ĐÁNH GIÁ TÁC ĐỘNG CỦA ĐỊNH TUYẾN ĐẾN CHỈ SỐ ELQI VÀ ĐỘ PHỦ QUAN TRẮC (E₀ = 20 J, R = 250 m, 2.500 ROUNDS)",
        fontsize=12.8,
        fontweight="bold",
        y=0.99,
    )
    plt.tight_layout()
    out_path = OUT_DIR / "hinh_4_3_elqi_routing_impact_way1.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)

    # Compute summary stats for exact citation
    mh_drop_r = next((r for r, c in zip(r_mh, mh_cov) if c < 50.0), None)
    lb_drop_r = next((r for r, c in zip(r_lb, lb_cov) if c < 50.0), None)
    summary = {
        "max_rounds": max_rounds,
        "sample_interval": sample_interval,
        "minimum_hop": {
            "fnd_round": runs["mh"]["fnd_round"],
            "first_below_50_conf_round": int(mh_drop_r) if mh_drop_r is not None else None,
            "final_conf_pct": round(float(runs["mh"]["final_conf_pct"]), 1),
            "r1200_conf_pct": round(float(runs["mh"]["confident_zone_pct"][runs["mh"]["rounds"].index(1200)]), 1),
            "r1500_conf_pct": round(float(runs["mh"]["confident_zone_pct"][runs["mh"]["rounds"].index(1500)]), 1),
            "r2000_conf_pct": round(float(runs["mh"]["confident_zone_pct"][runs["mh"]["rounds"].index(2000)]), 1),
            "mean_elqi_all_early": round(float(np.nanmean(runs["mh"]["mean_elqi_all"][:4])), 2),
        },
        "lb_ecmhr": {
            "fnd_round": runs["lb"]["fnd_round"],
            "first_below_50_conf_round": int(lb_drop_r) if lb_drop_r is not None else None,
            "final_conf_pct": round(float(runs["lb"]["final_conf_pct"]), 1),
            "r1200_conf_pct": round(float(runs["lb"]["confident_zone_pct"][runs["lb"]["rounds"].index(1200)]), 1),
            "r1500_conf_pct": round(float(runs["lb"]["confident_zone_pct"][runs["lb"]["rounds"].index(1500)]), 1),
            "r2000_conf_pct": round(float(runs["lb"]["confident_zone_pct"][runs["lb"]["rounds"].index(2000)]), 1),
            "mean_elqi_all_early": round(float(np.nanmean(runs["lb"]["mean_elqi_all"][:4])), 2),
        },
    }
    METRICS_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {out_path} & {METRICS_PATH} in {time.time()-t0:.1f}s")
    print("Summary:", json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    generate_bfs_flowchart()
    generate_env_pipeline_diagram()
    with open("config.yaml", "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    generate_elqi_routing_impact_way1(cfg, max_rounds=2500, sample_interval=25)
