# HƯỚNG DẪN SỬA BÁO CÁO WORD THEO 6 GÓP Ý CỦA GIẢNG VIÊN HƯỚNG DẪN
*(Đã đồng bộ 100% với cấu hình Cách 1 trong `config.yaml`: $E_0 = 20.0\text{ J}$, $R = 250\text{ m}$, payload $64\text{ B}$, $\alpha = 0.20$, $W = 24$, $\beta = 2.0$, $\gamma = 1.2$, $\Delta H = 1$, $\alpha_{soft} = 0.02$, $E_{basal} = 0.0\text{ J}$, trọng số ELQI quy đổi từ EPI và số liệu thực nghiệm 10.000 rounds trong `outputs/way1_report_metrics.json`)*

---

## CHECKLIST 6 GÓP Ý CỦA THẦY CẦN XỬ LÝ TRONG FILE WORD

1. **Mục 1.1 & 1.2 (Mở đầu):** Bổ sung rõ lý do chọn kỹ thuật định tuyến `LB-ECMHR`, mã hóa `AES-128-CCM` và hiệu quả mang lại (dán mục **B.1** bên dưới).
2. **Trang 15 trống:** Bật ký tự ẩn (`¶`) trong Word và xóa dấu ngắt trang `Page Break` thừa ở cuối Chương 2.
3. **Lỗi đánh máy & format:** Sửa các lỗi chính tả (mục **B.2**), xóa toàn bộ **caption hình bị lặp 2 lần**, đổi *"4.3 Kết quả dự kiến"* → *"4.3 Kết quả thực nghiệm và thảo luận"*, chuẩn hóa font Times New Roman 13pt, giãn dòng 1.5, bấm `Ctrl + A` → `F9` cập nhật Mục lục & Danh mục hình/bảng.
4. **Chuyển Bảng 3 (Tham số hệ thống) từ Mục 2.2.3 sang đầu Chương 4 (Mục 4.1):** Xóa tiểu mục 2.2.3 ở Chương 2; dán bảng tham số gộp kèm đoạn thuyết minh ở mục **B.3** vào Mục 4.1.
5. **Xóa hẳn Mục 3.6 (Giao diện Streamlit):** Xóa tiểu mục 3.6 và bỏ toàn bộ ảnh chụp màn hình dashboard/UI (`Hình 3.2, 3.5, 3.6, 3.7–3.12`). Thay Hình Topology và Route bằng 2 hình Matplotlib 300 DPI mới (`hinh_3_2_topology_500_nodes.png`, `hinh_3_3_route_sensor_10.png`).
6. **Mọi hình đều được trích dẫn (reference) trong text và có ít nhất 1 đoạn văn thảo luận:** Dán bộ đoạn thảo luận kèm trích dẫn ở mục **B.4** tương ứng với từng hình từ **Hình 3.2 đến Hình 4.11**.

---

## PHẦN A. DANH MỤC 12 HÌNH MATPLOTLIB 300 DPI CHUẨN ĐỂ CHÈN VÀO WORD

| Hình trong Word | File ảnh (300 DPI) | Trạng thái |
| :--- | :--- | :--- |
| **Hình 3.2** | `docs/figures/hinh_3_2_topology_500_nodes.png` | Mới sinh (thay ảnh chụp Streamlit) |
| **Hình 3.3** | `docs/figures/hinh_3_3_route_sensor_10.png` | Mới sinh (thay ảnh chụp Streamlit) |
| **Hình 4.1** | `docs/figures/hinh_4_1_energy_hole_fixed.png` | Đã đồng bộ $E_0 = 20.0\text{ J}$, 10.000 rounds |
| **Hình 4.2** | `docs/figures/hinh_4_2_network_env_impact.png` | Đã đồng bộ $E_0 = 20.0\text{ J}$, 10.000 rounds |
| **Hình 4.4** | `docs/figures/hinh_4_4_pdr_by_distance.png` | Đã đồng bộ $E_0 = 20.0\text{ J}$, 10.000 rounds |
| **Hình 4.5** | `docs/figures/hinh_4_5_env_5_heatmaps.png` | Đã đồng bộ 5 heatmap IDW (trọng số EPI) |
| **Hình 4.6** | `docs/figures/hinh_4_6_degradation_map_fixed.png` | Đã sửa lỗi biên 10×10, không che chữ |
| **Hình 4.7** | `docs/figures/hinh_4_7_elqi_100_zones_fixed.png` | Đã sửa bảng màu 5 bậc, khớp trọng số EPI |
| **Hình 4.8** | `docs/figures/hinh_4_8_confidence_map_fixed.png` | Đã sửa lỗi biên cứng 80%, đủ 100/100 ô |
| **Hình 4.9** | `docs/figures/hinh_4_9_env_5_timeseries.png` | Chuỗi thời gian 192 giờ (8 ngày) 5 chỉ số |
| **Hình 4.10** | `docs/figures/hinh_4_10_packets_and_hops.png` | Gói sinh ra/nhận & phân bố Hop (10.000 rounds) |
| **Hình 4.11** | `docs/figures/chart_crypto_overhead.png` | Đối chứng thực nghiệm Plaintext vs AES-128-CCM-8 |

