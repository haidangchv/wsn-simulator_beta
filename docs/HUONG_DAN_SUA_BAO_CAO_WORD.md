# HƯỚNG DẪN SỬA BÁO CÁO WORD THEO 6 GÓP Ý CỦA GIẢNG VIÊN VÀ MÔ HÌNH CHÍNH THỨC (`E_basal = 0,002 J/round`)
*(Đã đồng bộ 100% với cấu hình chính thức trong `config.yaml`: $E_0 = 20,0\text{ J}$, $R = 250\text{ m}$, payload $64\text{ B}$, $E_{basal} = 0,002\text{ J/nút/round}$, $\alpha = 0,20$, $W = 24$, $\beta = 2,0$, $\gamma = 1,2$, $\Delta H = 1$, $\alpha_{soft} = 0,02$, nguồn dữ liệu sạch trong `outputs/lean_research/` và báo cáo chuẩn [BAO_CAO_DO_AN_HOAN_CHINH.md](BAO_CAO_DO_AN_HOAN_CHINH.md))*

---

## CHECKLIST 6 GÓP Ý CỦA THẦY CẦN XỬ LÝ TRONG FILE WORD

1. **Mục 1.1 & 1.2 (Mở đầu):** Bổ sung đầy đủ cấu trúc *Đối tượng – Lý do lựa chọn – Hiệu quả định lượng* cho cả **LB-ECMHR** và **AES-128-CCM-8** (dán mục **B.1** bên dưới).
2. **Trang 15 trống:** Bật ký tự ẩn (`¶`) trong Word và xóa dấu ngắt trang `Page Break` thừa ở cuối Chương 2.
3. **Lỗi đánh máy & format:** Sửa các lỗi chính tả (mục **B.2**), xóa toàn bộ **caption hình bị lặp 2 lần**, đổi *"4.3 Kết quả dự kiến"* $\to$ *"4.3 Kết quả thực nghiệm và thảo luận"*, chuẩn hóa font Times New Roman 13pt, giãn dòng 1.5, bấm `Ctrl + A` $\to$ `F9` cập nhật Mục lục & Danh mục hình/bảng.
4. **Chuyển Bảng tham số hệ thống sang đầu Chương 4 (Mục 4.1):** Xóa tiểu mục 2.2.3 ở Chương 2; dán **Bảng 4.1** kèm đoạn thuyết minh ở mục **B.3** vào đầu Chương 4.
5. **Xóa hẳn Mục 3.6 (Giao diện Streamlit):** Xóa tiểu mục 3.6 và toàn bộ ảnh chụp màn hình dashboard/UI. Dùng bộ hình Matplotlib 300 DPI (`hinh_3_2_topology_500_nodes.png`, `hinh_3_3_route_sensor_10.png`) thay thế ảnh Topology và Route.
6. **Chèn trọn bộ 8 nhóm biểu đồ cốt lõi + phân hệ môi trường (Hình 4.1 – Hình 4.15) kèm trích dẫn & thảo luận:** Chèn đủ **Hình 4.1 – Hình 4.8** (`lean_fig1`..`lean_fig8`) và bộ **7 hình môi trường đồng bộ `0,002 J` (`Hình 4.9 – Hình 4.15`: `hinh_4_2`, `hinh_4_3`, `hinh_4_5`, `hinh_4_9`, `hinh_4_7`, `hinh_4_6`, `hinh_4_8`)**; mỗi hình và bảng đều được trích dẫn trong văn bản kèm ít nhất 1 đoạn phân tích định lượng (xu hướng, số liệu, nguyên nhân, ý nghĩa).

---

## PHẦN A. DANH MỤC HÌNH MATPLOTLIB 300 DPI CHUẨN ĐỂ CHÈN VÀO WORD (20 HÌNH)

