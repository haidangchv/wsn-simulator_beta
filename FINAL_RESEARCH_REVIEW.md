# FINAL RESEARCH REVIEW — WSN SIMULATOR (LEAN RESEARCH UPDATE)

**Ngày hoàn tất:** 2026-12-01  
**Phạm vi:** Mô hình chính thức với năng lượng nền `idle_energy_per_round_j = 0.002 J/nút/round` trên `wsn-simulator_beta` (`500` cảm biến, `2000 × 2000 m`, Sink `(1000, 1000)`, `R = 250 m`, `E0 = 20.0 J`, `64 B`, `250 kbps`, `1 round = 1 giờ`).

---

## 1. Tóm tắt các chỉnh sửa mã nguồn và cấu hình

| Tệp đã chỉnh sửa / bổ sung | Nội dung thay đổi chính |
| :--- | :--- |
| [config.yaml](file:///d:/wsn-simulator_beta/config.yaml) | Đặt cấu hình chính thức `energy.idle_energy_per_round_j: 0.002`, giữ `beacon_energy_per_round_j: 0.0`, giữ nguyên các tham số topology, vô tuyến, LB-ECMHR ($\alpha=0.20, \alpha_{soft}=0.02, W=24, \beta=2.0, \gamma=1.2, \Delta H=1$, `interval=6`, `k=6`), bảo mật và ELQI. |
| [routing/lb_ecmhr.py](file:///d:/wsn-simulator_beta/routing/lb_ecmhr.py) | Chuẩn hóa biến thể đối chứng kiểm soát `EC-only` (`load_balancing_enabled=False`): dùng cùng pipeline ứng viên và hàm chấm điểm `(hop_count, -bottleneck, tot_dist)` / `(low_energy_count, hop_count, -bottleneck, tot_dist)` ở Giai đoạn 2, chỉ tắt tải `max_load`, loại nút quá tải, trễ kép và detour (`max_extra_hops=0`). |
| [routing/route_manager.py](file:///d:/wsn-simulator_beta/routing/route_manager.py) | Bỏ điều kiện chặn `self.load_balancing_enabled` tại kiểm tra `any_soft_fallback_active` để `EC-only` và `LB-ECMHR` làm mới tuyến Soft Fallback nhất quán như nhau. |
| [simulation/simulator.py](file:///d:/wsn-simulator_beta/simulation/simulator.py) | Bổ sung theo dõi cột mốc `tnd_round` ($\ge 75\%$ nút chết = $375/500$ nút) và snapshot `"TND"` trong `lifetime_snapshots` và `get_metrics()`. |
| [tests/test_basal_energy_and_ec_only.py](file:///d:/wsn-simulator_beta/tests/test_basal_energy_and_ec_only.py) | Bổ sung 4 bài kiểm thử đơn vị xác minh cấu hình `0.002 J`, tiêu hao nền trên nút sống/cô lập/yếu pin, không âm năng lượng ở nút `DEAD`, bảo toàn năng lượng, chu trình `FND/HND/TND/LND` + checkpoint, và bất biến hành vi của `EC-only`. |
| [scripts/run_lean_research_experiments.py](file:///d:/wsn-simulator_beta/scripts/run_lean_research_experiments.py) | Kịch bản thực thi sạch 9 lượt mô phỏng chính thức, xuất CSV/JSON vào `outputs/lean_research/`. |
| [scripts/export_lean_summary_csvs.py](file:///d:/wsn-simulator_beta/scripts/export_lean_summary_csvs.py) | Xuất các bảng tóm tắt dạng CSV phẳng trong `outputs/lean_research/`. |
| [scripts/generate_lean_research_charts.py](file:///d:/wsn-simulator_beta/scripts/generate_lean_research_charts.py) | Sinh trọn bộ 8 nhóm biểu đồ nghiên cứu 300 DPI tại `docs/figures/lean_fig1_*.png` .. `lean_fig8_*.png`. |
| [docs/BAO_CAO_DO_AN_HOAN_CHINH.md](file:///d:/wsn-simulator_beta/docs/BAO_CAO_DO_AN_HOAN_CHINH.md) & [docs/HUONG_DAN_SUA_BAO_CAO_WORD.md](file:///d:/wsn-simulator_beta/docs/HUONG_DAN_SUA_BAO_CAO_WORD.md) | Viết lại toàn bộ báo cáo và hướng dẫn chỉnh Word theo 6 góp ý của TS. Trần Thanh Nam và bộ số liệu chính thức `0.002 J`. |

---

## 2. Kết quả kiểm thử tự động (`pytest`)

- Lệnh kiểm thử: `python -m pytest -v` (lưu chi tiết tại [pytest_results.txt](file:///d:/wsn-simulator_beta/outputs/lean_research/pytest_results.txt)).
- Kết quả: **81/81 passed (0 failed, 0 skipped)** trong `9,01 s` (gồm 77 kiểm thử gốc của hệ thống + 4 kiểm thử mới cho năng lượng nền `0.002 J`, `TND`/`LND`, bảo toàn năng lượng và `EC-only`).
- Smoke Test 100 round đầu trên `Seed 42` ([smoke_test_100r.json](file:///d:/wsn-simulator_beta/outputs/lean_research/smoke_test_100r.json)): cả `Minimum-Hop` và `LB-ECMHR` đều đạt tính đơn điệu `alive_nodes`/`dead_nodes`, không có năng lượng âm, `PDR = 100,0%`, sai số bảo toàn năng lượng $< 5 \times 10^{-10}\text{ J}$ và sai số phân rã $\approx 10^{-9}\text{ J}$.

---

## 3. Tóm tắt kết quả 9 lượt thực nghiệm chính thức (`0,002 J/nút/round`)

### 3.1. Đối chứng chính toàn vòng đời (`Seed 42`, Plaintext)
- **Tuổi thọ sớm (`FND`):** `Minimum-Hop = 101` vs **`LB-ECMHR = 1.026`** (**gấp $10,16\times$**). Tại Round 1.000, `LB-ECMHR` còn **$500/500$ nút sống** và giao **$500.000/500.000$ gói (PDR = $100\%$)**, trong khi `Minimum-Hop` đã chết $77$ nút (`423` sống, `475.923` gói).
- **Tuổi thọ muộn (`HND / TND / LND`):** `Minimum-Hop = 8.132 / 9.089 / 9.872` vs `LB-ECMHR = 8.231 / 9.093 / 9.926`. Khoảng cách hẹp ở cuối vòng đời phản ánh chính xác bản chất vật lý: sau khi vành đai 1-hop quanh Sink suy giảm ($\sim$Round $1.090 - 1.111$), $\sim 400$ nút ngoại vi mất kết nối đa chặng và chỉ tiêu hao nền $0,002\text{ J/round}$ (`Basal Energy` chiếm $64,1\%$ ở MH và $66,2\%$ ở LB trên tổng $10.000\text{ J}$).
- **Kết nối (`Func50 / ZeroConn`):** `MH = 1.111 / 9.789` vs `LB = 1.090 / 8.866`. Vì LB-ECMHR phân tải đồng đều trên toàn bộ 26 nút 1-hop nên vành đai này chạm ngưỡng năng lượng gần đồng loạt quanh Round $1.090$, trái ngược với MH chết cục bộ sớm từ Round 101 nhưng giữ sót 1–2 nút 1-hop ít tải kéo dài tới cuối.
- **Sản lượng & Hiệu suất:**
  - Tại **Round 2.000**: `LB-ECMHR` giao **`554.809` gói** ($33,86\text{ MiB}$, **+$4,39\%$** so với `531.502` của MH), hiệu suất **`54.108,9 bit/J`** (**+$5,88\%$** so với `51.101,7`), `Peak Load 1-hop = 44.633` (**-$52,4\%$** so với `93.778`), `CV_1hop = 0,5719` (**-$39,8\%$** so với `0,9506`).
  - Tại **LND**: `LB-ECMHR` giao **`589.784` gói** ($36,00\text{ MiB}$, **+$1,22\%$** so với `582.656`), hiệu suất **`30.196,9 bit/J`** (**+$1,22\%$**), tiêu thụ vô tuyến ít hơn **-$208,74\text{ J}$ (`-5,81%`)** ($3.383,61\text{ J}$ vs $3.592,35\text{ J}$).

### 3.2. Kiểm chứng 3 random seeds (`Seeds 42, 101, 2024`, 2.000 rounds)
- `FND`: `MH = 102,7 ± 1,5` (`101 / 104 / 103`) vs **`LB = 815,0 ± 182,7`** (`1.026 / 708 / 711`).
- `Func50`: `MH = 872,0 ± 210,5` vs `LB = 829,3 ± 226,0`.
- `Delivered Packets (2000r)`: `MH = 427.094 ± 92.135` vs `LB = 425.798 ± 111.798`.
- `Peak 1-hop Relay Load`: `MH = 77.715 ± 25.327` vs **`LB = 55.370 ± 32.346`**.
- `CV 1-hop`: `MH = 0,8641 ± 0,1570` vs **`LB = 0,6448 ± 0,2509`**.
- Ghi nhận thực nghiệm quan trọng: ở `Seed 2024` chỉ có $14$ nút 1-hop quanh Sink (so với $26$ ở Seed 42 và $22$ ở Seed 101), cổ chai hình học quá hẹp khiến `Peak Load` của LB vẫn ở mức $91.719$ (`CV = 0,9240`).

### 3.3. Thí nghiệm bóc tách `EC-only` (`Seed 42`, 2.000 rounds)
- Ở **Round 1.000** (`500.000` gói thành công ở cả `EC-only` và `LB-ECMHR`), `LB-ECMHR` giảm `Peak 1-hop` từ `48.690` xuống `38.418` (**-$21,1\%$**), giảm `CV_1hop` từ `0,6721` xuống `0,5205` (**-$22,6\%$**) và tiết kiệm năng lượng vô tuyến ($3.052,14\text{ J}$ vs $3.138,70\text{ J}$).
- Ở **Round 2.000**, `LB-ECMHR` giảm `Peak 1-hop` thêm **-$22,7\%$** so với `EC-only` (`44.633` vs `57.766`; MH là `93.778`), hạ `CV_1hop` xuống `0,5719` (`EC-only = 0,7241`; MH = `0,9506`), giữ nhiều nút sống hơn (`413` vs `407` vs `393`), dùng ít radio hơn (`3.379,92 J` vs `3.571,60 J`), trong khi `EC-only` giao nhiều gói hơn (`575.711` vs `554.809`) do đi đường ngắn hơn ở Giai đoạn 2.

### 3.4. Chi phí `AES-128-CCM-8` (`Seed 42`, `LB-ECMHR`, 50 rounds, có `0,002 J` nền)
- Payload mô hình truyền sóng tăng từ `64 B` lên `72 B` (`+8 B` tag; giá trị đo `float32` $4\text{ B} \to 12\text{ B}$ `ciphertext`; $12\text{ B}$ header gắn qua AAD và không cộng vào `RadioEnergyModel`).
- `PDR = 100,00%` ($25.000/25.000$ gói), **`CRYPTO_AUTH_FAILED = 0`**.
- `Radio Energy`: `150,394 J` $\to$ `169,193 J` (**+$12,50\%$**).
- `Basal Energy`: `50,000 J` $\to$ `50,000 J` (`0,00%`).
- `CPU Crypto Energy`: `0,000360 J` (**$0,3600\text{ mJ}$**, $\sim 0,00016\%$ tổng năng lượng).
- `Total Energy`: `200,394 J` $\to$ `219,194 J` (**+$9,38\%$**).
- `E2E Delay`: `12,224 ms` $\to$ `13,310 ms` (**+$1,086 ms / +$8,89\%$**, trong đó Enc+Dec CPU tốn `0,060 ms/gói`).

### 3.5. Kết quả phân hệ Môi trường, Nội suy IDW và ELQI (`E_basal = 0,002 J/round`, `Seed 42`)
- **Quan trắc 8 ngày liên tục (192 rounds, `LB-ECMHR + AES-128-CCM-8`):** Toàn bộ $96.000/96.000$ gói về Sink thành công (`PDR = 100,0%`, $0$ lỗi `CRYPTO_AUTH_FAILED`, tiêu thụ $649,56\text{ J}$ radio và $192,00\text{ J}$ basal). Nội suy IDW ($p=2$, lưới $70 \times 70$) tại R192 cho Nhiệt độ TB `29,20 °C`, Độ ẩm TB `70,41 %`, $\text{PM}_{2.5}$ TB `34,48 µg/m³` (đỉnh `73,84 µg/m³` vùng công nghiệp Đông Bắc), Gió TB `2,62 m/s`, Nước TB `71,94`. Toàn bộ $100/100$ phân khu ELQI đạt trung bình `87,81` điểm (`76,74 – 94,25`: 95 khu `Rất tốt`, 5 khu `Tốt` là `Z068, Z069, Z077, Z078, Z079`), $\Delta\text{ELQI}$ biến thiên nhẹ `-0,69` đến `+1,46` và độ tin cậy `Confidence` đạt `79,2% – 94,2%` (TB `88,3%`, `0` cảnh báo thiếu dữ liệu).
- **Thu thập theo loại cảm biến & khoảng cách (toàn vòng đời Plaintext `64 B`):** `LB-ECMHR` giao `589.784` mẫu (**+$7.128$** so với `582.656` của `MH`), cải thiện rõ ở nhóm độ ẩm (+`7.272`) và chất lượng nước (+`6.082`); giữ `PDR = 100%` trên mọi cự ly trong `R1–1.000` ($500.000$ vs $475.923$ mẫu).
- **Tích hợp `Định tuyến + AES-128-CCM-8` qua `2.500 rounds` (`72 B`):** `LB-ECMHR + AES` kéo dài `FND` từ Round `90` lên **Round `926`** (**10,29×**), thu được `504.769` mẫu hợp lệ (**+$20.646$ / +$4,26\%$** so với `484.123` của `MH + AES`), và duy trì $8\% - 14\%$ vùng phủ tin cậy trung tâm tại `R1.025–1.075` sau khi `MH + AES` rớt về `0%`.

---

## 4. Hạn chế và diễn giải khoa học

1. **Sink cố định không xóa bỏ hoàn toàn Energy Hole:** LB-ECMHR san phẳng tải và kéo dài `FND` hơn 10 lần trên `Seed 42`, nhưng về sau khi vành đai 1-hop cạn dần vẫn xảy ra phân mảnh quanh Sink.
2. **Năng lượng nền chi phối giai đoạn hậu phân mảnh (`HND/TND/LND`):** Vì các nút ngoại vi bị cô lập tiêu hao đồng đều $0,002\text{ J/round}$, không nên quy kết `HND`/`LND` chỉ do thuật toán định tuyến.
3. **Kênh truyền & MAC lý tưởng hóa:** Chưa mô hình hóa xung đột CSMA/CA hay pha-đinh ngẫu nhiên; phần Header $12\text{ B}$ trong AAD chưa được cộng vào chi phí truyền dẫn vật lý.
4. **Quy mô kiểm chứng bước đầu ($N = 3$ seeds):** Chưa quét độ nhạy đa tham số toàn phần; cần mở rộng tập seed nếu muốn khẳng định phổ quát trên mọi hình học mạng thưa vùng 1-hop.

---

## 5. Danh mục tệp dữ liệu, biểu đồ và báo cáo đã tạo

### Dữ liệu thô & bảng tổng hợp (`outputs/lean_research/`)
- [experiment_manifest.json](file:///d:/wsn-simulator_beta/outputs/lean_research/experiment_manifest.json)
- [pytest_results.txt](file:///d:/wsn-simulator_beta/outputs/lean_research/pytest_results.txt)
- [smoke_test_100r.json](file:///d:/wsn-simulator_beta/outputs/lean_research/smoke_test_100r.json)
- [main_comparison_seed42.json](file:///d:/wsn-simulator_beta/outputs/lean_research/main_comparison_seed42.json) & [main_comparison_seed42.csv](file:///d:/wsn-simulator_beta/outputs/lean_research/main_comparison_seed42.csv)
- [three_seed_2000r_summary.json](file:///d:/wsn-simulator_beta/outputs/lean_research/three_seed_2000r_summary.json), [three_seed_2000r_summary.csv](file:///d:/wsn-simulator_beta/outputs/lean_research/three_seed_2000r_summary.csv) & [three_seed_2000r_aggregate.csv](file:///d:/wsn-simulator_beta/outputs/lean_research/three_seed_2000r_aggregate.csv)
- [ablation_ec_only_2000r_summary.json](file:///d:/wsn-simulator_beta/outputs/lean_research/ablation_ec_only_2000r_summary.json) & [ablation_ec_only_2000r_summary.csv](file:///d:/wsn-simulator_beta/outputs/lean_research/ablation_ec_only_2000r_summary.csv)
- [crypto_50r_summary.json](file:///d:/wsn-simulator_beta/outputs/lean_research/crypto_50r_summary.json) & [crypto_50r_summary.csv](file:///d:/wsn-simulator_beta/outputs/lean_research/crypto_50r_summary.csv)
- [env_supplement_metrics.json](file:///d:/wsn-simulator_beta/outputs/lean_research/env_supplement_metrics.json) & [env_supplement_metrics.csv](file:///d:/wsn-simulator_beta/outputs/lean_research/env_supplement_metrics.csv) (tạo bởi [generate_lean_env_supplement.py](file:///d:/wsn-simulator_beta/scripts/generate_lean_env_supplement.py))
- Per-round CSVs & snapshots: `mh_seed42_full_per_round.csv`, `lb_seed42_full_per_round.csv`, `snapshots_seed42.json`, `mh_seed101_2000r_per_round.csv`, `lb_seed101_2000r_per_round.csv`, `mh_seed2024_2000r_per_round.csv`, `lb_seed2024_2000r_per_round.csv`, `ec_only_seed42_2000r_per_round.csv`, `ec_only_snapshots_seed42.json`, `crypto_plaintext_50r_per_round.csv`, `crypto_aes_ccm_50r_per_round.csv`.

### 8 nhóm biểu đồ cốt lõi + 7 biểu đồ môi trường đồng bộ `0,002 J` (`docs/figures/`)
1. [lean_fig1_network_lifetime.png](file:///d:/wsn-simulator_beta/docs/figures/lean_fig1_network_lifetime.png)
2. [lean_fig2_energy_and_breakdown.png](file:///d:/wsn-simulator_beta/docs/figures/lean_fig2_energy_and_breakdown.png)
3. [lean_fig3_connectivity.png](file:///d:/wsn-simulator_beta/docs/figures/lean_fig3_connectivity.png)
4. [lean_fig4_pdr_and_goodput.png](file:///d:/wsn-simulator_beta/docs/figures/lean_fig4_pdr_and_goodput.png)
5. [lean_fig5_cumulative_data_and_schedule.png](file:///d:/wsn-simulator_beta/docs/figures/lean_fig5_cumulative_data_and_schedule.png)
6. [lean_fig6_energy_hole.png](file:///d:/wsn-simulator_beta/docs/figures/lean_fig6_energy_hole.png)
7. [lean_fig7_relay_load_balancing.png](file:///d:/wsn-simulator_beta/docs/figures/lean_fig7_relay_load_balancing.png)
8. [lean_fig8_aes_ccm_overhead.png](file:///d:/wsn-simulator_beta/docs/figures/lean_fig8_aes_ccm_overhead.png)
9. Bộ 7 hình môi trường đồng bộ `0,002 J` (chữ rõ, đã loại bỏ lỗi ký tự `□□□`): [hinh_4_2_network_env_impact.png](file:///d:/wsn-simulator_beta/docs/figures/hinh_4_2_network_env_impact.png), [hinh_4_3_elqi_routing_impact_way1.png](file:///d:/wsn-simulator_beta/docs/figures/hinh_4_3_elqi_routing_impact_way1.png), [hinh_4_5_env_5_heatmaps.png](file:///d:/wsn-simulator_beta/docs/figures/hinh_4_5_env_5_heatmaps.png), [hinh_4_9_env_5_timeseries.png](file:///d:/wsn-simulator_beta/docs/figures/hinh_4_9_env_5_timeseries.png), [hinh_4_7_elqi_100_zones_fixed.png](file:///d:/wsn-simulator_beta/docs/figures/hinh_4_7_elqi_100_zones_fixed.png), [hinh_4_6_degradation_map_fixed.png](file:///d:/wsn-simulator_beta/docs/figures/hinh_4_6_degradation_map_fixed.png), [hinh_4_8_confidence_map_fixed.png](file:///d:/wsn-simulator_beta/docs/figures/hinh_4_8_confidence_map_fixed.png).
*(Cùng 5 hình kiến trúc/lưu đồ chuẩn: `hinh_2_1_bfs_flowchart.png`, `hinh_3_2_topology_500_nodes.png`, `hinh_3_3_route_sensor_10.png`, `hinh4_lb_ecmhr_detour_example.png`, `hinh_3_4_env_pipeline.png`).*

### Báo cáo hoàn chỉnh
- [BAO_CAO_DO_AN_HOAN_CHINH.md](file:///d:/wsn-simulator_beta/docs/BAO_CAO_DO_AN_HOAN_CHINH.md)
- [HUONG_DAN_SUA_BAO_CAO_WORD.md](file:///d:/wsn-simulator_beta/docs/HUONG_DAN_SUA_BAO_CAO_WORD.md)
- [FINAL_RESEARCH_REVIEW.md](file:///d:/wsn-simulator_beta/FINAL_RESEARCH_REVIEW.md)