---

## PHẦN B. CÁC ĐOẠN VĂN BẢN ĐÃ SOẠN SẴN ĐỂ DÁN VÀO FILE WORD

### B.1. Sửa Mục 1.1 & 1.2 (Đáp ứng Góp ý 1 — Lý do chọn kỹ thuật & hiệu quả)

> **1.1. Đặt vấn đề**
>
> Mạng cảm biến không dây (WSN) ngày càng được ứng dụng rộng rãi trong giám sát chất lượng môi trường đô thị nhờ khả năng thu thập liên tục các thông số như nhiệt độ, độ ẩm, bụi mịn $\text{PM}_{2.5}$, tốc độ gió và chất lượng nước trên diện rộng. Tuy nhiên, đặc thù của các nút cảm biến là dung lượng pin hữu hạn và phải truyền dữ liệu đa chặng về trạm thu trung tâm (Sink). Trong mô hình thu thập tập trung (*Many-to-One*), các nút nằm gần Sink phải chuyển tiếp lưu lượng từ toàn bộ vùng ngoại vi nên cạn pin rất sớm, gây ra hiện tượng **lỗ hổng năng lượng (*Energy Hole*)**, làm đứt gãy mạng và gián đoạn dữ liệu quan trắc dù đa số nút ở xa vẫn còn nhiều năng lượng.
>
> Để khắc phục vấn đề trên, đề tài lựa chọn nghiên cứu và đánh giá giao thức định tuyến **LB-ECMHR (*Load-Balanced Energy-Constrained Minimum-Hop Routing*)** thay vì chỉ sử dụng định tuyến đường ngắn nhất truyền thống (*Minimum-Hop*). Lý do lựa chọn là vì *Minimum-Hop* chỉ tối ưu số bước nhảy mà bỏ qua năng lượng còn lại và tải chuyển tiếp của nút trung gian, dẫn đến khai thác quá mức một số nút trục chính quanh Sink; trong khi đó, *LB-ECMHR* kết hợp ràng buộc ngưỡng năng lượng, theo dõi tải chuyển tiếp theo cửa sổ trượt có trễ kép (*hysteresis*) và cơ chế đi vòng có giới hạn ($\le 1\text{ hop}$) giúp san sẻ tải đều hơn, trì hoãn đáng kể thời điểm nút chết đầu tiên (FND), giảm số nút chết và nâng cao hiệu suất năng lượng toàn mạng (bit/J).
>
> Song song với bài toán năng lượng, dữ liệu quan trắc truyền trên môi trường vô tuyến dễ bị nghe lén hoặc sửa đổi giả mạo, làm sai lệch chỉ số chất lượng môi trường sống (ELQI). Do năng lực tính toán và pin của cảm biến rất hạn chế, đề tài lựa chọn cơ chế mã hóa có xác thực nhẹ **AES-128-CCM-8** theo kiến trúc **đầu-cuối (*End-to-End*)** thay vì các giải pháp mật mã khóa công khai (như RSA/ECC tốn nhiều năng lượng CPU) hay mã hóa từng chặng (*hop-by-hop* gây tiêu hao pin tại mọi relay trung gian). Cách tiếp cận này bảo vệ đồng thời tính bí mật và tính toàn vẹn dữ liệu chỉ với 8 byte thẻ xác thực, 0 byte truyền Nonce trên sóng vô tuyến và triệt tiêu hoàn toàn chi phí tính toán mật mã tại các nút chuyển tiếp trung gian.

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
- Mục 2.5.1: sửa `144 round / Smoothing 0.85` $\to$ **`24 round/ngày (1 round = 1 giờ) và tương quan thời gian AR(1) với ρ = 0,72`**.