| Hình trong báo cáo | File ảnh (300 DPI) | Vai trò |
| :--- | :--- | :--- |
| **Hình 2.1** | `docs/figures/hinh_2_1_bfs_flowchart.png` | Lưu đồ thuật toán Minimum-Hop (BFS) |
| **Hình 3.1** | `docs/figures/hinh_3_2_topology_500_nodes.png` | Topology mạng 500 nút ($R=250\text{ m}$, Seed 42, 26 nút 1-hop) |
| **Hình 3.2** | `docs/figures/hinh_3_3_route_sensor_10.png` | Minh họa tuyến đa chặng LB-ECMHR từ Sensor 10 |
| **Hình 3.3** | `docs/figures/hinh4_lb_ecmhr_detour_example.png` | Minh họa nguyên tắc đi vòng giới hạn $\Delta H = 1\text{ hop}$ |
| **Hình 3.4** | `docs/figures/hinh_3_4_env_pipeline.png` | Luồng xử lý dữ liệu môi trường 8 bước |
| **Hình 4.1** | `docs/figures/lean_fig1_network_lifetime.png` | Tuổi thọ mạng (Alive Nodes, đánh dấu FND, HND, LND) |
| **Hình 4.2** | `docs/figures/lean_fig2_energy_and_breakdown.png` | Năng lượng toàn mạng & phân rã Radio vs Basal Energy |
| **Hình 4.3** | `docs/figures/lean_fig3_connectivity.png` | Kết nối chức năng (Func50) & kết nối vật lý |
| **Hình 4.4** | `docs/figures/lean_fig4_pdr_and_goodput.png` | PDR theo cửa sổ 50 round & Goodput (0 – 2.500 rounds) |
| **Hình 4.5** | `docs/figures/lean_fig5_cumulative_data_and_schedule.png` | Dữ liệu về Sink lũy kế & Scheduled Delivery Ratio |
| **Hình 4.6** | `docs/figures/lean_fig6_energy_hole.png` | Phân tích Energy Hole theo khoảng cách tới Sink (cùng round & mốc) |
| **Hình 4.7** | `docs/figures/lean_fig7_relay_load_balancing.png` | Cân bằng tải relay: 1-hop load, Peak Load & CV (`MH` vs `EC-only` vs `LB`) |
| **Hình 4.8** | `docs/figures/lean_fig8_aes_ccm_overhead.png` | Chi phí bảo mật AES-128-CCM-8 vs Plaintext (50 rounds) |
| **Hình 4.9** | `docs/figures/hinh_4_2_network_env_impact.png` | Ảnh hưởng định tuyến đến thu thập dữ liệu 5 cảm biến & PDR theo cự ly |
| **Hình 4.10** | `docs/figures/hinh_4_3_elqi_routing_impact_way1.png` | Tác động kép của định tuyến và AES-128-CCM-8 đến ELQI & độ phủ tin cậy (2.500r) |
| **Hình 4.11** | `docs/figures/hinh_4_5_env_5_heatmaps.png` | Bản đồ nhiệt nội suy không gian IDW ($70 \times 70$) 5 thông số tại Round 192 |
| **Hình 4.12** | `docs/figures/hinh_4_9_env_5_timeseries.png` | Chuỗi thời gian 192 giờ (8 ngày) 5 chỉ số môi trường tại Sink |
| **Hình 4.13** | `docs/figures/hinh_4_7_elqi_100_zones_fixed.png` | Bản đồ Chỉ số Chất lượng Sống ELQI 100 phân khu tại Round 192 |
| **Hình 4.14** | `docs/figures/hinh_4_6_degradation_map_fixed.png` | Bản đồ xu hướng suy giảm chất lượng môi trường $\Delta\text{ELQI}$ 100 phân khu |
| **Hình 4.15** | `docs/figures/hinh_4_8_confidence_map_fixed.png` | Bản đồ mức độ tin cậy dữ liệu nội suy (Confidence Map) 100 phân khu |

---

## PHẦN B. CÁC ĐOẠN VĂN BẢN CHUẨN ĐỂ CẬP NHẬT TRỰC TIẾP VÀO WORD

### B.1. Sửa Mục 1.1 (Lý do chọn kỹ thuật & hiệu quả thực chứng với $E_{basal} = 0,002\text{ J/round}$)