---

### B.3. Mục 4.1 mới — Chuyển Bảng 3 từ Mục 2.2.3 sang đầu Chương 4 kèm đoạn thuyết minh (Đáp ứng Góp ý 4)

> **4.1. Môi trường và Tham số thực nghiệm**
>
> Toàn bộ quá trình mô phỏng và đánh giá hiệu năng được cài đặt bằng ngôn ngữ Python 3.11 sử dụng các thư viện khoa học NetworkX, NumPy, Pandas, Cryptography và Matplotlib. Để đảm bảo tính khách quan và khả năng tái lập kết quả giữa các giao thức định tuyến, Bảng 4.1 tổng hợp đầy đủ bộ tham số mạng, mô hình năng lượng vô tuyến, thuật toán LB-ECMHR và lớp bảo mật AES-128-CCM được sử dụng xuyên suốt các kịch bản thực nghiệm.
>
> **Bảng 4.1. Bộ tham số cấu hình hệ thống thực nghiệm**
>
> | Nhóm tham số | Tham số | Giá trị | Ý nghĩa / Cơ sở lựa chọn |
> | :--- | :--- | :---: | :--- |
> | **Mạng & Topology** | Vùng triển khai | $2000 \times 2000\text{ m}$ | Mô phỏng quy mô khu vực đô thị $4\text{ km}^2$ |
> | | Số lượng nút | 500 Sensor + 1 Sink $(1000, 1000)$ | 5 loại cảm biến, 100 nút/loại; Seed cố định = 42 |
> | | Bán kính truyền ($R$) | $250\text{ m}$ | Đảm bảo 100% liên thông đa chặng (bậc TB 21,62) |
> | | Dung lượng pin ($E_0$) | $20.0\text{ J}$ | Đủ quan sát vòng đời dài hạn tới 10.000 rounds |
> | | Kích thước gói tin | $64\text{ bytes}$ ($512\text{ bits}$) | Gói telemetry chuẩn WSN (phù hợp MTU IEEE 802.15.4) |
> | | Thời gian mô phỏng | 1 round = 1 giờ (`max_rounds = 10000`) | 24 rounds/ngày, 168 rounds/tuần |
> | **Mô hình Heinzelman** | $E_{elec}$ | $50\text{ nJ/bit}$ | Năng lượng mạch điện tử thu/phát (Heinzelman, 2000) |
> | | $\epsilon_{fs}$ / $\epsilon_{mp}$ | $10\text{ pJ/bit/m}^2$ / $0.0013\text{ pJ/bit/m}^4$ | Hệ số khuếch đại free-space và multipath ($d_0 \approx 87.7\text{ m}$) |
> | | Năng lượng nền ($E_{basal}$) | $0.0\text{ J/round}$ | Giả định chuẩn First-Order Radio Model (bỏ qua dòng ngủ) |
> | **Định tuyến LB-ECMHR** | Ngưỡng bảo vệ ($\alpha$) | $0.20$ ($E_{th} = 4.0\text{ J}$) | Bảo vệ 20% pin dự phòng của relay ở Giai đoạn 1 |
> | | Dự phòng mềm ($\alpha_{soft}$) | $0.02$ ($E_{th,soft} = 0.4\text{ J}$) | Mở khóa có điều kiện khi Giai đoạn 1 không còn đường |
> | | Cửa sổ tải / Hysteresis | $W = 24$, $\beta = 2.0$, $\gamma = 1.2$ | Theo dõi tải theo ngày (24h), chống dao động tuyến |
> | | Giới hạn đi vòng ($\Delta H$) | $1\text{ hop}$ | Cân bằng giữa tránh điểm nóng và kiểm soát độ trễ |
> | **Mã hóa & ELQI** | Thuật toán mật mã | AES-128-CCM (Tag 8B, AAD 12B) | Xác thực đầu-cuối, Nonce 13B tái tạo 0-byte overhead |
> | | Trọng số ELQI (từ EPI) | T: 44.4%, PM2.5: 25.2%, Nước: 13.3%, Gió: 9.0%, Ẩm: 8.1% | Chuẩn hóa trực tiếp từ khung EPI (Bảng 6) |
>
> **Thuyết minh lựa chọn tham số:** Bộ tham số mạch vô tuyến ($E_{elec}, \epsilon_{fs}, \epsilon_{mp}$) được giữ nguyên theo mô hình tham chiếu kinh điển của Heinzelman (2000) nhằm cho phép đối chiếu trực tiếp với các nghiên cứu WSN khác. Với khu vực $2000 \times 2000\text{ m}$, việc chọn 500 nút và bán kính truyền $R = 250\text{ m}$ tạo ra đồ thị liên thông hoàn toàn (5.419 cạnh, bậc trung bình 21,62 và 26 nút nằm trong vành đai 1-hop quanh Sink), đủ dày để tồn tại nhiều tuyến đường thay thế cho cơ chế đi vòng $\Delta H = 1$ của LB-ECMHR. Dung lượng pin $E_0 = 20.0\text{ J}$ cùng giả định $E_{basal} = 0.0\text{ J}$ tập trung cô lập hoàn toàn ảnh hưởng của tiêu hao truyền dẫn vô tuyến và hiện tượng *Energy Hole* trong khung quan sát chuẩn 10.000 rounds.

---

### B.4. Các đoạn trích dẫn và thảo luận chi tiết cho từng hình (Đáp ứng Góp ý 6)

#### Hình 3.2 (`hinh_3_2_topology_500_nodes.png`)
> **Trích dẫn & Thảo luận:** Như thể hiện trong **Hình 3.2**, 500 nút cảm biến được phân bố ngẫu nhiên đồng nhất trên khu vực $2000 \times 2000\text{ m}$ với trạm thu Sink đặt tại tâm $(1000, 1000)$. Với bán kính truyền vô tuyến $R = 250\text{ m}$, mạng hình thành 5.419 liên kết truyền thông, đạt tỷ lệ kết nối vật lý $100\%$ ($500/500$ nút, không có nút cô lập) và bậc trung bình đạt $21.62$ láng giềng/nút. Đáng chú ý, chỉ có đúng **26 nút cảm biến** (đánh dấu màu xanh dương trong vòng tròn nét đứt) nằm trong phạm vi truyền trực tiếp 1-hop tới Sink; toàn bộ lưu lượng đa chặng từ 474 nút còn lại đều phải đi qua vành đai 26 nút này, tạo nên vùng cổ chai năng lượng đặc trưng cần được cân bằng tải.

#### Hình 3.3 (`hinh_3_3_route_sensor_10.png`)
> **Trích dẫn & Thảo luận:** **Hình 3.3** minh họa một tuyến truyền tin cụ thể được thuật toán LB-ECMHR thiết lập từ nút nguồn ở góc Đông Nam (**Sensor 10**) về trạm thu trung tâm theo chuỗi **`10 → 66 → 281 → 252 → 472 → SINK`**. Tuyến đường gồm **5 bước nhảy (hops)** với tổng khoảng cách truyền vật lý là **1.029,3 m**, trong đó nút `472` đóng vai trò cầu nối 1-hop cuối cùng đưa dữ liệu vào Sink. Khi một trong các nút trung gian trên tuyến (như `472` hoặc `252`) tích lũy tải chuyển tiếp vượt ngưỡng quá tải $\beta = 2.0$ hoặc tụt xuống dưới ngưỡng năng lượng bảo vệ $\alpha = 0.20$, LB-ECMHR sẽ tự động chuyển hướng gói tin của Sensor 10 sang các relay lân cận khỏe hơn với mức tăng độ dài tối đa 1 hop.