> Để giải quyết bài toán suy kiệt cục bộ quanh Sink (*Energy Hole*), đề tài **lựa chọn nghiên cứu và đánh giá giao thức định tuyến đa chặng LB-ECMHR (*Load-Balanced Energy-Constrained Minimum-Hop Routing*)** thay cho định tuyến đường ngắn nhất truyền thống (*Minimum-Hop*). Lý do lựa chọn là vì *Minimum-Hop* chỉ tối ưu số bước nhảy tối thiểu theo đồ thị mà hoàn toàn bỏ qua mức pin còn lại và tải chuyển tiếp của nút trung gian, khiến một vài relay trục chính cận Sink cạn pin sớm ngay từ Round 101. Trong khi đó, **LB-ECMHR** kết hợp ràng buộc năng lượng hai giai đoạn ($\alpha = 0,20$ và dự phòng mềm $\alpha_{soft} = 0,02$), theo dõi tải cửa sổ trượt $W = 24$ có trễ kép (*hysteresis* $\beta = 2,0, \gamma = 1,2$) và đi vòng giới hạn $\Delta H = 1\text{ hop}$. Kết quả thực nghiệm trên cấu hình chính thức ($E_0 = 20,0\text{ J}$, $E_{basal} = 0,002\text{ J/round}$, Seed 42) chứng minh LB-ECMHR trì hoãn nút chết đầu tiên (**FND**) từ Round $101$ lên **Round $1.026$ (gấp $10,16\times$)**, giảm **$-52,4\%$** đỉnh tải 1-hop ($44.633$ vs $93.778$ gói) và hạ **$CV_{1\text{-hop}}$ xuống $-39,8\%$** ($0,5719$ vs $0,9506$).
>
> Song song với tầng định tuyến, đề tài **lựa chọn tích hợp cơ chế mã hóa có xác thực nhẹ AES-128-CCM-8** theo kiến trúc **đầu-cuối (*End-to-End*)** thay cho mật mã khóa công khai nặng nề hay mã hóa từng chặng gây tốn pin tại relay. Giải pháp này chỉ mã hóa 1 lần tại nút nguồn và giải mã xác thực 1 lần tại Sink với thẻ xác thực 8 byte, AAD 12 byte và Nonce 13 byte tái tạo 0-byte overhead. Thực nghiệm 50 rounds ($25.000$ gói) xác nhận cơ chế giữ nguyên **PDR = $100,00\%$** ($0$ lỗi xác thực), chi phí CPU cực thấp chỉ **$0,3600\text{ mJ}$** ($\sim 0,00016\%$ tổng năng lượng), mức tăng tổng năng lượng chỉ **+$9,38\%$** (+$12,50\%$ riêng năng lượng vô tuyến) và độ trễ tăng nhẹ **+$1,086\text{ ms}$ (+$8,89\%$)**.

---

### B.2. Danh sách lỗi chính tả cần tìm và thay thế (`Ctrl + H`) trong Word
- `tồn động` $\to$ `tồn đọng`
- `tiếp bước thành công trên, rực rỡ` $\to$ `tiếp bước thành công rực rỡ`
- `năm 20..` $\to$ `năm 2026`
- `chật lượng` $\to$ `chất lượng`
- `quang trọng` $\to$ `quan trọng`
- `Lỗ hỏng` $\to$ `Lỗ hổng`
- `điểu hình` $\to$ `điển hình`
- `điều là dữ liệu thô` $\to$ `đều là dữ liệu thô`
- `cạn kệt pin` $\to$ `cạn kiệt pin`
- `Mảng cảm biến không dây` $\to$ `Mạng cảm biến không dây`
- `Giao hiện` $\to$ `Giao diện`
- `E_th = α × E₀; E₀ = 20 J; α = 0,20 → E_th = 0,40 J` $\to$ `E_th = α × E₀; E₀ = 20 J; α = 0,20 → E_th = 4,0 J`
- Mục AR(1): đồng bộ **$\text{24 rounds/ngày (1 round = 1 giờ)}$ và $\rho = 0,72$**.
- Toàn bộ mô hình năng lượng: cập nhật $E_{basal} = 0,002\text{ J/nút/round}$ thay thế mọi giả định $E_{basal} = 0,0\text{ J}$ cũ.