#### Hình 4.1 (`hinh_4_1_energy_hole_fixed.png`)
> **Trích dẫn & Thảo luận:** **Hình 4.1** phân tích phân bố năng lượng còn lại của toàn bộ 500 nút theo khoảng cách tới Sink tại mốc nút chết đầu tiên (FND) và thời điểm kết thúc chu kỳ 10.000 rounds. Ở mốc FND (đồ thị trái), `Minimum-Hop` xuất hiện nút chết đầu tiên ngay tại **Round 102** do lưu lượng toàn mạng bị dồn cục bộ vào một vài relay cố định trong vùng cận Sink ($d < 250\text{ m}$), trong khi phần lớn nút ở xa vẫn còn xấp xỉ $20\text{ J}$. Ngược lại, nhờ cơ chế theo dõi tải động và xoay vòng đường truyền, `LB-ECMHR` trì hoãn được mốc FND tới tận **Round 1.215** (tăng **gấp 11,9 lần** so với `Minimum-Hop`), đồng thời làm phẳng đường cong tiêu hao năng lượng ở các khoảng cách từ $250\text{ m}$ đến $1.400\text{ m}$. Đến cuối chu kỳ 10.000 rounds (đồ thị giữa và phải), số nút chết của `LB-ECMHR` chỉ là **45 nút (9,0%)**, giảm **54,1%** so với **98 nút chết (19,6%)** của `Minimum-Hop`.

#### Hình 4.2 (`hinh_4_2_network_env_impact.png`)
> **Trích dẫn & Thảo luận:** **Hình 4.2** đánh giá tác động trực tiếp của hai giao thức định tuyến tới chất lượng thu thập dữ liệu môi trường trên cả 5 loại cảm biến và 4 dải khoảng cách địa lý. Ở Đồ thị (A), xuyên suốt 10.000 rounds, `LB-ECMHR` chuyển thành công tổng cộng **689.367 mẫu đo môi trường**, cao hơn **+29.593 mẫu (+4,5%)** so với `Minimum-Hop` (659.774 mẫu) và phân bổ đồng đều hơn trên các nhóm cảm biến. Đồ thị (B) và (C) cho thấy rõ quy luật suy giảm theo cự ly: trong khi các nút cận Sink ($< 300\text{ m}$) vẫn giữ được tỷ lệ nhận tin rất cao ($\sim 90\% - 93.5\%$) nhờ truyền trực tiếp 1-hop, các vùng ngoại vi ($> 600\text{ m}$) chịu ảnh hưởng nặng nề ngay khi vành đai relay quanh Sink suy kiệt năng lượng. Điều này khẳng định vai trò sống còn của việc bảo vệ vành đai 1-hop để duy trì tính liên tục cho dữ liệu quan trắc môi trường diện rộng.

#### Hình 4.4 (`hinh_4_4_pdr_by_distance.png`)
> **Trích dẫn & Thảo luận:** **Hình 4.4** so sánh chi tiết tỷ lệ phân phát gói tin thành công (PDR) theo 4 vùng cự ly địa lý trước và sau mốc FND. Trong giai đoạn trước FND (đường màu xanh lục), cả hai giao thức đều đạt **PDR = 100%** trên toàn bộ khu vực từ cận Sink đến vùng biên ($> 1000\text{ m}$), nhưng `LB-ECMHR` duy trì trạng thái hoàn hảo này dài gấp gần 12 lần (`1.215 rounds` so với `102 rounds` của `Minimum-Hop`). Sau mốc FND, do toàn bộ vành đai cận Sink của `LB-ECMHR` đã được san tải đồng đều nên chúng đồng loạt tiến sát ngưỡng cạn pin cùng thời điểm, dẫn đến PDR ở các vùng xa ($> 300\text{ m}$) giảm nhanh sau vòng 1.215, trái ngược với `Minimum-Hop` vốn mất kết nối cục bộ lác đác ngay từ vòng 102.

#### Hình 4.5 (`hinh_4_5_env_5_heatmaps.png`)
> **Trích dẫn & Thảo luận:** **Hình 4.5** trình bày 5 bản đồ nhiệt nội suy không gian IDW ($p = 2$, lưới $70 \times 70$) được tái tạo tại Sink ở Round 192 từ các mẫu đo đã giải mã thành công. Các bản đồ phản ánh sắc nét cấu trúc không gian của môi trường đô thị: nhiệt độ dao động từ $26.86^\circ\text{C}$ đến $32.39^\circ\text{C}$ (tập trung đảo nhiệt ở khu vực Đông Nam), độ ẩm nghịch biến trong khoảng $62.78\% - 82.23\%$, nồng độ bụi mịn $\text{PM}_{2.5}$ đạt đỉnh cục bộ $73.84\,\mu\text{g/m}^3$ tại khu công nghiệp Đông Bắc $(1560, 1360)$, tốc độ gió biến thiên từ $1.17$ đến $3.60\text{ m/s}$, và chất lượng nguồn nước giảm mạnh xuống $23.11$ điểm tại các điểm xả thải phía Bắc. Kết quả cho thấy phương pháp nội suy IDW tái hiện chính xác các điểm nóng ô nhiễm từ mạng cảm biến phân bố ngẫu nhiên.

#### Hình 4.6, 4.7, 4.8 (`hinh_4_6_degradation_map_fixed.png`, `hinh_4_7_elqi_100_zones_fixed.png`, `hinh_4_8_confidence_map_fixed.png`)
> **Trích dẫn & Thảo luận Hình 4.7 (Bản đồ ELQI 100 phân khu):** Dựa trên bộ trọng số chuẩn hóa từ EPI (Bảng 6), **Hình 4.7** tổng hợp 5 chỉ số thành điểm chất lượng sống ELQI cho toàn bộ 100 phân khu (`Z001`–`Z100`, mỗi ô $200 \times 200\text{ m}$). Tại Round 192, điểm ELQI toàn vùng dao động từ **$76.7$ đến $94.2$ điểm** (trung bình **$87.8$ điểm**), gồm **95 phân khu đạt mức Rất tốt ($\ge 80$)** và **5 phân khu mức Tốt ($65 - 79.9$)** tập trung tại góc Đông Bắc nơi chịu ảnh hưởng đồng thời của bụi mịn $\text{PM}_{2.5}$ khu công nghiệp và nguồn nước ô nhiễm.
>
> **Trích dẫn & Thảo luận Hình 4.6 (Bản đồ xu hướng suy giảm) & Hình 4.8 (Bản đồ độ tin cậy):** Đối chiếu lịch sử cách 7 ngày (168 rounds) tại **Hình 4.6**, giá trị $\Delta\text{ELQI}$ trên 100 phân khu phản ánh sát biến động chu kỳ tuần của môi trường, giúp nhận diện sớm các khu vực có xu hướng giảm điểm chất lượng sống. Song song đó, **Hình 4.8** thể hiện độ tin cậy dữ liệu nội suy đạt mức rất cao từ **$79\%$ đến $94\%$** trên toàn bộ 100 phân khu (vượt xa ngưỡng cảnh báo thiếu dữ liệu $45\%$), chứng minh khi mạng duy trì được độ phủ định tuyến đầy đủ, các kết luận về ELQI có độ tin cậy thống kê vững chắc.

#### Hình 4.9 (`hinh_4_9_env_5_timeseries.png`)
> **Trích dẫn & Thảo luận:** **Hình 4.9** biểu diễn chuỗi thời gian của 5 thông số môi trường thu nhận tại Sink trong 192 giờ liên tục (8 ngày mô phỏng) kèm dải phân vị P10–P90 toàn mạng. Các đường trung bình thể hiện rõ quy luật vật lý: nhiệt độ và độ ẩm dao động ngược pha chặt chẽ theo chu kỳ ngày-đêm 24 giờ; bụi mịn $\text{PM}_{2.5}$ xuất hiện các đỉnh ngắn hạn vào giờ cao điểm giao thông (08:00 và 18:00) kết hợp đợt ô nhiễm kéo dài vào giữa tuần; đồng thời hệ số tự hồi quy $\text{AR}(1)$ ($\rho = 0.72$) giúp đường biến thiên mượt mà, loại bỏ hiện tượng nhảy giá trị phi thực tế giữa các giờ liên tiếp.