---

### B.3. Bảng 4.1 (đặt tại đầu Chương 4 — Mục 4.1)

Sao chép trực tiếp **Bảng 4.1** và đoạn thuyết minh từ Mục 4.1 của file [BAO_CAO_DO_AN_HOAN_CHINH.md](BAO_CAO_DO_AN_HOAN_CHINH.md#L180-L210) (gồm cả thông số `idle_energy_per_round_j = 0,002 J/nút/round` tạo trần tuổi thọ tối đa $\le 10.000$ rounds).

---

### B.4. Các bảng số liệu chính thức mới (`0,002 J`) để dán vào Chương 4

#### Bảng 4.2. Kết quả đối chứng chính toàn vòng đời và các lát cắt (Seed 42)
- **FND:** MH = `101` | LB = `1.026` (**gấp $10,16\times$**)
- **Func50:** MH = `1.111` | LB = `1.090`
- **HND / TND / LND:** MH = `8.132 / 9.089 / 9.872` | LB = `8.231 / 9.093 / 9.926` (hội tụ gần do năng lượng nền $0,002\text{ J/round}$ chi phối các nút ngoại vi bị cô lập)
- **Delivered Packets (LND):** MH = `582.656` (`35,56 MiB`) | LB = **`589.784`** (`36,00 MiB`, **+$1,22\%$**; tại R2000: **`554.809`** vs `531.502`, **+$4,39\%$**; tại R1000: **`500.000`** vs `475.923`, giữ $500/500$ nút sống)
- **Energy Efficiency (bit/J):** R2000: `51.101,7` vs **`54.108,9`** (+$5,88\%$); LND: `29.832,0` vs **`30.196,9`** (+$1,22\%$)
- **Radio Energy / Basal Energy (LND):** MH = `3.592,35 J / 6.407,65 J` | LB = **`3.383,61 J / 6.616,39 J`** (tiết kiệm **-$208,74\text{ J}$** năng lượng vô tuyến)
- **Peak Relay Load 1-hop & $CV_{1\text{-hop}}$ (R2000):** MH = `93.778` (`CV = 0,9506`) | LB = **`44.633`** (-$52,4\%$, `CV = 0,5719` [-$39,8\%$])

#### Bảng 4.3. Kiểm chứng 3 random seeds (`42, 101, 2024` tại 2.000 rounds, Mean ± Sample Std)
- **FND:** MH = $102,7 \pm 1,5$ | LB = **$815,0 \pm 182,7$**
- **Func50:** MH = $872,0 \pm 210,5$ | LB = $829,3 \pm 226,0$
- **Delivered Packets:** MH = $427.094 \pm 92.135$ | LB = $425.798 \pm 111.798$
- **Peak Relay Load 1-hop:** MH = $77.715 \pm 25.327$ | LB = **$55.370 \pm 32.346$**
- **$CV_{1\text{-hop}}$:** MH = $0,8641 \pm 0,1570$ | LB = **$0,6448 \pm 0,2509$**

#### Bảng 4.4. Bóc tách `EC-only` (`Seed 42`, tại Round 2.000)
- **Minimum-Hop:** `FND = 101`, `Delivered = 531.502`, `Peak 1-hop = 93.778`, `CV_1hop = 0,9506`
- **EC-only:** `FND = 1.044`, `Delivered = 575.711`, `Peak 1-hop = 57.766`, `CV_1hop = 0,7241`
- **LB-ECMHR:** `FND = 1.026`, `Delivered = 554.809`, `Peak 1-hop = 44.633` (**-$22,7\%$ vs EC-only**), `CV_1hop = 0,5719` (**-$21,0\%$ vs EC-only**)

#### Bảng 4.5. Chi phí `AES-128-CCM-8` (`Seed 42`, `LB-ECMHR`, 50 rounds, có $E_{basal} = 0,002\text{ J/r}$)
- **Payload truyền sóng:** `64 B` $\to$ `72 B` (**+$12,50\%$**; $12\text{ B}$ header AAD không cộng vào radio energy)
- **PDR / Lỗi xác thực:** `100,00%` / `0`
- **Radio Energy:** `150,39 J` $\to$ `169,19 J` (**+$12,50\%$**)
- **Basal Energy:** `50,00 J` $\to$ `50,00 J` (`0,00%`)
- **CPU Crypto Energy:** `0,3600 mJ` ($\sim 0,00016\%$ tổng E)
- **Total Energy:** `200,39 J` $\to$ `219,19 J` (**+$9,38\%$**)
- **Avg E2E Delay:** `12,224 ms` $\to$ `13,310 ms` (**+$1,086 ms / +$8,89\%$**)

#### Bảng 4.6. Tác động tích hợp `Định tuyến + AES-128-CCM-8` đến ELQI (`2.500 rounds`, $E_{basal} = 0,002\text{ J/r}$)
- **FND:** `MH + AES = Round 90` | **`LB + AES = Round 926`** (**gấp $10,29\times$**)
- **Func50:** `MH + AES = Round 996` | `LB + AES = Round 981`
- **Tổng mẫu hợp lệ thu được tại Sink:** `MH + AES = 484.123` | **`LB + AES = 504.769`** (**+$20.646$ / +$4,26\%$**)
- **Vòng cuối còn 100/100 phân khu tin cậy / Vòng đầu $< 50\%$:** `MH + AES = R1000 / R1025` | `LB + AES = R975 / R1000` (giữ thêm $8\% - 14\%$ vùng trung tâm tại `R1025–1075` trước khi rơi về `0%`)

---

### B.5. Nội dung bổ sung chi tiết cho Phân hệ Môi trường (dán từ [BAO_CAO_DO_AN_HOAN_CHINH.md](BAO_CAO_DO_AN_HOAN_CHINH.md))

- **Mục 2.5 – 2.6 (Chương 2):** Bổ sung đầy đủ công thức sinh dữ liệu không gian–thời gian (`AR(1)` $\rho = 0,72$, $24\text{ rounds/ngày}$), thuật toán nội suy **IDW** ($p=2$, lưới $70 \times 70$), cơ chế lọc tươi 6 rounds, **Bảng 2.3** (5 cảm biến), công thức chuẩn hóa tuyến tính từng đoạn tạo sub-index $I_k$, công thức tổng hợp **ELQI** kèm trọng số **EPI** (**Bảng 2.4**), 5 mức phân loại ELQI (**Bảng 2.5**), công thức độ tin cậy $C(z,t)$ và ngưỡng cảnh báo $\Delta\text{ELQI}$ (`-8,0` / `-15,0`).
- **Mục 3.4 (Chương 3):** Bổ sung **3.4.1** (luồng xử lý 8 bước gắn với Hình 3.4) và **3.4.2** (kịch bản chu kỳ ngày–đêm, đợt ô nhiễm giữa tuần và luồng RNG độc lập theo ngày `env_seed`).
- **Mục 4.6 (Chương 4):** Thay mục minh họa cũ bằng 4 tiểu mục đầy đủ (**4.6.1 – 4.6.4**), **Bảng 4.6** và trọn bộ **7 hình Hình 4.9 – Hình 4.15** đồng bộ hoàn toàn trên `outputs/lean_research/env_supplement_metrics.json`.

*(Toàn bộ các đoạn phân tích chi tiết cho từng hình **Hình 4.1 – Hình 4.15** và từng bảng **Bảng 4.1 – Bảng 4.6** đã được viết hoàn chỉnh theo đúng văn phong học thuật trong [BAO_CAO_DO_AN_HOAN_CHINH.md](BAO_CAO_DO_AN_HOAN_CHINH.md), sẵn sàng sao chép trực tiếp sang file Word).*