#### Hình 4.10 (`hinh_4_10_packets_and_hops.png`)
> **Trích dẫn & Thảo luận:** **Hình 4.10** đối chiếu số lượng gói tin sinh ra, số gói tin giao thành công theo từng round (Đồ thị A) và phân bố số bước nhảy của các tuyến hợp lệ (Đồ thị B) trong 10.000 rounds. Ở Đồ thị (A), `LB-ECMHR` duy trì vùng lưu lượng ổn định ở mức tối đa (500 gói/round) lâu hơn đáng kể trước khi suy giảm, mang lại tổng số gói tin giao thành công đạt **689.367 gói** (cao hơn **+4,5%** so với 659.774 gói của `Minimum-Hop`) với tổng năng lượng tiêu thụ thấp hơn (`3.813,61 J` so với `3.905,72 J`), qua đó nâng hiệu suất năng lượng lên **92.551,7 bit/J** (**+7,0%**). Ở Đồ thị (B), phân bố số hop tập trung chủ yếu từ 1 đến 6 hop với giá trị trung bình lần lượt là **4,23 hop** (`LB-ECMHR`) và **4,35 hop** (`Minimum-Hop`), xác nhận cơ chế giới hạn đi vòng $\Delta H = 1$ kiểm soát tốt độ dài đường đi mà không gây phình độ trễ.

#### Hình 4.11 (`chart_crypto_overhead.png`) — Thực nghiệm Mã hóa AES-128-CCM-8
> **Trích dẫn & Thảo luận:** Để đánh giá chi phí thực tế của lớp bảo mật nhẹ, **Hình 4.11** so sánh kích thước khung tin (Đồ thị a) và kết quả chạy đối chứng 50 rounds (25.000 gói tin) giữa chế độ không mã hóa (*Plaintext*, 64 B) và bật mã hóa *AES-128-CCM-8* (72 B) trên cùng mạng 500 nút định tuyến `LB-ECMHR` (Đồ thị b). Kết quả cho thấy việc gắn thẻ xác thực 8 byte cùng 12 byte AAD và Nonce 13 byte tái tạo 0-byte overhead làm tăng năng lượng vô tuyến thêm **+12,5%** (từ $150.19\text{ J}$ lên $168.96\text{ J}$) và tăng độ trễ đầu-cuối thêm **+1,04 ms** (từ $12.22\text{ ms}$ lên $13.26\text{ ms}$), hoàn toàn khớp với tính toán lý thuyết ở tốc độ vật lý $250\text{ kbps}$. Trong khi đó, tỷ lệ giao gói **PDR giữ nguyên 100%** (0 lỗi xác thực) và tổng năng lượng CPU cho tác vụ mật mã trên toàn bộ 25.000 gói chỉ tốn **$0.36\text{ mJ}$** (tốc độ xử lý $\sim 50.000$ gói/giây), khẳng định tính khả thi cao cho các nút cảm biến tài nguyên hạn chế.

---

### B.5. Bảng 9 cập nhật theo số liệu thực nghiệm 10.000 rounds mới nhất (`outputs/way1_report_metrics.json`)

| Chỉ số hiệu năng (10.000 rounds, $E_0 = 20.0\text{ J}$, $R = 250\text{ m}$, 64 B) | Minimum-Hop | LB-ECMHR | Chênh lệch (LB-ECMHR vs MH) |
| :--- | :---: | :---: | :---: |
| **Vòng có nút chết đầu tiên (FND)** | 102 | **1.215** | **+1.113 rounds (gấp 11,9×)** |
| **Số nút chết sau 10.000 rounds** | 98 (19,6%) | **45 (9,0%)** | **-53 nút (-54,1%)** |
| **Tổng gói tin giao thành công về Sink** | 659.774 | **689.367** | **+29.593 gói (+4,5%)** |
| **Tổng năng lượng tiêu thụ toàn mạng (J)** | 3.905,72 J | **3.813,61 J** | **-92,11 J (-2,4%)** |
| **Hiệu suất năng lượng (bit/J)** | 86.489,7 | **92.551,7** | **+6.062,0 bit/J (+7,0%)** |
| **Số chặng (Hop) trung bình** | 4,35 | **4,23** | **-0,12 hops (-2,8%)** |
