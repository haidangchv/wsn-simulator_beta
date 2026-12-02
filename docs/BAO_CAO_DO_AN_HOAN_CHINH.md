TỔNG LIÊN ĐOÀN LAO ĐỘNG VIỆT NAM  
TRƯỜNG ĐẠI HỌC TÔN ĐỨC THẮNG  
KHOA CÔNG NGHỆ THÔNG TIN  

NGUYỄN HẢI ĐĂNG - 52300186  
TIÊU THẾ BẢO - 52300180  

**THIẾT KẾ VÀ MÔ PHỎNG MẠNG CẢM BIẾN KHÔNG DÂY TIẾT KIỆM NĂNG LƯỢNG PHỤC VỤ GIÁM SÁT CHẤT LƯỢNG MÔI TRƯỜNG**

DỰ ÁN CÔNG NGHỆ THÔNG TIN  
MẠNG MÁY TÍNH VÀ TRUYỀN THÔNG DỮ LIỆU  

Người hướng dẫn: **TS. Trần Thanh Nam**  

THÀNH PHỐ HỒ CHÍ MINH, NĂM 2026

---

## LỜI CẢM ƠN

Lời đầu tiên, chúng em xin chân thành cảm ơn và bày tỏ lòng biết ơn đến Khoa Công nghệ Thông tin, Trường Đại học Tôn Đức Thắng, cùng quý thầy cô đã truyền dạy những kiến thức chuyên môn quý báu làm nền tảng để chúng em thực hiện đề tài này.

Chúng em xin đặc biệt trân trọng cảm ơn **TS. Trần Thanh Nam**, người đã tận tình hướng dẫn, góp ý sâu sắc về phương pháp nghiên cứu khoa học, cấu trúc trình bày học thuật cũng như cách phân tích và thảo luận kết quả thực nghiệm một cách khách quan, trung thực. Những nhận xét chi tiết của thầy đã giúp chúng em chuẩn hóa mô hình năng lượng nền, làm rõ đóng góp thực chất của cơ chế cân bằng tải và hoàn thiện toàn bộ hệ thống thực nghiệm.

Kính chúc quý thầy cô luôn dồi dào sức khỏe và tiếp tục đạt được nhiều thành công trong công tác giảng dạy và nghiên cứu khoa học.

*TP. Hồ Chí Minh, tháng ... năm 2026*  
**Tác giả**  
*(Ký tên và ghi rõ họ tên)*

| Nguyễn Hải Đăng | Tiêu Thế Bảo |
| :---: | :---: |

---

## LỜI CAM ĐOAN

**CÔNG TRÌNH ĐƯỢC HOÀN THÀNH TẠI TRƯỜNG ĐẠI HỌC TÔN ĐỨC THẮNG**

Chúng tôi xin cam đoan đây là công trình nghiên cứu của riêng chúng tôi dưới sự hướng dẫn khoa học của **TS. Trần Thanh Nam**. Toàn bộ mã nguồn mô phỏng, bộ kiểm thử tự động, dữ liệu đầu ra thô và các bảng biểu trong báo cáo này là trung thực và có thể tái lập hoàn toàn từ mã nguồn dự án. Những công thức và khái niệm tham khảo từ các công trình trước đó đều được trích dẫn nguồn gốc rõ ràng trong phần Tài liệu tham khảo.

*TP. Hồ Chí Minh, tháng ... năm 2026*  
**Tác giả**  
*(Ký tên và ghi rõ họ tên)*

| Nguyễn Hải Đăng | Tiêu Thế Bảo |
| :---: | :---: |

---

## TÓM TẮT

Đề tài xây dựng và đánh giá một hệ thống mô phỏng mạng cảm biến không dây (WSN) quy mô **500 nút cảm biến** phân bố ngẫu nhiên trên vùng quan trắc $2.000 \times 2.000\text{ m}$ cùng một trạm thu trung tâm (Sink) cố định tại tâm $(1000, 1000)$, bán kính truyền $R = 250\text{ m}$, pin khởi tạo $E_0 = 20,0\text{ J/nút}$ (tổng ngân sách toàn mạng $10.000\text{ J}$) và quy ước $1\text{ round} = 1\text{ giờ}$. Khác với giả định lý tưởng bỏ qua tiêu hao khi rỗi, mô hình chính thức trong nghiên cứu này tích hợp thêm **năng lượng nền (*basal energy*) $E_{basal} = 0,002\text{ J/nút/round}$** cho mọi nút còn sống nhằm phản ánh tiêu hao cảm biến, vi điều khiển ngủ/thức và duy trì định kỳ, qua đó giới hạn trần tuổi thọ tự nhiên của mạng trong khoảng $\le 10.000\text{ rounds}$ và cho phép quan sát đầy đủ cả bốn cột mốc tuổi thọ **FND, HND, TND và LND**.

Trọng tâm nghiên cứu thứ nhất là đánh giá định lượng giao thức định tuyến **LB-ECMHR (*Load-Balanced Energy-Constrained Minimum-Hop Routing*)** so với thuật toán cơ sở **Minimum-Hop (BFS)** và biến thể đối chứng **EC-only** (tắt cơ chế cân bằng tải, giữ nguyên chính sách năng lượng). Kết quả thực nghiệm toàn vòng đời trên cấu hình chuẩn (`Seed 42`) cho thấy **LB-ECMHR** trì hoãn thời điểm nút chết đầu tiên (**FND**) từ **Round 101** lên **Round 1.026** (**gấp $10,16\times$**), giảm đỉnh tải chuyển tiếp trên vành đai 1-hop quanh Sink (**Peak Relay Load**) từ **$93.778$ gói** xuống **$44.633$ gói** (**-$52,4\%$**), đồng thời hạ hệ số biến thiên tải trên tập cố định 26 nút 1-hop ($CV_{1\text{-hop}}$) tại Round 2.000 từ **$0,9506$** xuống **$0,5719$** (**-$39,8\%$**). Trong giai đoạn mạng hoạt động tích cực (1.000 round đầu), LB-ECMHR giữ nguyên **$500/500$ nút sống** và giao thành công **$500.000/500.000$ gói** (**PDR = $100\%$**), vượt trội so với Minimum-Hop (chỉ còn $423$ nút sống, $475.923$ gói). Tính trên toàn vòng đời đến **LND**, LB-ECMHR giao nhiều hơn **+$7.128$ gói** ($589.784$ vs $582.656$), đạt hiệu suất **$30.196,9\text{ bit/J}$** (so với $29.832,0\text{ bit/J}$), trong khi các mốc muộn **HND** ($8.231$ vs $8.132$) và **LND** ($9.926$ vs $9.872$) hội tụ gần nhau do phần lớn nút vùng ngoài sau khi mất kết nối 1-hop đều tiêu hao đồng đều theo mức nền $0,002\text{ J/round}$.

Trọng tâm nghiên cứu thứ hai là tích hợp và định lượng chi phí cơ chế bảo mật nhẹ đầu-cuối **AES-128-CCM-8** (thẻ xác thực 8 bytes, AAD 12 bytes, Nonce 13 bytes tái tạo tất định 0-byte overhead). Thực nghiệm 50 rounds ($25.000$ gói tin) có năng lượng nền $0,002\text{ J/round}$ cho thấy AES-128-CCM-8 giữ nguyên **PDR = $100,00\%$** ($0$ lỗi xác thực), làm tăng năng lượng vô tuyến **+$12,50\%$** ($169,19\text{ J}$ vs $150,39\text{ J}$ do tải trọng truyền sóng tăng từ $64\text{ B}$ lên $72\text{ B}$), tăng tổng năng lượng hệ thống **+$9,38\%$** ($219,19\text{ J}$ vs $200,39\text{ J}$), tăng độ trễ đầu-cuối **+$8,89\%$** (+$1,086\text{ ms}$) và chỉ tiêu tốn **$0,3600\text{ mJ}$** năng lượng CPU mật mã ($\sim 0,00016\%$ tổng năng lượng).

Ở lớp ứng dụng, dữ liệu đo từ 5 loại cảm biến được chuẩn hóa thông qua chuỗi xử lý **IDW ($p=2$, lưới $70 \times 70$)** kết hợp **Chỉ số Chất lượng Môi trường Sống ELQI** (trọng số EPI, 100 phân khu quản lý `Z001–Z100`), theo dõi suy giảm tuần $\Delta\text{ELQI}$ và độ tin cậy nội suy $C(z,t)$. Kết quả tích hợp `LB-ECMHR + AES-128-CCM-8` trên cấu hình chính thức $E_{basal} = 0,002\text{ J/round}$ cho thấy toàn bộ $100/100$ phân khu đạt độ tin cậy cao $79,2\% - 94,2\%$ trong suốt $192$ giờ quan trắc, điểm ELQI trung bình $87,81$ điểm ($95$ khu Rất tốt, $5$ khu Tốt tại vùng công nghiệp Đông Bắc), và duy trì thu thập hợp lệ $504.769$ gói tin qua 2.500 rounds (+$4,26\%$ so với `Minimum-Hop + AES`).

---

## MỤC LỤC

- **CHƯƠNG 1. MỞ ĐẦU VÀ TỔNG QUAN ĐỀ TÀI**
  - 1.1. Đặt vấn đề và lý do lựa chọn kỹ thuật
  - 1.2. Mục tiêu đề tài
  - 1.3. Phạm vi và giả định nghiên cứu
- **CHƯƠNG 2. CƠ SỞ LÝ THUYẾT**
  - 2.1. Mạng cảm biến không dây và hiện tượng Energy Hole
  - 2.2. Mô hình năng lượng bậc nhất và năng lượng nền
  - 2.3. Định tuyến đa chặng: Minimum-Hop (BFS) và LB-ECMHR
  - 2.4. Bảo mật gói tin nhẹ AES-128-CCM-8 và bộ chỉ số đánh giá hiệu năng
  - 2.5. Dữ liệu môi trường và nội suy không gian
    - 2.5.1. Sinh dữ liệu môi trường tổng hợp không gian – thời gian
    - 2.5.2. Thuật toán nội suy IDW (*Inverse Distance Weighting*)
    - 2.5.3. Bản đồ nhiệt (*Heatmap*) và cơ chế lọc dữ liệu tươi
  - 2.6. Chỉ số Chất lượng Môi trường Sống (ELQI)
    - 2.6.1. Chuẩn hóa chỉ số thành phần
    - 2.6.2. Công thức tổng hợp ELQI và trọng số EPI
    - 2.6.3. Phân loại chất lượng sống theo ELQI
    - 2.6.4. Phân vùng quản lý, độ tin cậy dữ liệu và đánh giá suy giảm
- **CHƯƠNG 3. PHƯƠNG PHÁP NGHIÊN CỨU VÀ THIẾT KẾ MÔ HÌNH**
  - 3.1. Kiến trúc mô phỏng tổng thể và mô hình Topology 500 nút
  - 3.2. Thiết kế thuật toán định tuyến LB-ECMHR và biến thể đối chứng EC-only
  - 3.3. Thiết kế cơ chế mã hóa có xác thực đầu-cuối AES-128-CCM-8
  - 3.4. Quy trình xử lý dữ liệu môi trường (*Environment Pipeline*)
    - 3.4.1. Luồng xử lý 8 bước từ đo lường đến phân tích ELQI
    - 3.4.2. Mô hình hóa kịch bản biến thiên môi trường theo chu kỳ và tính độc lập RNG
- **CHƯƠNG 4. THIẾT LẬP THỰC NGHIỆM, KẾT QUẢ VÀ THẢO LUẬN**
  - 4.1. Bộ tham số hệ thống thực nghiệm và thuyết minh lựa chọn
  - 4.2. Kế hoạch thực nghiệm, kiểm thử phần mềm và kiểm chứng ban đầu
  - 4.3. Kết quả đối chứng chính: Minimum-Hop vs LB-ECMHR (Seed 42 toàn vòng đời & đa seed)
  - 4.4. Phân tích chuyên sâu Energy Hole, bóc tách EC-only và cân bằng tải chuyển tiếp
  - 4.5. Đánh giá chi phí thực nghiệm của cơ chế mã hóa AES-128-CCM-8
  - 4.6. Đánh giá chất lượng thu thập dữ liệu môi trường, nội suy IDW và chỉ số ELQI
    - 4.6.1. Ảnh hưởng của giao thức định tuyến đến sản lượng mẫu theo loại cảm biến và vùng khoảng cách
    - 4.6.2. Tác động kép của định tuyến và AES-128-CCM-8 đến chỉ số ELQI và độ phủ quan trắc
    - 4.6.3. Kết quả nội suy không gian IDW 5 thông số môi trường và chuỗi thời gian 8 ngày tại Sink
    - 4.6.4. Bản đồ ELQI 100 phân khu, xu hướng suy giảm tuần $\Delta\text{ELQI}$ và độ tin cậy dữ liệu
- **CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN**
  - 5.1. Kết luận khoa học
  - 5.2. Hạn chế của nghiên cứu và hướng phát triển tiếp theo
- **TÀI LIỆU THAM KHẢO**

---

## DANH MỤC HÌNH VẼ

- **Hình 2.1.** Lưu đồ thuật toán tìm đường ngắn nhất Minimum-Hop (BFS).
- **Hình 3.1.** Mô hình Topology mạng WSN 500 nút trên khu vực $2000 \times 2000\text{ m}$ ($R = 250\text{ m}$, Seed 42).
- **Hình 3.2.** Minh họa tuyến định tuyến đa chặng LB-ECMHR từ Sensor 10 về Sink.
- **Hình 3.3.** Minh họa cơ chế tránh nút quá tải và đi vòng có giới hạn ($\Delta H = 1\text{ hop}$) trong LB-ECMHR.
- **Hình 3.4.** Luồng xử lý dữ liệu môi trường 8 bước từ đo lường tại cảm biến đến phân tích ELQI tại Sink.
- **Hình 4.1.** Tuổi thọ mạng WSN theo round (Alive Nodes và các mốc FND, HND, LND, Seed 42).
- **Hình 4.2.** Diễn biến ngân sách năng lượng toàn mạng và phân rã Radio Energy vs Basal Energy (Seed 42).
- **Hình 4.3.** Khả năng kết nối chức năng (Functional Connectivity, Func50) và kết nối vật lý (Seed 42).
- **Hình 4.4.** Hiệu năng truyền dữ liệu theo thời gian: PDR theo cửa sổ 50 round và Goodput (Seed 42).
- **Hình 4.5.** Tổng lượng dữ liệu hữu ích về Sink lũy kế và tỷ lệ đáp ứng lịch quan trắc (Seed 42).
- **Hình 4.6.** Phân tích Energy Hole: Năng lượng còn lại theo khoảng cách tới Sink tại cùng số round và các cột mốc (Seed 42).
- **Hình 4.7.** Phân tích cân bằng tải chuyển tiếp: Phân bố tải vùng 1-hop, Peak Relay Load và Relay Load CV giữa Minimum-Hop, EC-only và LB-ECMHR (Seed 42).
- **Hình 4.8.** Đánh giá chi phí thực nghiệm của AES-128-CCM-8 so với Plaintext (50 rounds, có $E_{basal} = 0,002\text{ J/round}$).
- **Hình 4.9.** Ảnh hưởng của định tuyến đến thu thập dữ liệu môi trường theo 5 loại cảm biến và 4 vùng khoảng cách địa lý ($E_{basal} = 0,002\text{ J/round}$).
- **Hình 4.10.** Tác động của định tuyến và AES-128-CCM-8 đến chỉ số ELQI và tỷ lệ phân khu đạt chuẩn tin cậy qua 2.500 rounds.
- **Hình 4.11.** Bản đồ nhiệt nội suy không gian IDW 5 thông số môi trường tại Sink (Round 192, cấu hình $0,002\text{ J/round}$).
- **Hình 4.12.** Chuỗi thời gian 5 chỉ số môi trường thu nhận tại Sink trong 192 giờ liên tục (kèm dải phân vị P10–P90).
- **Hình 4.13.** Bản đồ Chỉ số Chất lượng Sống ELQI trên 100 phân khu quan trắc ($10 \times 10$ Zones, trọng số EPI) tại Round 192.
- **Hình 4.14.** Bản đồ xu hướng suy giảm chất lượng môi trường $\Delta\text{ELQI}$ so với 7 ngày trước ($10 \times 10$ Zones).
- **Hình 4.15.** Bản đồ mức độ tin cậy dữ liệu nội suy (Confidence Map $10 \times 10$ Zones) tại Round 192.

---

## DANH MỤC BẢNG BIỂU

- **Bảng 2.1.** Định nghĩa các trạng thái năng lượng của nút cảm biến.
- **Bảng 2.2.** Các chỉ số đánh giá hiệu năng hệ thống mạng WSN.
- **Bảng 2.3.** Phân bổ 5 nhóm cảm biến, miền giá trị vật lý và sai số đo lường chuẩn.
- **Bảng 2.4.** Bảng quy đổi tỷ lệ trọng số chuẩn hóa từ khung EPI cho 5 loại cảm biến.
- **Bảng 2.5.** Thang phân loại mức độ chất lượng môi trường sống theo điểm ELQI.
- **Bảng 4.1.** Bộ tham số cấu hình hệ thống thực nghiệm (`config.yaml`).
- **Bảng 4.2.** Kết quả đối chứng chính giữa Minimum-Hop và LB-ECMHR (Seed 42: toàn vòng đời và các lát cắt Round 1.000, Round 2.000).
- **Bảng 4.3.** Kiểm chứng ổn định trên 3 random seeds (Seeds 42, 101, 2024 tại mốc 2.000 rounds).
- **Bảng 4.4.** Thí nghiệm bóc tách đóng góp cân bằng tải: Minimum-Hop vs EC-only vs LB-ECMHR (Seed 42, 2.000 rounds).
- **Bảng 4.5.** Kết quả đối chứng chi phí bảo mật giữa Plaintext và AES-128-CCM-8 (Seed 42, LB-ECMHR, 50 rounds).
- **Bảng 4.6.** Tổng hợp tác động của định tuyến và AES-128-CCM-8 đến chất lượng quan trắc ELQI qua 2.500 rounds ($E_{basal} = 0,002\text{ J/round}$).

---

## DANH MỤC CÁC CHỮ VIẾT TẮT

| Chữ viết tắt | Tên đầy đủ / Diễn giải |
| :--- | :--- |
| **AAD** | Additional Authenticated Data (Dữ liệu liên kết được xác thực toàn vẹn) |
| **AES-CCM** | Advanced Encryption Standard – Counter with CBC-MAC |
| **AR(1)** | Autoregressive Model of Order 1 (Mô hình tự hồi quy bậc nhất) |
| **BFS** | Breadth-First Search (Tìm kiếm theo chiều rộng) |
| **CV** | Coefficient of Variation (Hệ số biến thiên = Độ lệch chuẩn / Trung bình) |
| **E2E Delay** | End-to-End Delay (Độ trễ đầu-cuối) |
| **EC-only** | Energy-Constrained Only (Biến thể chỉ giữ ràng buộc & tie-break năng lượng, tắt cân bằng tải) |
| **ELQI / EPI** | Environmental Living Quality Index / Environmental Performance Index |
| **FND / HND / TND / LND** | First / Half (50%) / Three-Quarters (75%) / Last (100%) Node Dead |
| **Func50** | Thời điểm số nút còn kết nối định tuyến giảm xuống dưới $50\%$ tổng số nút mạng |
| **IDW** | Inverse Distance Weighting (Nội suy nghịch đảo bình phương khoảng cách) |
| **LB-ECMHR** | Load-Balanced Energy-Constrained Minimum-Hop Routing |
| **PDR** | Packet Delivery Ratio (Tỷ lệ phân phát gói tin thành công) |
| **WSN** | Wireless Sensor Network (Mạng cảm biến không dây) |

---

# CHƯƠNG 1. MỞ ĐẦU VÀ TỔNG QUAN ĐỀ TÀI

## 1.1. Đặt vấn đề và lý do lựa chọn kỹ thuật

Mạng cảm biến không dây (WSN – *Wireless Sensor Network*) đóng vai trò hạ tầng cốt lõi trong các hệ thống giám sát môi trường đô thị diện rộng nhờ khả năng triển khai hàng trăm cảm biến đo nhiệt độ, độ ẩm, bụi mịn $\text{PM}_{2.5}$, tốc độ gió và chất lượng nước một cách liên tục. Tuy nhiên, mỗi nút cảm biến vận hành bằng pin dung lượng nhỏ và bị giới hạn cự ly phát vô tuyến, nên gói tin phải truyền đa chặng (*multi-hop*) về trạm thu trung tâm (Sink). Trong mô hình thu thập hội tụ *Many-to-One* với Sink đứng yên, các cảm biến nằm trong vành đai cận Sink phải gánh lưu lượng chuyển tiếp cho toàn bộ vùng ngoại vi. Hệ quả là nhóm nút này suy kiệt năng lượng rất nhanh, hình thành **lỗ hổng năng lượng (*Energy Hole*)**, làm đứt gãy đường truyền về Sink khi phần lớn các nút ở xa vẫn còn nhiều năng lượng.

Để giải quyết bài toán suy kiệt cục bộ nêu trên, đề tài **lựa chọn nghiên cứu và cài đặt giao thức định tuyến đa chặng LB-ECMHR (*Load-Balanced Energy-Constrained Minimum-Hop Routing*)** thay vì sử dụng định tuyến đường ngắn nhất truyền thống (*Minimum-Hop*). Lý do lựa chọn là vì *Minimum-Hop* chỉ tối ưu số bước nhảy tối thiểu theo đồ thị hình học mà hoàn toàn bỏ qua năng lượng còn lại và tần suất chuyển tiếp của relay, khiến một số ít nút trục chính quanh Sink bị khai thác liên tục cho tới khi chết sớm. Ngược lại, **LB-ECMHR** phối hợp bốn cơ chế: (i) bảo vệ năng lượng relay theo hai giai đoạn ($\alpha = 0,20$ và dự phòng mềm $\alpha_{soft} = 0,02$), (ii) phân xử đồng hạng ưu tiên tải thấp và năng lượng nút cổ chai cao, (iii) theo dõi tải cửa sổ trượt $W = 24\text{ rounds}$ có trễ kép (*hysteresis* $\beta = 2,0, \gamma = 1,2$), và (iv) cho phép đi vòng có giới hạn tối đa $\Delta H = 1\text{ hop}$. Nhờ cấu trúc này, LB-ECMHR đạt hiệu quả thực chứng rõ rệt trên kịch bản chuẩn (`Seed 42`, $E_{basal} = 0,002\text{ J/round}$): kéo dài **FND** gấp **$10,16\times$** (từ Round $101$ lên Round $1.026$), giảm đỉnh tải chuyển tiếp 1-hop xuống **-$52,4\%$** ($44.633$ vs $93.778$ gói), hạ $CV_{1\text{-hop}}$ xuống **-$39,8\%$** và duy trì **$100\%$ tỷ lệ giao gói** xuyên suốt $1.000$ round đầu tiên.

Song song với bài toán định tuyến tiết kiệm năng lượng, dữ liệu quan trắc phát qua kênh vô tuyến quảng bá đối mặt với nguy cơ nghe lén hoặc bị sửa đổi trên đường truyền. Do nút cảm biến có năng lực vi điều khiển và ngân sách pin hạn chế, đề tài **lựa chọn tích hợp cơ chế mã hóa có xác thực nhẹ AES-128-CCM-8** theo kiến trúc **đầu-cuối (*End-to-End*)** thay cho mật mã khóa công khai (như RSA/ECC tốn nhiều chu kỳ CPU và pin) hoặc mã hóa từng chặng (*hop-by-hop* làm tiêu hao thêm pin tại mọi relay trung gian và đòi hỏi relay giữ khóa). Giải pháp này chỉ mã hóa giá trị đo một lần tại nút nguồn và giải mã xác thực một lần tại Sink, tái tạo tất định Nonce 13-byte từ Header sẵn có (không phát thêm Nonce qua kênh vô tuyến) và bảo vệ toàn vẹn Header 12-byte qua trường AAD. Kết quả thực nghiệm cho thấy cơ chế này bảo toàn **PDR = $100,00\%$** ($0$ lỗi xác thực), chi phí CPU cực thấp chỉ **$0,3600\text{ mJ}$** cho $25.000$ gói tin ($\sim 0,00016\%$ tổng năng lượng), trong khi mức tăng tiêu hao tổng cộng trên mô hình có năng lượng nền là **+$9,38\%$** (+$12,50\%$ riêng năng lượng radio) và độ trễ tăng **+$1,086\text{ ms}$**.

## 1.2. Mục tiêu đề tài

Đề tài hướng tới bốn mục tiêu kỹ thuật và khoa học cụ thể trên mô hình mô phỏng 500 cảm biến (5 nhóm thông số môi trường, 100 nút/nhóm) trên vùng $2.000 \times 2.000\text{ m}$:
1. **Hoàn thiện mô hình tiêu hao năng lượng sát thực tế:** Kết hợp mô hình vô tuyến bậc nhất Heinzelman ($E_{TX}, E_{RX}$) với thành phần **năng lượng nền cố định mỗi round ($E_{basal} = 0,002\text{ J/nút/round}$)**, đảm bảo bảo toàn năng lượng chính xác và quan sát được toàn bộ chu trình sống từ `FND`, `Func50`, `HND`, `TND` đến `LND`.
2. **Đánh giá toàn diện hiệu năng LB-ECMHR so với Minimum-Hop:** Định lượng trên toàn vòng đời (`Seed 42`) và kiểm chứng đa seed (`Seeds 42, 101, 2024` tại 2.000 rounds) dựa trên tập chỉ số chuẩn: tuổi thọ mạng, ngân sách năng lượng (phân rã Radio vs Basal), kết nối chức năng và vật lý, PDR theo cửa sổ, Goodput, sản lượng dữ liệu lũy kế, phân bố *Energy Hole* theo cự ly và phân bố tải chuyển tiếp ($CV$).
3. **Bóc tách đóng góp riêng của cân bằng tải (EC-only vs LB-ECMHR):** Thiết lập đối chứng kiểm soát cùng chính sách năng lượng $\alpha / \alpha_{soft}$ nhưng tắt cân bằng tải/detour nhằm phân biệt phần lợi ích đến từ bảo vệ năng lượng nút yếu và phần đóng góp riêng của phân phối tải.
4. **Đánh giá chi phí thực thi của AES-128-CCM-8 và minh họa tầng ứng dụng ELQI:** Đo đạc tách bạch năng lượng radio, năng lượng nền, năng lượng CPU mật mã và độ trễ đầu-cuối, đồng thời minh họa quy trình biến dữ liệu hợp lệ tại Sink thành bản đồ chất lượng sống ELQI theo khung trọng số EPI.

## 1.3. Phạm vi và giả định nghiên cứu

- **Môi trường mô phỏng:** Mô phỏng rời rạc theo vòng (*round-based*, $1\text{ round} = 1\text{ giờ}$) bằng Python 3.11; chưa mô hình hóa va chạm tầng MAC, tái phát ARQ hay pha-đinh ngẫu nhiên theo thời gian (kênh truyền sử dụng mô hình đĩa lý tưởng theo bán kính $R = 250\text{ m}$ và suy hao Heinzelman).
- **Năng lượng nền:** Thiết lập $E_{basal} = 0,002\text{ J/nút/round}$ cho mọi cảm biến đang ở trạng thái sống (`remaining_energy > 0`) bất kể nút có đường truyền hay bị cô lập; trạm Sink cấp nguồn lưới không giới hạn pin.
- **Phạm vi thực nghiệm:** Tập trung vào kịch bản đối chứng tinh gọn nhưng chặt chẽ (gồm chạy toàn vòng đời Seed 42, kiểm chứng 3 seeds tại 2.000 rounds, bóc tách `EC-only` tại Seed 42 và đối chứng AES-128-CCM-8 trong 50 rounds); không mở rộng sang Sink di động, LEACH hay quét độ nhạy toàn phần nhiều tham số.

---

# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT

## 2.1. Mạng cảm biến không dây và hiện tượng Energy Hole

Một mạng cảm biến không dây thu thập dữ liệu tập trung gồm tập nút cảm biến phân bố tự trị trong vùng quan sát và trạm thu Sink đóng vai trò điểm hội tụ cuối cùng. Khi bán kính phát vô tuyến $R$ nhỏ hơn kích thước vùng triển khai, các nút ở xa buộc phải gửi gói tin qua nhiều bước nhảy trung gian. Chính cấu trúc *Many-to-One* tĩnh này khiến mật độ lưu lượng tăng tỷ lệ nghịch với khoảng cách tới Sink: vành đai các nút láng giềng 1-hop ($d \le R$) phải gánh toàn bộ gói tin của các lớp ngoài. Do năng lượng thu nhận ($E_{RX}$) và phát lại ($E_{TX}$) tỷ lệ thuận với số gói chuyển tiếp, các nút cận Sink suy kiệt pin rất sớm và tạo thành **lỗ hổng năng lượng (*Energy Hole*)**, cắt đứt con đường về Sink đối với hàng trăm nút vùng ngoài dù chúng mới tiêu hao một phần nhỏ dung lượng pin.

## 2.2. Mô hình năng lượng bậc nhất và năng lượng nền

### 2.2.1. Mô hình truyền/nhận vô tuyến Heinzelman

Nghiên cứu sử dụng mô hình năng lượng vô tuyến bậc nhất (*First-Order Radio Model*) của Heinzelman (2000, 2002). Để truyền $k$ bits qua khoảng cách $d$ (m) với ngưỡng chuyển chế độ $d_0 = \sqrt{\epsilon_{fs} / \epsilon_{mp}} \approx 87,706\text{ m}$:
$$E_{TX}(k, d) = \begin{cases} k \cdot E_{elec} + k \cdot \epsilon_{fs} \cdot d^2, & d < d_0 \\ k \cdot E_{elec} + k \cdot \epsilon_{mp} \cdot d^4, & d \ge d_0 \end{cases}$$
Năng lượng để nút kế tiếp thu nhận $k$ bits dữ liệu là:
$$E_{RX}(k) = k \cdot E_{elec}$$
trong đó $E_{elec} = 50\text{ nJ/bit}$, $\epsilon_{fs} = 10\text{ pJ/bit/m}^2$ và $\epsilon_{mp} = 0,0013\text{ pJ/bit/m}^4$. Với $k = 512\text{ bits}$ ($64\text{ bytes}$), chi phí phát tại khoảng cách $200\text{ m}$ ($> d_0$) lên tới $\approx 1,091\text{ mJ/gói}$ (gấp $\sim 42\times$ chi phí nhận $E_{RX} = 25,6\,\mu\text{J}$), cho thấy truyền cự ly dài hoặc tập trung tải quá mức vào một relay sẽ đốt pin cực kỳ nhanh.

### 2.2.2. Năng lượng nền (Basal Energy) và trạng thái nút cảm biến

Khác với giả định $E_{basal} = 0\text{ J}$ chỉ phản ánh được nút chết ở vùng chuyển tiếp, trong thiết bị cảm biến thực tế mỗi chu kỳ thức dậy đo lường, duy trì đồng hồ và giữ chế độ ngủ sâu (*idle/sensing/housekeeping*) đều tiêu tốn một lượng điện năng nền. Mô hình chính thức quy định mỗi nút cảm biến còn sống ở cuối round $r$ tiêu thụ cố định:
$$E_{basal} = 0,002\text{ J/nút/round}$$
Với pin khởi tạo $E_0 = 20,0\text{ J}$, kể cả một nút bị cô lập hoàn toàn không truyền bất kỳ gói tin nào vẫn có tuổi thọ tối đa lý thuyết là $20,0 / 0,002 = 10.000\text{ rounds}$. Nhờ đó, toàn mạng tiến tới trạng thái cạn kiệt hoàn toàn (**LND**) trong khung $10.000\text{ rounds}$, đồng thời tổng năng lượng tiêu thụ của mỗi cảm biến tại mọi thời điểm tuân theo định luật bảo toàn:
$$\sum_{i=1}^{N} (E_{0, i} - E_{i}(t)) = E_{radio}(t) + E_{basal}(t) + E_{cpu\_crypto}(t)$$

Tại mỗi thời điểm, trạng thái năng lượng của cảm biến được phân loại theo **Bảng 2.1**.

**Bảng 2.1.** Định nghĩa các trạng thái năng lượng của nút cảm biến

| Trạng thái | Điều kiện pin còn lại | Vai trò được phép trong mạng |
| :--- | :--- | :--- |
| **`ALIVE`** | $E_i > \alpha E_0$ (trên $4,0\text{ J}$ khi $\alpha = 0,20$) | Đo đạc, tự phát gói tin của bản thân và làm relay chuyển tiếp trung gian. |
| **`LOW_ENERGY`** | $0 < E_i \le \alpha E_0$ (từ $0$ đến $4,0\text{ J}$) | Vẫn tự phát gói tin của chính mình; bị loại khỏi tập relay ở Giai đoạn 1 (chỉ mở lại có điều kiện ở Giai đoạn 2 xuống tới $\alpha_{soft} = 0,02$). |
| **`DEAD`** | $E_i \le 0$ | Ngừng mọi hoạt động; tiêu hao $0\text{ J}$ ở các round tiếp theo. |

Phân tách `LOW_ENERGY` khỏi `DEAD` trong **Bảng 2.1** giúp cảm biến yếu pin tiếp tục tự gửi bản tin của mình khi vẫn còn láng giềng khỏe, tránh đánh mất thông tin quan trắc cục bộ quá sớm.

## 2.3. Định tuyến đa chặng: Minimum-Hop (BFS) và LB-ECMHR

Thuật toán cơ sở **Minimum-Hop** xây dựng tuyến đường có số bước nhảy ít nhất trên đồ thị các nút `remaining_energy > 0` bằng thuật toán tìm kiếm theo chiều rộng **BFS (*Breadth-First Search*)**. Như minh họa trong **Hình 2.1**, BFS duyệt đồ thị từng lớp tính từ Sink để tìm số hop tối thiểu mà không xét đến mức pin còn lại hay tải chuyển tiếp của nút trung gian, dẫn đến việc khai thác lặp đi lặp lại một số ít nút trục chính cho tới khi nút đó cạn kiệt pin.

![Hình 2.1: Lưu đồ thuật toán tìm đường ngắn nhất Minimum-Hop (BFS)](figures/hinh_2_1_bfs_flowchart.png)  
*Hình 2.1. Lưu đồ thuật toán tìm kiếm theo chiều rộng (BFS) xác định tuyến đường ít bước nhảy nhất trong Minimum-Hop Routing.*

Từ **Hình 2.1**, có thể thấy BFS chỉ cập nhật tuyến khi một nút trên đường đi chuyển hẳn sang `DEAD` (hoặc đến chu kỳ làm mới bảng định tuyến). Do thiếu cơ chế bảo vệ trước khi cạn pin và thiếu cơ chế tránh điểm nóng lưu lượng, tuyến đường tối ưu theo BFS thường khóa chặt lưu lượng vào cùng một vài nút cửa ngõ sát Sink. Giao thức **LB-ECMHR** khắc phục điểm yếu này bằng cách đưa ngưỡng bảo vệ năng lượng, theo dõi tải trong cửa sổ trượt $W$, trễ kép chống dao động tuyến (*hysteresis*) và đi vòng có giới hạn $\Delta H = 1\text{ hop}$ vào quá trình lựa chọn tuyến kế tiếp.

## 2.4. Bảo mật gói tin nhẹ AES-128-CCM-8 và bộ chỉ số đánh giá hiệu năng

**AES-128-CCM-8** (NIST SP 800-38C / RFC 3610) là chế độ mã hóa có xác thực kết hợp mã hóa dòng **AES-128-CTR** (tính bí mật, không cần padding) và mã xác thực thông điệp **CBC-MAC** với thẻ xác thực rút gọn **8 bytes** ($64\text{ bits}$), đủ độ an toàn chống giả mạo ngẫu nhiên (xác suất đoán trúng $2^{-64}$) trong WSN mà vẫn giữ mức phụ tải truyền thông thấp.

Để đánh giá định lượng đồng thời khía cạnh tuổi thọ, kết nối, hiệu quả truyền dẫn và mức độ cân bằng tải, báo cáo sử dụng hệ thống chỉ số trong **Bảng 2.2**.

**Bảng 2.2.** Các chỉ số đánh giá hiệu năng hệ thống mạng WSN

| Nhóm | Chỉ số | Định nghĩa / Công thức |
| :--- | :--- | :--- |
| **Tuổi thọ** | **FND / HND / TND / LND** | Số round đầu tiên ghi nhận tối thiểu $1$ / $50\%$ ($250$) / $75\%$ ($375$) / $100\%$ ($500$) nút `DEAD`. |
| **Kết nối** | **Functional Connectivity & Func50** | Tỷ lệ nút còn đường đi định tuyến hợp lệ tới Sink; **Func50** là round đầu tiên số nút có đường về Sink giảm xuống $< 50\%$ tổng số nút ($< 250$ nút). |
| | **Physical Connectivity** | Tỷ lệ nút nằm trong cùng thành phần liên thông vật lý với Sink (chỉ xét nút sống). |
| **Truyền dẫn** | **PDR (%) & Goodput (bps)** | $\text{PDR} = \frac{\text{Gói đến Sink}}{\text{Gói sinh ra}}$; $\text{Goodput} = \frac{\text{Số bits hữu ích nhận tại Sink}}{\text{Thời gian mô phỏng (s)}}$. |
| | **Scheduled Delivery Ratio** | Tỷ lệ giữa tổng gói giao thành công và tổng gói theo lịch quan trắc lý tưởng ($N \times r$). |
| | **Avg E2E Delay (ms) & Avg Hop** | Độ trễ trung bình gồm truyền dẫn, lan truyền, xử lý hop và mật mã; số chặng trung bình. |
| **Cân bằng tải & Năng lượng** | **Energy Efficiency (bit/J)** | $\frac{\text{Tổng bits hữu ích đến Sink}}{\text{Tổng năng lượng tiêu thụ (Radio + Basal + CPU)}}$. |
| | **Peak Relay Load & Relay Load CV** | Đỉnh số gói chuyển tiếp lớn nhất trên 1 relay; $\text{CV} = \frac{\sigma(F_i)}{\mu(F_i)}$ tính trên **tập nút cố định** (26 nút 1-hop và toàn bộ 500 nút) trong cùng khoảng thời gian. |

Lưu ý phương pháp luận quan trọng ở **Bảng 2.2**: chỉ số **Relay Load CV** được đo trên **tập nút cố định** (đặc biệt là tập $26$ nút thuộc vành đai 1-hop quanh Sink và toàn bộ $500$ nút) trong **cùng cửa sổ thời gian** (Round 1.000 và Round 2.000) để loại bỏ sai lệch do khác nhau về tập nút đang hoạt động (*active relay bias*).

## 2.5. Dữ liệu môi trường và nội suy không gian

### 2.5.1. Sinh dữ liệu môi trường tổng hợp không gian – thời gian

Để đánh giá chất lượng dịch vụ quan trắc tại trạm thu trung tâm một cách toàn diện, bộ dữ liệu môi trường gồm 5 thông số (`temperature`, `humidity`, `pm25`, `wind`, `water_quality`) được mô hình hóa theo không gian hai chiều và chuỗi thời gian với quy ước **1 round mô phỏng = 1 giờ thực tế** ($24\text{ rounds/ngày}$, $168\text{ rounds/tuần}$). Toàn bộ $N = 500$ cảm biến được phân bổ đồng đều thành 5 nhóm chuyên biệt ($100\text{ nút/nhóm}$) với miền giá trị vật lý và sai số đo lường nêu trong **Bảng 2.3**.

**Bảng 2.3.** Phân bổ 5 nhóm cảm biến, miền giá trị vật lý và sai số đo lường chuẩn

| Loại cảm biến (`sensor_type`) | Số lượng nút | Đơn vị đo | Miền giới hạn (`bounds`) | Độ lệch chuẩn nhiễu ($\sigma$) |
| :--- | :---: | :---: | :---: | :---: |
| **Nhiệt độ (`temperature`)** | $100$ nút | $^\circ\text{C}$ | $[18,0,\; 45,0]\,^\circ\text{C}$ | $0,30\,^\circ\text{C}$ |
| **Độ ẩm không khí (`humidity`)** | $100$ nút | $\%$ | $[20,0,\; 100,0]\,\%$ | $0,80\,\%$ |
| **Bụi mịn (`pm25`)** | $100$ nút | $\mu\text{g/m}^3$ | $[0,0,\; 200,0]\,\mu\text{g/m}^3$ | $2,50\,\mu\text{g/m}^3$ |
| **Tốc độ gió (`wind`)** | $100$ nút | $\text{m/s}$ | $[0,0,\; 15,0]\,\text{m/s}$ | $0,25\,\text{m/s}$ |
| **Chất lượng nước (`water_quality`)** | $100$ nút | $\text{điểm}$ | $[0,0,\; 100,0]\,\text{điểm}$ | $1,00\,\text{điểm}$ |

Như trình bày ở **Bảng 2.3**, mỗi nhóm cảm biến đều bị ràng buộc trong giới hạn vật lý thực tế và chịu tác động của nhiễu quá trình lẫn nhiễu phép đo. Giá trị thực tế $Y_i(r)$ tại cảm biến $i$ ở round $r$ tuân theo quá trình tự hồi quy bậc nhất **$\text{AR}(1)$** kết hợp trường không gian Gaussian 2D và biến thiên chu kỳ:
$$X_i(r) = \rho X_i(r - 1) + (1 - \rho)\,\mu_i(r) + \eta_{process, i}(r)$$
$$Y_i(r) = \text{clip}\big(X_i(r) + \eta_{meas, i}(r),\; Y_{\min}, Y_{\max}\big)$$
trong đó giá trị mục tiêu $\mu_i(r)$ tại tọa độ chuẩn hóa $(u, v) = (x_i / 2000, y_i / 2000)$ tích hợp 4 yếu tố:
- **Trường không gian Gaussian 2D:** $G(u, v; c_x, c_y, s_x, s_y) = \exp\!\big(-\frac{1}{2}[(\frac{u - c_x}{s_x})^2 + (\frac{v - c_y}{s_y})^2]\big)$ mô hình hóa 5 vùng đặc trưng địa lý: khu công nghiệp phát thải cao ở Đông Bắc $(1560\text{ m}, 1360\text{ m})$, trục giao thông $(600\text{ m}, 840\text{ m})$, đảo nhiệt đô thị Đông Nam $(1400\text{ m}, 660\text{ m})$, công viên cây xanh Tây Bắc $(800\text{ m}, 1500\text{ m})$ và hai điểm xả thải nguồn nước phía Bắc $(1600\text{ m}, 1440\text{ m})$ và $(400\text{ m}, 1600\text{ m})$.
- **Chu kỳ ngày–đêm 24 giờ và biến động tuần:** Pha ngày–đêm $\phi(r) = \frac{2\pi(h - 8)}{24}$ ($h = (r - 1) \bmod 24$, nhiệt độ đạt đỉnh lúc 14:00 và cực tiểu lúc 02:00, độ ẩm biến thiên ngược pha), hai đỉnh giao thông vào 08:00 và 18:00 cùng đợt ô nhiễm giữa tuần (*Pollution Episode*) quanh ngày thứ 3 – thứ 4.
- **Quán tính thời gian $\rho = 0,72$:** Giá trị môi trường giờ hiện tại phụ thuộc khoảng $72\%$ vào trạng thái giờ liền trước, tạo chuyển biến vật lý mượt mà thay vì dao động rời rạc phi thực tế.
- **Nhiễu quá trình và nhiễu phép đo ($\eta_{process}, \eta_{meas}$):** Phân bố chuẩn $\mathcal{N}(0, \sigma^2)$ đặc trưng cho sai số cảm biến thực địa.

### 2.5.2. Thuật toán nội suy IDW (*Inverse Distance Weighting*)

Do mỗi thông số chỉ có $100$ nút cảm biến phân bố rải rác trên diện tích $4\text{ km}^2$, trạm thu Sink sử dụng phương pháp nội suy xác định **IDW** của Shepard (1968) để ước lượng giá trị tại các vị trí không đặt trực tiếp cảm biến:
$$\hat{Z}_k(x_0, y_0, t) = \frac{\sum_{i \in \mathcal{S}_k(t)} w_i \cdot z_i}{\sum_{i \in \mathcal{S}_k(t)} w_i}, \qquad w_i = \frac{1}{\max\big(d((x_0, y_0), (x_i, y_i)),\, \epsilon\big)^p}$$
trong đó $d((x_0, y_0), (x_i, y_i)) = \sqrt{(x_0 - x_i)^2 + (y_0 - y_i)^2}$ là khoảng cách Euclid tới cảm biến thứ $i$, $\mathcal{S}_k(t)$ là tập cảm biến loại $k$ còn dữ liệu tươi tại Sink, và $p = 2$ là hệ số lũy thừa. Theo quy luật nghịch đảo bình phương khoảng cách, cảm biến ở xa gấp đôi có trọng số ảnh hưởng giảm $2^2 = 4$ lần, bảo đảm bề mặt nội suy bám sát điểm nóng cục bộ mà vẫn mượt theo không gian (Li & Heap, 2014).

### 2.5.3. Bản đồ nhiệt (*Heatmap*) và cơ chế lọc dữ liệu tươi

Từ các mẫu đo hợp lệ thu nhận tại Sink trong cửa sổ độ tươi tối đa $\Delta r_{fresh} = 6\text{ rounds}$, bộ nội suy IDW dựng lưới $70 \times 70$ điểm phủ kín vùng $2.000 \times 2.000\text{ m}$ cho từng thông số môi trường. Một nguyên tắc thiết kế cốt lõi là **mọi gói tin bị rớt trên đường truyền hoặc thất bại trong bước xác thực AES-128-CCM-8 (`CRYPTO_AUTH_FAILED`) đều bị loại bỏ hoàn toàn**, bảo đảm bản đồ nhiệt phản ánh trung thực tác động của tầng mạng và bảo mật.

## 2.6. Chỉ số Chất lượng Môi trường Sống (ELQI)

### 2.6.1. Chuẩn hóa chỉ số thành phần

Vì 5 thông số có đơn vị đo và ngưỡng đánh giá hoàn toàn khác nhau, mỗi giá trị ước lượng $\hat{Z}_k$ tại từng phân khu được quy đổi về cùng thang điểm chất lượng $S_k \in [0, 100]$:
- **Hàm miền tối ưu (`optimal_range` – áp dụng cho Nhiệt độ, Độ ẩm, Tốc độ gió):** Đạt $100$ điểm khi nằm trong vùng lý tưởng (nhiệt độ $22 - 30^\circ\text{C}$, độ ẩm $40 - 70\%$, gió $0,5 - 5,0\text{ m/s}$) và giảm tuyến tính về $0$ điểm khi chạm biên khắc nghiệt ($[15, 42]^\circ\text{C}$, $[20, 95]\%$, $[0, 12]\text{ m/s}$).
- **Hàm nội suy từng đoạn (`breakpoints` – áp dụng cho Bụi mịn $\text{PM}_{2.5}$):** Nội suy tuyến tính từng đoạn theo các ngưỡng khuyến nghị chất lượng không khí của WHO (2021) và QCVN ($0 \to 100$; $15 \to 90$; $35 \to 70$; $55 \to 50$; $100 \to 20$; $200\,\mu\text{g/m}^3 \to 0$ điểm).
- **Điểm trực tiếp (`direct_score` – áp dụng cho Chất lượng nước):** Biểu diễn trực tiếp trên thang điểm $[0, 100]$.

### 2.6.2. Công thức tổng hợp ELQI và trọng số EPI

Tại mỗi phân khu quản lý $z$, khi có đủ tối thiểu $M_{\min} = 3$ trên $5$ loại chỉ số khả dụng trong cửa sổ độ tươi $6\text{ rounds}$, **Chỉ số Chất lượng Môi trường Sống (ELQI)** được tính theo trung bình có trọng số chuẩn hóa:
$$\text{ELQI}(z, t) = \frac{\sum_{i \in \text{available}} P_i \cdot S_i(z, t)}{\sum_{i \in \text{available}} P_i}$$
Để thiết lập bộ trọng số $P_i$ có cơ sở khoa học, nghiên cứu tham chiếu khung trọng số của **Chỉ số Hiệu suất Môi trường toàn cầu (EPI – Environmental Performance Index)** do Đại học Yale công bố (Block et al., 2024) và quy đổi chuẩn hóa từ tổng $67,5\%$ của 5 nhóm tương ứng về $100,0\%$ theo công thức $P_i = \frac{w_i}{67,5\%} \times 100\%$ (**Bảng 2.4**).

**Bảng 2.4.** Bảng quy đổi tỷ lệ trọng số chuẩn hóa từ khung EPI cho 5 loại cảm biến

| Loại cảm biến | Nhóm chỉ số tham chiếu trong EPI | Trọng số gốc $w_i$ | Trọng số chuẩn hóa $P_i$ |
| :--- | :--- | :---: | :---: |
| **Nhiệt độ (`temperature`)** | Climate Change | $30,0\%$ | **$44,4\%$ ($0,444$)** |
| **Bụi mịn (`pm25`)** | Air Quality (PM2.5) | $17,0\%$ | **$25,2\%$ ($0,252$)** |
| **Chất lượng nước (`water_quality`)** | Drinking Water ($5\%$) + Wastewater ($4\%$) | $9,0\%$ | **$13,3\%$ ($0,133$)** |
| **Tốc độ gió (`wind`)** | Air Pollution Trend | $6,0\%$ | **$9,0\%$ ($0,090$)** |
| **Độ ẩm (`humidity`)** | Forests ($5\%$) + Bioclimatic Resilience ($0,5\%$) | $5,5\%$ | **$8,1\%$ ($0,081$)** |
| **Tổng cộng** | — | **$67,5\%$** | **$100,0\%$ ($1,000$)** |

Như thể hiện ở **Bảng 2.4**, bộ trọng số được cấu hình đồng bộ trực tiếp vào `environment.living_quality.weights` trong `config.yaml`, phản ánh ưu thế chi phối của nhiệt độ ($44,4\%$) và bụi mịn $\text{PM}_{2.5}$ ($25,2\%$) trong đánh giá chất lượng môi trường sống đô thị.

### 2.6.3. Phân loại chất lượng sống theo ELQI

Điểm số ELQI tại từng phân khu được ánh xạ sang 5 bậc phân loại chất lượng môi trường sống và ngưỡng cảnh báo tự động theo **Bảng 2.5**.

**Bảng 2.5.** Thang phân loại mức độ chất lượng môi trường sống theo điểm ELQI

| Khoảng điểm ELQI | Mức phân loại | Ngưỡng cảnh báo hệ thống |
| :---: | :--- | :--- |
| $\ge 80$ | **Rất tốt** | Môi trường trong lành, an toàn. |
| $65 - 79,9$ | **Tốt** | Chất lượng môi trường đạt chuẩn sinh hoạt. |
| $50 - 64,9$ | **Trung bình** | Xuất hiện dấu hiệu suy giảm cục bộ, cần theo dõi. |
| $35 - 49,9$ | **Kém** | Kích hoạt cảnh báo mức `WARNING`. |
| $< 35$ | **Rất kém** | Kích hoạt báo động khẩn cấp mức `CRITICAL`. |

Thang đo rời rạc ở **Bảng 2.5** giúp người vận hành khoanh vùng trực quan những phân khu chịu áp lực ô nhiễm cục bộ và kích hoạt cảnh báo sớm ngay khi điểm ELQI vượt ngưỡng cho phép.

### 2.6.4. Phân vùng quản lý, độ tin cậy dữ liệu và đánh giá suy giảm

Vùng quan trắc $2.000 \times 2.000\text{ m}$ được chia đều thành lưới $10 \times 10$ gồm **100 phân khu** (`Z001`–`Z100`, mỗi ô $200 \times 200\text{ m}$). Để chống báo động giả khi mạng bị mất gói hoặc dữ liệu đã cũ, mỗi phân khu $z$ được tính kèm **Độ tin cậy dữ liệu đa thành phần $C(z, t) \in [0, 1]$** dựa trên 3 yếu tố:
- **Độ gần không gian ($C_{spatial, k}$, $50\%$):** $C_{spatial, k}(z, t) = \text{clip}\big(1 - d_{\min, k}(z, t) / 450\text{ m},\; 0,\; 1\big)$, với $R_{sup} = 450\text{ m}$.
- **Độ tươi mới dữ liệu ($C_{fresh, k}$, $25\%$):** $C_{fresh, k}(z, t) = \text{clip}\big(1 - \Delta r_k(z, t) / (6 + 1),\; 0,\; 1\big)$, trong đó $\Delta r_k = t - r_{\text{latest}}$ là độ trễ tuổi dữ liệu.
- **Tỷ lệ giao gói thành công ($C_{delivery, k}$, $25\%$):** Tỷ lệ gói nhận thành công trên tổng gói sinh ra của loại cảm biến $k$ trong 6 giờ gần nhất.

Độ tin cậy tổng hợp được tính theo công thức:
$$C(z, t) = \left(\frac{1}{5}\sum_{k=1}^{5}\big[0,50\,C_{spatial, k} + 0,25\,C_{fresh, k} + 0,25\,C_{delivery, k}\big]\right) \times \frac{|\mathcal{A}(z, t)|}{5}$$
Khi $C(z, t) < 0,45$ (`low_confidence_threshold`), phân khu bị gắn cờ **`DATA Alert`** (*Độ tin cậy dữ liệu thấp*). Đồng thời, hệ thống theo dõi xu hướng biến đổi theo chu kỳ tuần (`lookback_rounds = 168`) thông qua độ lệch $\Delta\text{ELQI}(z, t) = \text{ELQI}(z, t) - \text{ELQI}(z, t - 168)$, tự động phát cảnh báo suy giảm đáng kể khi $\Delta\text{ELQI} \le -8,0$ điểm (và suy giảm nghiêm trọng khi $\le -15,0$ điểm) với điều kiện phân khu đạt chuẩn tin cậy $C \ge 0,45$.

---

# CHƯƠNG 3. PHƯƠNG PHÁP NGHIÊN CỨU VÀ THIẾT KẾ MÔ HÌNH

## 3.1. Kiến trúc mô phỏng tổng thể và mô hình Topology 500 nút

Hệ thống mô phỏng WSN được tổ chức theo kiến trúc phân lớp hướng đối tượng bằng Python 3.11 gồm 5 khối thuật toán cốt lõi: (1) **Network Core** (`SensorNode`, `SinkNode`, `WirelessSensorNetwork`), (2) **Energy Model** (tính $E_{TX}, E_{RX}, E_{basal}$ và $E_{cpu\_crypto}$ bảo toàn chặt chẽ), (3) **Routing Layer** (`Minimum-Hop` BFS, `LB-ECMHR`, biến thể đối chứng `EC-only`, `RelayLoadTracker`, `RouteManager`), (4) **Packet Security Layer** (`PacketCrypto` AES-128-CCM-8) và (5) **Simulation & Environment Engine** (`WSNSimulator`, checkpoint nhị phân `WSNCHK01` kiểm tra SHA-256 trước khi giải tuần tự, `IDW/ELQI Pipeline`).

Trong cấu hình chuẩn (`random_seed = 42`), $500$ cảm biến được gieo ngẫu nhiên đồng đều trên vùng $2.000 \times 2.000\text{ m}$ với Sink đặt cố định tại tâm $(1000, 1000)$. Hai nút liên kết vô tuyến với nhau khi khoảng cách Euclid $d(u, v) \le R = 250\text{ m}$. Cấu trúc không gian của mạng được thể hiện trong **Hình 3.1**.

![Hình 3.1: Mô hình Topology mạng WSN 500 nút trên khu vực 2000 × 2000 m](figures/hinh_3_2_topology_500_nodes.png)  
*Hình 3.1. Không gian triển khai mạng WSN gồm 500 nút cảm biến và trạm thu trung tâm Sink (R = 250 m, Seed 42).*

Như quan sát trong **Hình 3.1**, đồ thị láng giềng tại `Seed 42` có **$5.419$ cạnh liên kết**, đạt độ liên thông vật lý ban đầu **$100\%$** ($500/500$ nút kết nối tới Sink, $0$ nút cô lập) với bậc kết nối trung bình $21,624$ (tối thiểu $7$, tối đa $38$). Tuy nhiên, chỉ có đúng **$26$ nút** nằm trong vùng 1-hop quanh Sink (vòng tròn nét đứt bán kính $250\text{ m}$), còn lại $474$ nút phải đi qua tối thiểu $2$ đến $7$ chặng. Ở hai seed đối chứng bổ sung (`Seed 101` và `Seed 2024`), độ liên thông ban đầu vẫn là $500/500$, nhưng kích thước vành đai 1-hop lần lượt giảm xuống chỉ còn **$22$ nút** (`Seed 101`) và **$14$ nút** (`Seed 2024`) — chi tiết này giải thích sự khác biệt về độ nhạy tải giữa các topology ở Chương 4.

## 3.2. Thiết kế thuật toán định tuyến LB-ECMHR và biến thể đối chứng EC-only

Giao thức **LB-ECMHR** xây dựng bảng định tuyến mỗi $\Delta T_{route} = 6\text{ rounds}$ (hoặc dựng lại tức thời khi có sự kiện đổi trạng thái năng lượng `LOW_ENERGY`, chuyển trạng thái `OVERLOADED`, nút `DEAD`, hoặc hỏng tuyến giữa chặng). Quá trình chọn tuyến gồm ba thành phần:

1. **Ràng buộc năng lượng hai giai đoạn:** Giai đoạn 1 yêu cầu mọi relay trung gian có $E_i > \alpha E_0 = 4,0\text{ J}$ (ngưỡng `LOW_ENERGY`). Khi Giai đoạn 1 không còn tuyến khả dụng cho một nguồn $s$, Giai đoạn 2 (*Soft Reserve Fallback*) mở khóa có điều kiện vùng năng lượng dự phòng xuống mức $E_i > \alpha_{soft} E_0 = 0,40\text{ J}$ ($2\%$ pin), đồng thời tối thiểu hóa số nút yếu trên tuyến.
2. **Theo dõi tải trượt và trễ kép (*Hysteresis*):** Số gói tin chuyển tiếp trong cửa sổ $W = 24\text{ rounds}$ gần nhất của relay $i$ là $F_i(t) = \sum_{r=\max(1, t-W)}^{t-1} f_i(r)$, từ đó tính hệ số tải tương đối $L_i(t) = F_i(t) / \bar{F}_{active}(t)$. Nút chuyển sang `OVERLOADED` khi $L_i(t) \ge \beta = 2,0$ và chỉ hồi phục khi $L_i(t) \le \gamma = 1,2$.
3. **Đi vòng giới hạn $\Delta H = 1$ và phân xử đa tiêu chí:** Trên đồ thị tránh quá tải $G_B$, nếu tồn tại tuyến thỏa $H_{balanced} \le H_{base} + 1$, LB-ECMHR chọn tuyến đó theo bộ tiêu chí từ điển $(H, L_{\max}, -E_{bottleneck}, D_{total})$; ngược lại thuật toán fallback về đồ thị đủ năng lượng $G_E$. **Hình 3.2** minh họa một tuyến thực tế do LB-ECMHR thiết lập trên mạng 500 nút và **Hình 3.3** minh họa nguyên tắc chấp nhận đi vòng $\Delta H = 1$.

![Hình 3.2: Tuyến định tuyến đa chặng LB-ECMHR từ Sensor 10 về Sink](figures/hinh_3_3_route_sensor_10.png)  
*Hình 3.2. Minh họa tuyến truyền tin đa chặng do LB-ECMHR thiết lập từ Sensor 10 về Sink (10 → 66 → 281 → 252 → 472 → SINK).*

Trên **Hình 3.2**, tuyến từ cảm biến góc Đông Nam (`Sensor 10`) đi qua 5 chặng với tổng chiều dài $1.029,3\text{ m}$ và kết thúc ở cầu nối 1-hop `472`. Khi `472` hoặc `252` tích lũy tải vượt $\beta = 2,0$, **Hình 3.3** cho thấy cơ chế đổi hướng có kiểm soát: tuyến vòng 4 hop ($S \to C \to D \to E \to \text{Sink}$, chênh $+1\text{ hop}$) được chấp nhận để tránh điểm nóng tại nút $B$, trong khi tuyến dài hơn ($+2\text{ hop}$) bị từ chối để ngăn chi phí truyền dẫn và độ trễ tăng quá mức.

![Hình 3.3: Cơ chế tránh nút quá tải và đi vòng có giới hạn trong LB-ECMHR](figures/hinh4_lb_ecmhr_detour_example.png)  
*Hình 3.3. Nguyên tắc chấp nhận đường đi vòng có giới hạn (ΔH = 1 hop) khi tránh relay quá tải trong LB-ECMHR.*

Nhằm bóc tách đóng góp riêng của cơ chế cân bằng tải khỏi lợi ích của ngưỡng bảo vệ năng lượng, nghiên cứu cài đặt biến thể đối chứng kiểm soát **EC-only**: giữ nguyên $\alpha = 0,20$, dự phòng mềm $\alpha_{soft} = 0,02$, chu kỳ dựng bảng $6\text{ rounds}$ và tiêu chí tối đa hóa năng lượng nút cổ chai $(-E_{bottleneck}, D_{total})$, nhưng tắt hoàn toàn trọng số tải $L_{\max}$, không loại nút `OVERLOADED`, tắt trễ kép `hysteresis_enabled = False` và đặt $\Delta H = 0$.

## 3.3. Thiết kế cơ chế mã hóa có xác thực đầu-cuối AES-128-CCM-8

Hệ thống thực thi **AES-128-CCM-8** đầu-cuối trong `PacketCrypto`:
- **Tải trọng và quy ước hạch toán năng lượng vô tuyến:** Mỗi gói tin dữ liệu gốc có kích thước mô hình truyền thông $L_{payload} = 64\text{ bytes}$ ($512\text{ bits}$). Khi bật AES-128-CCM-8, hệ thống mã hóa giá trị đo kiểu `float32` ($4\text{ bytes}$) thành trường `ciphertext` dài **$12\text{ bytes}$** ($4\text{ B}$ bản mã + $8\text{ B}$ thẻ xác thực CBC-MAC), đồng thời cộng phần thẻ xác thực **$8\text{ bytes}$** vào tải trọng mô hình trên đường truyền vô tuyến: $L_{wire} = 64 + 8 = 72\text{ bytes}$ ($576\text{ bits}$). Phần **Header bất biến $12\text{ bytes}$** (`source_id` $4\text{ B}$ + `sequence_number` $8\text{ B}$) được gắn trực tiếp vào trường **AAD (*Associated Authenticated Data*)** nhưng **không cộng thêm vào kích thước tính năng lượng vô tuyến** trong `RadioEnergyModel` (giữ nhất quán giữa hai chế độ so sánh $64\text{ B}$ và $72\text{ B}$).
- **Nonce tất định không tốn băng thông:** $\text{Nonce (13 B)} = \text{source\_id (4 B)} \;\|\; \text{sequence\_number (8 B)} \;\|\; \texttt{0x00}$ được tái tạo tại cả nguồn và Sink từ số thứ tự gói tin đơn điệu, tiết kiệm $13\text{ bytes}$ băng thông vô tuyến.
- **Tách bạch năng lượng CPU và vô tuyến:** Năng lượng CPU mật mã $E_{cpu} = 12\text{ B} \times 1,2\text{ nJ/B} = 14,4\text{ nJ/gói}$ chỉ trừ vào nút nguồn và hạch toán riêng trong biến `crypto_cpu_energy_j`, không cộng gộp vào `radio_energy_consumed_j`. Nếu thẻ xác thực hoặc AAD bị sai lệch, Sink hủy gói tin với mã lỗi thống nhất `CRYPTO_AUTH_FAILED`.

## 3.4. Quy trình xử lý dữ liệu môi trường (*Environment Pipeline*)

### 3.4.1. Luồng xử lý 8 bước từ đo lường đến phân tích ELQI

Toàn bộ vòng đời của một mẫu đo môi trường từ lúc khởi tạo tại cảm biến đến khi hình thành bản đồ chất lượng sống ELQI và bản đồ suy giảm tại Sink được tổ chức thành 8 bước khép kín như minh họa trong **Hình 3.4**.

![Hình 3.4: Luồng xử lý dữ liệu môi trường 8 bước](figures/hinh_3_4_env_pipeline.png)  
*Hình 3.4. Quy trình xử lý dữ liệu môi trường 8 bước từ khởi tạo mẫu đo đến nội suy IDW và đánh giá ELQI tại Sink.*

Như thể hiện trong **Hình 3.4**, điểm then chốt của pipeline nằm ở Bước 4 và Bước 5: bộ thu thập `EnvironmentalDataCollector` tách riêng hoàn toàn hai danh sách bản ghi gồm **dữ liệu sinh ra tại nguồn (`Generated`)** và **dữ liệu nhận hợp lệ tại Sink (`Received`)**. Mọi gói tin bị rớt do `NO_ROUTE`, cạn pin truyền dẫn (`TX_ENERGY_INSUFFICIENT`) hoặc sai lệch chữ ký xác thực `AES-128-CCM-8` (`CRYPTO_AUTH_FAILED`) đều bị loại khỏi tập `Received`. Do đó, bất kỳ sự đứt gãy nào ở tầng định tuyến hay suy giảm độ tin cậy bảo mật đều phản ánh trung thực lên bước nội suy IDW (Bước 6), tính điểm ELQI (Bước 7) và độ tin cậy của từng phân khu (Bước 8).

### 3.4.2. Mô hình hóa kịch bản biến thiên môi trường theo chu kỳ và tính độc lập RNG

Mô-đun sinh dữ liệu `EnvironmentalDataGenerator` sử dụng bộ sinh số ngẫu nhiên độc lập (`seed_offset = 10000`) tách biệt hoàn toàn khỏi RNG khởi tạo vị trí topology, đảm bảo việc bật hay tắt phân hệ môi trường không làm thay đổi cấu trúc đồ thị mạng. Với quy ước `1 round = 1 giờ mô phỏng`, kịch bản môi trường tái hiện đồng thời chu kỳ ngày–đêm 24 giờ, hai đỉnh ô nhiễm giao thông lúc 08:00 và 18:00, đợt ô nhiễm giữa tuần và quán tính $\text{AR}(1)$ ($\rho = 0,72$). Khi một nút mất kết nối về Sink vượt quá `freshness_max_rounds = 6` giờ, hệ thống tự động hạ dần điểm thành phần $C_{fresh}$ và đánh dấu `DATA Alert` thay vì sử dụng số liệu quá hạn gây sai lệch bản đồ cảnh báo.

Qua kiểm chứng 50 rounds trên `Seed 42` (`LB-ECMHR`, tắt crypto), việc bật hay tắt mô-đun sinh dữ liệu môi trường (`environment.enabled = True` vs `False`) cho kết quả tầng mạng giống hệt nhau tuyệt đối ($25.000$ gói giao thành công, $0$ mất gói, $E_{radio} = 150,394104\text{ J}$, $E_{basal} = 50,000000\text{ J}$), xác nhận tính tách bạch hoàn toàn giữa lớp ứng dụng và tầng định tuyến/năng lượng.

---

# CHƯƠNG 4. THIẾT LẬP THỰC NGHIỆM, KẾT QUẢ VÀ THẢO LUẬN

## 4.1. Bộ tham số hệ thống thực nghiệm và thuyết minh lựa chọn

Toàn bộ các thực nghiệm được chạy trên nền Python 3.11 bằng bộ mã nguồn chuẩn hóa của dự án (`config.yaml`), lưu toàn bộ dữ liệu gốc CSV/JSON trong thư mục sạch `outputs/lean_research/` tách biệt khỏi các kết quả thử nghiệm cũ trước đây. **Bảng 4.1** tổng hợp đầy đủ bộ tham số hệ thống áp dụng thống nhất xuyên suốt các kịch bản đối chứng.

**Bảng 4.1.** Bộ tham số cấu hình hệ thống thực nghiệm (`config.yaml`)

| Nhóm tham số | Tham số | Giá trị chính thức | Cơ sở và ý nghĩa lựa chọn |
| :--- | :--- | :---: | :--- |
| **Mạng & Topology** | Vùng triển khai | $2.000 \times 2.000\text{ m}$ | Diện tích quan trắc đô thị $4\text{ km}^2$ |
| | Số lượng nút | $500\text{ Sensor} + 1\text{ Sink}$ | 5 loại cảm biến ($100\text{ nút/loại}$); Sink cố định tại $(1000, 1000)$ |
| | Random Seeds | Chính: `42`; Kiểm chứng: `101, 2024` | Bảo đảm tái lập tuyệt đối và kiểm tra độ ổn định đa topology |
| | Bán kính truyền ($R$) | $250\text{ m}$ | Mạng liên thông $100\%$ ở đầu vòng đời (26 nút 1-hop tại Seed 42) |
| | Dung lượng pin ($E_0$) | $20,0\text{ J/nút}$ | Tổng ngân sách $10.000\text{ J}$ cho toàn mạng |
| | Tải trọng & tốc độ PHY | $64\text{ bytes}$ ($512\text{ bits}$), $250\text{ kbps}$ | Phù hợp chuẩn khung IEEE 802.15.4 trong WSN |
| | Quy ước thời gian | $1\text{ round} = 1\text{ giờ}$ | $24\text{ rounds/ngày}$; chạy tới **LND** (trần tối đa $10.050$) |
| **Mô hình Năng lượng** | $E_{elec}$ / $\epsilon_{fs}$ / $\epsilon_{mp}$ | $50\text{ nJ/bit}$ / $10\text{ pJ/bit/m}^2$ / $0,0013\text{ pJ/bit/m}^4$ | Theo mô hình Heinzelman (2000), $d_0 \approx 87,706\text{ m}$ |
| | **Năng lượng nền ($E_{basal}$)** | **$0,002\text{ J/nút/round}$** ($E_{beacon}=0$) | **Mô hình chính thức**: tiêu hao cảm biến/MCU/ngủ mỗi giờ |
| **Định tuyến LB-ECMHR** | $\alpha$ / $\alpha_{soft}$ | $0,20$ ($4,0\text{ J}$) / $0,02$ ($0,40\text{ J}$) | Bảo vệ $20\%$ pin relay Giai đoạn 1; dự phòng mềm $2\%$ Giai đoạn 2 |
| | Cửa sổ & Hysteresis | $W = 24$, $\beta = 2,0$, $\gamma = 1,2$ | Trượt theo chu kỳ 24 giờ, hạn chế dao động tuyến |
| | Đi vòng & Chu kỳ dựng | $\Delta H = 1\text{ hop}$, `interval = 6`, `k = 6` | Cân bằng tránh điểm nóng và chi phí hop/tính toán |
| **Bảo mật & Ứng dụng** | Mã hóa gói tin | `AES-128-CCM-8` (`cpu = 1,2 nJ/B`) | Tag $8\text{ B}$ (`wire = 72 B`), AAD $12\text{ B}$, Nonce $13\text{ B}$ ($0\text{ B}$ overhead) |
| | Nội suy & Trọng số ELQI | IDW ($p=2$, $70 \times 70$); 100 phân khu | Trọng số EPI: T $44,4\%$, PM2.5 $25,2\%$, Nước $13,3\%$, Gió $9,0\%$, Ẩm $8,1\%$ |

**Thuyết minh lựa chọn tham số tại Bảng 4.1:** Việc bổ sung năng lượng nền **$E_{basal} = 0,002\text{ J/nút/round}$** là điều chỉnh cốt lõi giúp mô phỏng phản ánh đúng hành vi của nút vùng ngoài sau khi mất kết nối về Sink: ngay cả khi không phát được gói tin nào, mỗi cảm biến vẫn tiêu thụ $0,002\text{ J}$ mỗi giờ cho đồng hồ, cảm biến và chu kỳ thức dậy, qua đó đưa toàn mạng tới **LND** trong vòng $\le 10.000$ giờ ($E_0 / E_{basal} = 10.000$). Các tham số định tuyến ($\alpha = 0,20, W = 24, \beta = 2,0, \gamma = 1,2, \Delta H = 1$) được chọn theo cấu trúc vật lý vùng $4\text{ km}^2$ và chu kỳ 24 giờ, giữ cố định xuyên suốt để đối chứng công bằng giữa `Minimum-Hop`, `EC-only` và `LB-ECMHR`.

## 4.2. Kế hoạch thực nghiệm, kiểm thử phần mềm và kiểm chứng ban đầu

Trước khi chạy các thực nghiệm quy mô lớn, toàn bộ mã nguồn được kiểm chứng bằng **81 bài kiểm thử tự động (`pytest`)**, đạt tỷ lệ **81/81 passed (0 lỗi)** trong $9,01\text{ s}$ (lưu tại `outputs/lean_research/pytest_results.txt`), bao gồm 77 bài kiểm thử lõi sẵn có và 4 bài kiểm thử bổ sung xác nhận cơ chế trừ $E_{basal}$ cho nút cô lập/yếu pin, bảo toàn năng lượng, cột mốc `FND/HND/TND/LND` và hành vi có kiểm soát của biến thể `EC-only`.

Kế hoạch thực nghiệm tinh gọn gồm **9 lượt chạy chính thức** như sau:
- **Lượt 1–2 (Đối chứng chính toàn vòng đời, Seed 42):** `Minimum-Hop` và `LB-ECMHR` (chế độ Plaintext $64\text{ B}$, chạy tới khi `alive_nodes == 0`). Kết quả kiểm tra **100 round đầu (Smoke Test)** của cả hai thuật toán đều vượt qua $100\%$ điều kiện kiểm soát: tính đơn điệu `alive_nodes`/`dead_nodes`, không có năng lượng âm, sai số bảo toàn năng lượng $< 5 \times 10^{-10}\text{ J}$ và `PDR = 100%`. Đáng chú ý, ngay tại Round 100, mức pin nhỏ nhất trong `Minimum-Hop` đã tụt xuống chỉ còn **$0,0226\text{ J}$**, báo hiệu sắp chết ngay ở round kế tiếp, trong khi nút yếu nhất của `LB-ECMHR` vẫn còn **$13,9958\text{ J}$**.
- **Lượt 3–6 (Kiểm chứng ổn định 3 seed tại 2.000 rounds):** Chạy `Minimum-Hop` và `LB-ECMHR` trên `Seed 101` và `Seed 2024` trong $2.000\text{ rounds}$, kết hợp lát cắt $2.000\text{ rounds}$ của `Seed 42`.
- **Lượt 7 (Thí nghiệm bóc tách tối giản `EC-only`, Seed 42, 2.000 rounds):** So sánh trực tiếp 3 cấu hình trên cùng cửa sổ $2.000\text{ rounds}$ để định lượng đóng góp riêng của cơ chế cân bằng tải.
- **Lượt 8–9 (Chi phí bảo mật nhẹ `AES-128-CCM-8`, Seed 42, LB-ECMHR, 50 rounds):** Đối chứng `Plaintext` ($64\text{ B}$) và `AES-128-CCM-8` ($72\text{ B}$) có đầy đủ $E_{basal} = 0,002\text{ J/round}$ và mô hình sinh dữ liệu môi trường.

## 4.3. Kết quả đối chứng chính: Minimum-Hop vs LB-ECMHR (Seed 42 toàn vòng đời & đa seed)

### 4.3.1. Bảng tổng hợp hiệu năng chính và phân tích tuổi thọ mạng

**Bảng 4.2** tổng hợp kết quả định lượng đầy đủ của `Minimum-Hop` và `LB-ECMHR` trên `Seed 42` tại hai lát cắt đồng thời (Round 1.000, Round 2.000) và toàn vòng đời tới khi đạt `LND`.

**Bảng 4.2.** Kết quả đối chứng chính giữa Minimum-Hop và LB-ECMHR (Seed 42, $E_{basal} = 0,002\text{ J/round}$)

| Chỉ số hiệu năng | Round 1.000 (`MH` / `LB`) | Round 2.000 (`MH` / `LB`) | Toàn vòng đời tới LND (`MH` / `LB`) | Nhận xét chênh lệch |
| :--- | :---: | :---: | :---: | :--- |
| **FND (round)** | 101 / **Chưa xảy ra** | 101 / **1.026** | 101 / **1.026** | LB trì hoãn **gấp $10,16\times$** |
| **Func50 (round)** | Chưa đạt / Chưa đạt | 1.111 / 1.090 | 1.111 / 1.090 | Vành đai LB chạm ngưỡng $\alpha$ đồng loạt quanh r1.090 |
| **HND / TND / LND (round)** | — | — | **8.132 / 9.089 / 9.872** vs **8.231 / 9.093 / 9.926** | Hội tụ gần do $E_{basal}$ chi phối sau r2.000 |
| **Nút sống còn lại (Alive)** | 423 / **500** | 393 / **413** | 0 / 0 | Tại R1000 LB giữ nguyên 100% nút |
| **Gói tin đến Sink (Delivered)** | 475.923 / **500.000** | 531.502 / **554.809** | 582.656 / **589.784** | LB **+4,39%** (R2000) và **+1,22%** (LND) |
| **Dữ liệu hữu ích (MiB)** | 29,05 / **30,52** | 32,44 / **33,86** | 35,56 / **36,00** | LB tăng **+0,44 MiB** toàn vòng đời |
| **PDR tích lũy / Đáp ứng lịch** | 99,98% (95,18%) / **100% (100%)** | 60,79% (53,15%) / 59,34% (**55,48%**) | 18,18% (11,80%) / 17,83% (**11,88%**) | Giai đoạn đầu LB đạt 100% hoàn hảo |
| **Năng lượng Radio / Basal (J)** | 3.066,9 / 951,9 vs 3.052,1 / 1.000,0 | 3.576,6 / 1.748,7 vs 3.379,9 / 1.869,9 | 3.592,3 / 6.407,7 vs **3.383,6** / 6.616,4 | LB tiết kiệm **208,7 J (-5,8%)** Radio |
| **Hiệu suất năng lượng (bit/J)** | 60.633,2 / **63.176,4** | 51.101,7 / **54.108,9** | 29.832,0 / **30.196,9** | LB cao hơn **+5,88%** tại R2000 |
| **Độ trễ TB (ms) / Avg Hop** | 13,91 (4,56) / 13,85 (4,54) | 14,64 (4,80) / **13,92 (4,56)** | 13,67 (4,48) / **13,27 (4,35)** | LB giữ hop ngắn hơn sau R1000 |
| **Peak Relay Load 1-hop (gói)** | 89.178 / **38.418** | 93.778 / **44.633** | 93.778 / **44.633** | LB giảm đỉnh tải tới **-$52,4\%$** |
| **Relay Load CV (26 nút 1-hop)** | 1,0200 / **0,5205** | 0,9506 / **0,5719** | 0,9450 / **0,5719** | LB giảm độ lệch tải **-$39,8\%$** (R2000) |
| **Relay Load CV (500 nút)** | 1,9330 / **1,5253** | 1,7364 / **1,5278** | 1,7454 / **1,5278** | LB giảm phân hóa toàn mạng **-$12,0\%$** |

Để trực quan hóa diễn tiến số nút còn sống trong **Bảng 4.2**, **Hình 4.1** biểu diễn đường cong `Alive Nodes` trên cả toàn vòng đời ($0 \to \text{LND}$) lẫn khung phóng to giai đoạn truyền tin tích cực ($0 \to 2.500\text{ rounds}$).

![Hình 4.1: Tuổi thọ mạng WSN theo round (Seed 42)](figures/lean_fig1_network_lifetime.png)  
*Hình 4.1. Diễn biến số nút còn sống (Alive Nodes) theo round trên Seed 42 với $E_{basal} = 0,002\text{ J/round}$: (a) Toàn vòng đời 0 – LND; (b) Giai đoạn truyền tin tích cực 0 – 2.500 rounds.*

Quan sát **Hình 4.1(a)** và **Hình 4.1(b)**, ở giai đoạn đầu ($0 - 1.026$ rounds), hai thuật toán phân tách rõ rệt về độ bền phần cứng: `Minimum-Hop` bắt đầu có nút chết đầu tiên ngay tại **Round 101** rồi suy giảm tuyến tính nhanh chóng còn $423$ nút tại Round 1.000 và $399$ nút quanh Round 1.111, trong khi `LB-ECMHR` giữ nguyên **$500/500$ nút sống** tới tận **Round 1.026** (kéo dài `FND` gấp **$10,16\times$**). Tuy nhiên, bước sang giai đoạn sau Round $2.000$ trên **Hình 4.1(a)**, hai đường cong dần tiệm cận nhau và đạt **HND** tại Round $8.132$ (`MH`) so với $8.231$ (`LB`), **TND** tại Round $9.089$ so với $9.093$ và **LND** tại Round $9.872$ so với $9.926$. Nguyên nhân vật lý của hiện tượng này là do sau khi vành đai 1-hop suy kiệt dẫn tới mất đường truyền đa chặng, $\sim 380 - 400$ cảm biến vùng ngoài chỉ còn tiêu hao đồng nhất mức năng lượng nền $0,002\text{ J/round}$ cho tới khi đồng loạt cạn pin gần mốc lý thuyết $10.000\text{ rounds}$. Do đó, trong mạng có Sink tĩnh và năng lượng nền thực tế, thuật toán định tuyến quyết định trực tiếp tuổi thọ hoạt động nguyên vẹn (**FND**) và độ ổn định giai đoạn đầu, còn **HND/TND/LND** chủ yếu bị chi phối bởi tỷ lệ tiêu hao nền của tập nút bị cô lập.

### 4.3.2. Phân rã ngân sách năng lượng toàn mạng (Radio Energy vs Basal Energy)

Cơ chế hình thành hai giai đoạn tiêu thụ năng lượng được làm rõ hơn qua **Hình 4.2**, trong đó phân tách trực tiếp phần năng lượng dùng cho thu phát gói tin (`Radio Energy`) và phần tiêu hao nền (`Basal Energy`).

![Hình 4.2: Ngân sách năng lượng toàn mạng và phân rã Radio vs Basal](figures/lean_fig2_energy_and_breakdown.png)  
*Hình 4.2. Diễn biến ngân sách năng lượng toàn mạng (10.000 J ban đầu) và phân rã Radio Energy vs Basal Energy tại Round 1.000, Round 2.000 và LND (Seed 42).*

Trên **Hình 4.2(a)**, trong $1.100$ rounds đầu tiên khi toàn mạng truyền tin tích cực, đường năng lượng còn lại giảm dốc mạnh do `Radio Energy` tăng nhanh từ $0\text{ J}$ lên $\sim 3.050 - 3.580\text{ J}$, chiếm tới **$75,3\% - 76,3\%$** tổng tiêu hao tại Round 1.000 (**Hình 4.2(b)**). Sau ngưỡng phân mảnh đa chặng, đường `Radio Energy` gần như nằm ngang (chỉ tăng thêm rất nhẹ từ một vài nút 1-hop sót lại), nhường chỗ cho `Basal Energy` tăng đều theo đường cong tỷ lệ với số nút còn sống. Đến thời điểm **LND**, toàn bộ ngân sách $10.000\text{ J}$ đều được sử dụng hết (sai số bảo toàn $= 0$), nhưng **Basal Energy** chiếm **$64,1\%$** ở Minimum-Hop ($6.407,65\text{ J}$) và **$66,2\%$** ở LB-ECMHR ($6.616,39\text{ J}$), trong khi LB-ECMHR tiêu tốn **ít hơn $208,74\text{ J}$ (`-5,81%`) năng lượng vô tuyến** so với Minimum-Hop ($3.383,61\text{ J}$ vs $3.592,35\text{ J}$) mà vẫn giao được nhiều gói tin hơn. Kết quả này chứng minh việc phân tán tải tránh truyền qua những nút cổ chai quá tải hoặc tuyến suy giảm về sau giúp tiết kiệm năng lượng phát sóng thuần túy một cách thực chất.

### 4.3.3. Khả năng kết nối thực tế (Functional Connectivity) và hiệu năng truyền dữ liệu

**Hình 4.3** so sánh diễn biến của khả năng kết nối định tuyến thực tế (*Functional Connectivity*) và kết nối vật lý (*Physical Connectivity*), còn **Hình 4.4** và **Hình 4.5** thể hiện chi tiết PDR theo cửa sổ, Goodput, sản lượng dữ liệu lũy kế và tỷ lệ đáp ứng lịch quan trắc.

![Hình 4.3: Khả năng kết nối chức năng và kết nối vật lý](figures/lean_fig3_connectivity.png)  
*Hình 4.3. So sánh Functional Connectivity và Physical Connectivity (Seed 42): (a) Theo tỷ lệ trên tổng N = 500 nút trong 2.500 round đầu (đánh dấu Func50); (b) Theo tỷ lệ trên tập nút còn sống toàn vòng đời.*

Từ **Hình 4.3(a)**, một kết quả rất đáng chú ý cần được phân tích thẳng thắn xuất hiện ở mốc `Func50`: ở `Minimum-Hop`, kết nối chức năng suy giảm từ từ bắt đầu ngay sau Round 101 (từ $100\%$ xuống $81\%$ tại Round 1.110) rồi rớt xuống dưới ngưỡng $50\%$ ($250/500$ nút) tại **Round 1.111**; trong khi ở `LB-ECMHR`, mạng duy trì kết nối hoàn hảo **$100\%$** ($500/500$ nút) suốt tới Round $1.026$, giữ vững trên $95\%$ tới tận Round $1.089$, rồi đồng loạt rơi qua ngưỡng $50\%$ tại **Round 1.090** (sớm hơn Minimum-Hop $21$ rounds). Nguyên nhân đến từ hai mặt của sự cân bằng tải: ở `LB-ECMHR`, toàn bộ $26$ nút vành đai 1-hop gánh lưu lượng đồng đều nên chúng đồng loạt suy giảm năng lượng và bước qua ngưỡng $\alpha = 0,20$ (sau đó là $\alpha_{soft} = 0,02$) gần như cùng lúc quanh Round $1.026 - 1.090$; ngược lại, `Minimum-Hop` dồn tải làm chết sớm vài nút 1-hop từ Round 101 nhưng nhờ đó lại "để dành" một vài nút 1-hop ít lưu lượng, giúp chúng tiếp tục bắc cầu thêm vài chục round trước khi gãy hoàn toàn — thậm chí giữ một nút 1-hop đơn lẻ sống tới **ZeroConn = 9.789** trên **Hình 4.3(b)** (so với $8.866$ của LB-ECMHR). Dù vậy, xét về **chất lượng dịch vụ đồng đều trên toàn vùng**, duy trì $100\%$ kết nối tới tận Round $1.026$ vượt trội hoàn toàn so với trạng thái suy giảm kéo dài từ Round 101 của Minimum-Hop.

![Hình 4.4: Hiệu năng truyền dữ liệu - PDR và Goodput](figures/lean_fig4_pdr_and_goodput.png)  
*Hình 4.4. (a) PDR theo cửa sổ 50 round và PDR tích lũy; (b) Thông lượng hữu ích tại Sink (Goodput) theo cửa sổ 50 round trong giai đoạn 0 – 2.500 rounds (Seed 42).*

Xu hướng kết nối trên phản chiếu trực tiếp lên **Hình 4.4**. Trong **Hình 4.4(a)**, đường PDR cửa sổ 50 round của cả hai giao thức giữ gần $100\%$ trong những round đầu nhưng **Goodput** (**Hình 4.4(b)**) cho thấy sự khác biệt rất rõ về tổng năng lực phục vụ thực tế: đường Goodput của `Minimum-Hop` bắt đầu tụt dốc từ Round $250$ (khi số nút chết tăng lên, số gói tin sinh ra giảm xuống nên dù `PDR = delivered / generated` của các nút còn sống vẫn gần $100\%$, lượng thông tin thực tế về Sink đã rơi từ **$71,1\text{ bit/s}$** xuống chỉ còn **$58,5\text{ bit/s}$** tại Round $1.000$); trái lại, `LB-ECMHR` giữ vững trần Goodput tối đa **$71,11\text{ bit/s}$** ($500\text{ gói/giờ} \times 512\text{ bit} / 3.600\text{ s}$) liên tục trong suốt $1.000\text{ rounds}$ trước khi suy giảm tại ngưỡng Func50 ($1.090$). Sau Round $1.250$, cả PDR cửa sổ lẫn Goodput ổn định ở mức thấp ($\sim 1,5 - 2,5\text{ bit/s}$) ứng với các nút cận Sink còn truyền trực tiếp $1\text{-hop}$.

![Hình 4.5: Sản lượng dữ liệu lũy kế và tỷ lệ đáp ứng lịch quan trắc](figures/lean_fig5_cumulative_data_and_schedule.png)  
*Hình 4.5. (a) Tổng lượng dữ liệu hữu ích thu nhận lũy kế tại Sink (MiB); (b) Tỷ lệ đáp ứng lịch quan trắc kỳ vọng 500 gói/round theo thời gian (Seed 42).*

Trên **Hình 4.5(a)**, phần lớn dữ liệu của toàn vòng đời ($> 90\%$) được thu thập trong $1.100$ rounds đầu trước khi mạng phân mảnh, và nhờ giữ trọn $500/500$ nút ở giai đoạn vàng này, `LB-ECMHR` đạt sản lượng lũy kế **$554.809$ gói ($33,86\text{ MiB}$)** tại Round $2.000$ (**+$4,39\%$** so với $531.502$ gói của Minimum-Hop) và chốt ở mức **$589.784$ gói ($36,00\text{ MiB}$)** tại LND (**+$1,22\%$** so với $582.656$ gói). Đồng bộ với đó, **Hình 4.5(b)** khẳng định chỉ số *Scheduled Delivery Ratio* phản ánh trung thực hơn *PDR* thông thường: ở Round $1.000$, `LB-ECMHR` đáp ứng **$100,00\%$** lịch quan trắc toàn vùng so với **$95,18\%$** của `Minimum-Hop`, còn tới LND hai đường hội tụ về mức $11,88\%$ và $11,80\%$ vì $8.000$ rounds cuối hầu như chỉ là giai đoạn sống chờ cạn pin nền của các nút ngoại vi bị cô lập.

### 4.3.4. Kiểm chứng độ ổn định qua 3 random seeds (Seeds 42, 101, 2024)

Để kiểm tra xem các xu hướng trên có bị phụ thuộc vào một phân bố ngẫu nhiên đơn lẻ hay không, **Bảng 4.3** tổng hợp kết quả chạy 2.000 rounds trên 3 random seeds (`42, 101, 2024`) kèm giá trị trung bình ($\text{Mean}$) và độ lệch chuẩn mẫu ($\text{Sample Std, } N = 3$).

**Bảng 4.3.** Kiểm chứng ổn định trên 3 random seeds (Seeds 42, 101, 2024 tại mốc 2.000 rounds)

| Chỉ số (tại 2.000 rounds) | Thuật toán | Seed 42 (`26` 1-hop) | Seed 101 (`22` 1-hop) | Seed 2024 (`14` 1-hop) | Mean ± Sample Std ($N = 3$) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **FND (round)** | Minimum-Hop | 101 | 104 | 103 | $102,7 \pm 1,5$ |
| | **LB-ECMHR** | **1.026** | **708** | **711** | **$815,0 \pm 182,7$** ($\times 7,94$) |
| **Func50 (round)** | Minimum-Hop | 1.111 | 791 | 714 | $872,0 \pm 210,5$ |
| | **LB-ECMHR** | 1.090 | 689 | 709 | $829,3 \pm 226,0$ |
| **Nút sống tại R2000** | Minimum-Hop | 393 | 445 | 459 | $432,3 \pm 34,8$ |
| | **LB-ECMHR** | **413** | **467** | **463** | **$447,7 \pm 30,1$** |
| **Delivered Packets** | Minimum-Hop | 531.502 | 392.582 | 357.197 | $427.094 \pm 92.135$ |
| | **LB-ECMHR** | **554.809** | 357.312 | **365.272** | $425.798 \pm 111.798$ |
| **Hiệu suất năng lượng (bit/J)** | Minimum-Hop | 51.101,7 | 46.810,3 | 45.387,2 | $47.766,4 \pm 2.974,8$ |
| | **LB-ECMHR** | **54.108,9** | 46.224,8 | **46.358,5** | **$48.897,4 \pm 4.513,8$** |
| **Peak Relay Load 1-hop (gói)** | Minimum-Hop | 93.778 | 48.519 | 90.849 | $77.715 \pm 25.327$ |
| | **LB-ECMHR** | **44.633** | **29.757** | 91.719 | **$55.370 \pm 32.346$** |
| **Relay Load CV (tập 1-hop)** | Minimum-Hop | 0,9506 | 0,6829 | 0,9588 | $0,8641 \pm 0,1570$ |
| | **LB-ECMHR** | **0,5719** | **0,4384** | **0,9240** | **$0,6448 \pm 0,2509$** |

Kết quả 3 seeds trong **Bảng 4.3** mang lại hai nhận định khoa học quan trọng và trung thực:
1. **Lợi ích ổn định về bảo vệ nút sống sớm và san tải trung bình:** Trên cả 3 topology ngẫu nhiên, **LB-ECMHR** đều kéo dài **FND** gấp **$6,8\times - 10,2\times$** ($815,0 \pm 182,7$ so với $102,7 \pm 1,5$), cải thiện số nút còn sống tại R2000 ($447,7$ vs $432,3$), giảm $CV_{1\text{-hop}}$ trên cả 3 seed ($0,6448$ vs $0,8641$) và nâng hiệu suất năng lượng trung bình ($48.897,4$ vs $47.766,4\text{ bit/J}$).
2. **Tính nhạy cảm với mật độ nút cổ chai 1-hop quanh Sink:** Khác với `Seed 42` (26 nút 1-hop) và `Seed 101` (22 nút 1-hop), ở `Seed 2024` vùng 1-hop chỉ có **14 nút** nên cấu trúc nút cổ chai cực hẹp khiến một nút cửa ngõ vẫn phải gánh $\sim 91\text{ nghìn}$ gói (`Peak = 91.719`, `CV_1hop = 0,9240`), còn ở `Seed 101` việc giữ ngưỡng $\alpha = 0,20$ làm $357.312$ gói được giao (thấp hơn nhẹ so với $392.582$ của MH vì nút 1-hop ít hơn nên bước sang vùng khóa năng lượng sớm hơn tại Round $689$). Với kích thước mẫu $N = 3$ seeds, nghiên cứu mới xác nhận xu hướng cải thiện bước đầu về `FND` và cân bằng tải 1-hop, đồng thời chỉ rõ hiệu quả tuyệt đối phụ thuộc mạnh vào hình học vành đai quanh Sink.

## 4.4. Phân tích chuyên sâu Energy Hole, bóc tách EC-only và cân bằng tải chuyển tiếp

### 4.4.1. Phân bố Energy Hole theo khoảng cách tới Sink

Để đánh giá công bằng hiện tượng *Energy Hole* mà không bị nhiễu bởi độ dài thời gian chạy khác nhau, **Hình 4.6** thực hiện so sánh trực tiếp năng lượng còn lại của 500 cảm biến theo khoảng cách tới Sink tại **cùng số round** (`Round 101`, `Round 1.000`, `Round 2.000`) trước khi đối chiếu thêm tại các cột mốc `FND` và `HND` (có ghi chú rõ số round).

![Hình 4.6: Phân tích Energy Hole theo khoảng cách tới Sink](figures/lean_fig6_energy_hole.png)  
*Hình 4.6. Năng lượng còn lại của 500 cảm biến theo khoảng cách tới Sink (vùng tô hồng là vành đai 1-hop R ≤ 250 m): (a) Cùng Round 101; (b) Cùng Round 1.000; (c) Cùng Round 2.000; (d) So sánh đường trung bình tại các mốc FND và HND.*

Quan sát bốn đồ thị trong **Hình 4.6** cho thấy diễn biến hình thành *Energy Hole* hết sức sinh động:
- Tại **cùng Round 101** (**Hình 4.6(a)**), `Minimum-Hop` đã xuất hiện nút chết đầu tiên về $0\text{ J}$ trong vùng $d \le 250\text{ m}$ cùng nhiều điểm xanh/đỏ phân tán thấp ở vùng cận Sink, trong khi đường trung bình vùng ngoài vẫn sát $19,6\text{ J}$.
- Tại **cùng Round 1.000** (**Hình 4.6(b)**), trong khi `Minimum-Hop` đã có $77$ nút về $0\text{ J}$ nằm dải từ $150\text{ m}$ tới $550\text{ m}$, thì `LB-ECMHR` vẫn bảo toàn $500/500$ nút sống với mức năng lượng trung bình trong vùng $200 - 400\text{ m}$ đồng đều sát phía dưới ngưỡng $4,0\text{ J}$ ($\sim 2,0\text{ J}$) nhờ cơ chế dự phòng mềm khai thác đều các nút thay vì để một số nút chết hẳn còn nút khác dư thừa ở $15 - 17\text{ J}$ như đồ thị chấm đỏ của Minimum-Hop.
- Tại **cùng Round 2.000** (**Hình 4.6(c)**), rõ ràng **Energy Hole vẫn tồn tại ở cả hai giao thức** vì Sink đứng yên tại tâm: đường trung bình ở vùng $200 - 400\text{ m}$ rơi xuống gần $0 - 3\text{ J}$ trong khi các nút ngoài $1.000\text{ m}$ vẫn còn $13 - 14\text{ J}$. Tuy vậy, tại dải $600 - 1.000\text{ m}$ và tổng số nút sống ($413$ vs $393$), `LB-ECMHR` duy trì mật độ năng lượng phân bổ phẳng và giữ được nhiều nút sống hơn.
- Tại **Hình 4.6(d)**, đường đứt nét ở mốc **HND** (`r = 8.132` vs `r = 8.231`) gần như trùng khít nhau sát $0 - 1,8\text{ J}$, xác nhận lại một lần nữa rằng sau Round $2.000$ toàn bộ phần năng lượng dư ở ngoại vi đều bị $E_{basal} = 0,002\text{ J/round}$ rút cạn đồng đều như nhau.

### 4.4.2. Thí nghiệm bóc tách đóng góp cân bằng tải: EC-only vs LB-ECMHR

Để trả lời câu hỏi khoa học cốt lõi: *"Mức cải thiện đến từ cơ chế cân bằng tải hay chủ yếu nhờ ngưỡng bảo vệ năng lượng?"*, **Bảng 4.4** và **Hình 4.7** đối chiếu song song ba cấu hình `Minimum-Hop`, `EC-only` và `LB-ECMHR` trên cùng `Seed 42` tại Round $1.000$ và Round $2.000$.

**Bảng 4.4.** Thí nghiệm bóc tách đóng góp cân bằng tải (`Seed 42`, cửa sổ 1.000 và 2.000 rounds)

| Cấu hình (`Seed 42`) | Thời điểm đo | FND / Func50 | Nút sống | Delivered Packets | Năng lượng Radio (J) | Hiệu suất (bit/J) | Peak Load 1-hop | CV 1-hop (26 nút) | CV toàn mạng (500 nút) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Minimum-Hop** | R1.000 | 101 / — | 423 | 475.923 | 3.066,89 | 60.633,2 | 89.178 | 1,0200 | 1,9330 |
| **EC-only** (tắt LB) | R1.000 | Chưa / — | **500** | **500.000** | 3.138,70 | 61.855,1 | 48.690 | 0,6721 | 1,5593 |
| **LB-ECMHR** | R1.000 | Chưa / — | **500** | **500.000** | **3.052,14** | **63.176,4** | **38.418** | **0,5205** | **1,5253** |
| **Minimum-Hop** | R2.000 | 101 / 1.111 | 393 | 531.502 | 3.576,59 | 51.101,7 | 93.778 | 0,9506 | 1,7364 |
| **EC-only** (tắt LB) | R2.000 | **1.044 / 1.118** | 407 | **575.711** | 3.571,60 | **54.199,8** | 57.766 | 0,7241 | 1,5669 |
| **LB-ECMHR** | R2.000 | 1.026 / 1.090 | **413** | 554.809 | **3.379,92** | 54.108,9 | **44.633** | **0,5719** | **1,5278** |

![Hình 4.7: Phân tích cân bằng tải chuyển tiếp - Minimum-Hop, EC-only và LB-ECMHR](figures/lean_fig7_relay_load_balancing.png)  
*Hình 4.7. So sánh phân bố tải chuyển tiếp trên Seed 42: (a) Phân bố tải trên tập cố định 26 nút vùng 1-hop tại Round 2.000; (b) Đỉnh tải chuyển tiếp cực đại (Peak Relay Load) tại Round 1.000 và Round 2.000; (c) Relay Load CV trên tập 26 nút 1-hop và toàn bộ 500 nút tại Round 2.000.*

Kết hợp số liệu ở **Bảng 4.4** và đồ thị **Hình 4.7**, có thể tách bạch rạch ròi đóng góp của từng cơ chế:
1. **Đóng góp của chính sách bảo vệ năng lượng hai giai đoạn (`EC-only` vs `Minimum-Hop`):** Chỉ riêng việc áp dụng ngưỡng bảo vệ $\alpha = 0,20$, dự phòng mềm $\alpha_{soft} = 0,02$ và tie-break theo năng lượng nút cổ chai đã đủ kéo **FND** từ $101$ lên **$1.044$**, giữ $500/500$ nút tới Round $1.000$ và hạ đỉnh tải 1-hop từ $93.778$ xuống $57.766$ gói.
2. **Đóng góp riêng của nhóm cơ chế cân bằng tải (`LB-ECMHR` vs `EC-only`):** Khi bật theo dõi tải trượt $W=24$, trễ kép *hysteresis* và đi vòng $\Delta H = 1$, **LB-ECMHR** giảm tiếp **Peak Relay Load 1-hop thêm $-21,1\%$ tại Round 1.000** ($38.418$ vs $48.690$) và **$-22,7\%$ tại Round 2.000** ($44.633$ vs $57.766$; tức giảm **$-52,4\%$** so với Minimum-Hop), đồng thời ép hệ số biến thiên tải trên tập cố định 26 nút 1-hop (**Hình 4.7(a, c)**) giảm từ $0,7241$ (`EC-only`) xuống chỉ còn **$0,5719$** (**$-21,0\%$** so với `EC-only` và **$-39,8\%$** so với `Minimum-Hop`). Trên **Hình 4.7(a)**, đường tải 1-hop của LB-ECMHR phẳng rõ rệt nhất và không còn bất kỳ nút nào có tải $= 0$ hay vọt đỉnh $> 45.000$ gói. Ngoài ra, ở Round 1.000 với cùng $500.000$ gói tin giao được, `LB-ECMHR` còn tiêu tốn ít năng lượng vô tuyến hơn `EC-only` ($3.052,14\text{ J}$ vs $3.138,70\text{ J}$).
3. **Đánh đổi nhỏ ở giai đoạn suy giảm (`R1.090 - R2.000`):** Tại Round 2.000, `EC-only` giao được $575.711$ gói (cao hơn $554.809$ của `LB-ECMHR`) và giữ `Func50 = 1.118` (so với $1.090$), vì $12.646$ gói đi vòng $\Delta H = 1$ của LB-ECMHR làm nhóm nút 1-hop/2-hop tiêu thụ năng lượng đồng đều hơn và vượt ngưỡng cắt Giai đoạn 2 sớm hơn $28$ rounds. Dù vậy, LB-ECMHR vẫn giữ được nhiều nút sống hơn ở Round 2.000 ($413$ vs $407$), dùng ít năng lượng radio hơn ($3.379,92\text{ J}$ vs $3.571,60\text{ J}$) và có mức phân tải đồng đều nhất trong cả ba cấu hình.

## 4.5. Đánh giá chi phí thực nghiệm của cơ chế mã hóa AES-128-CCM-8

**Bảng 4.5** và **Hình 4.8** trình bày kết quả đối chứng có kiểm soát giữa `Plaintext` ($64\text{ B}$) và `AES-128-CCM-8` ($72\text{ B}$) trong 50 rounds ($25.000$ gói tin) trên mạng 500 nút dùng định tuyến `LB-ECMHR` và năng lượng nền chính thức $E_{basal} = 0,002\text{ J/node/round}$.

**Bảng 4.5.** Kết quả đối chứng chi phí bảo mật giữa Plaintext và AES-128-CCM-8 (Seed 42, LB-ECMHR, 50 rounds)

| Chỉ số đo đạc ($25.000$ gói tin, $E_{basal} = 0,002\text{ J/r}$) | Chế độ Plaintext | Chế độ AES-128-CCM-8 | Chênh lệch (Overhead) |
| :--- | :---: | :---: | :---: |
| **Payload mô hình truyền sóng vô tuyến** | $64\text{ bytes}$ ($512\text{ bits}$) | $72\text{ bytes}$ ($576\text{ bits}$) | **+$8\text{ bytes}$ (+$12,50\%$)** |
| **Trường dữ liệu mã hóa / AAD** | Không | `float32` $4\text{ B} \to 12\text{ B}$ `ciphertext`; AAD $12\text{ B}$ (không cộng vào radio) | Nonce $13\text{ B}$ tái tạo $0\text{ B}$ overhead |
| **Gói giao thành công / PDR / Lỗi xác thực** | $25.000$ / $100,00\%$ / $0$ | $25.000$ / $100,00\%$ / **$0$** | **$0$ sai khác ($0$ lỗi giải mã)** |
| **Số chặng (Hop) trung bình** | $4,0096$ hops | $4,0096$ hops | $0,00$ (tuyến không đổi trong 50r) |
| **Năng lượng vô tuyến (`Radio Energy`)** | $150,3941\text{ J}$ | $169,1934\text{ J}$ | **+$18,7993\text{ J}$ (+$12,50\%$)** |
| **Năng lượng nền (`Basal Energy`)** | $50,0000\text{ J}$ | $50,0000\text{ J}$ | $0,0000\text{ J}$ ($0,00\%$) |
| **Năng lượng CPU mật mã (`Crypto CPU`)** | $0,0000\text{ J}$ | **$0,000360\text{ J}$** ($0,3600\text{ mJ}$) | **$\sim 14,4\text{ nJ/gói}$ ($\sim 0,00016\%$ tổng E)** |
| **Tổng năng lượng toàn mạng (`Total Energy`)** | $200,3941\text{ J}$ | $219,1937\text{ J}$ | **+$18,7996\text{ J}$ (+$9,38\%$)** |
| **Độ trễ đầu-cuối trung bình (`E2E Delay`)** | $12,2239\text{ ms}$ | $13,3102\text{ ms}$ | **+$1,0863\text{ ms}$ (+$8,89\%$)** |
| *(trong đó thời gian xử lý Enc+Dec tại CPU)* | *$0,0000\text{ ms}$* | *$0,0599\text{ ms/gói}$* | *Chiếm $\sim 5,5\%$ phần độ trễ tăng thêm* |

![Hình 4.8: Chi phí thực nghiệm AES-128-CCM-8 so với Plaintext](figures/lean_fig8_aes_ccm_overhead.png)  
*Hình 4.8. Đối chứng Plaintext (64 B) và AES-128-CCM-8 (72 B + AAD 12 B) trong 50 rounds (Seed 42, LB-ECMHR, $E_{basal} = 0,002\text{ J/round}$): (a) Phân rã năng lượng; (b) Phân rã độ trễ đầu-cuối và PDR.*

Từ **Bảng 4.5** và **Hình 4.8**, có thể rút ra ba kết luận định lượng quan trọng:
1. **Chi phí truyền thông vô tuyến khớp lý thuyết $100\%$:** Gắn thêm thẻ xác thực $8\text{ bytes}$ vào tải trọng $64\text{ bytes}$ làm tăng năng lượng vô tuyến đúng **+$12,50\%$** (từ $150,39\text{ J}$ lên $169,19\text{ J}$) do $E_{TX}$ và $E_{RX}$ đều tỷ lệ tuyến tính với độ dài bit $k$. Tuy nhiên, khi đặt trong mô hình có **năng lượng nền $E_{basal} = 0,002\text{ J/round}$** ($50,00\text{ J}$ cố định ở cả hai chế độ), mức tăng trên **tổng năng lượng toàn mạng** chỉ còn **+$9,38\%$** ($219,19\text{ J}$ so với $200,39\text{ J}$). Nếu cộng thêm $12\text{ bytes}$ header vào năng lượng radio trong thực tế lớp MAC/PHY, phần tăng radio sẽ lớn hơn theo tỷ lệ độ dài khung vật lý; vì vậy báo cáo tách bạch rõ phần đóng gói logic đang mô hình hóa ($64\text{ B} \to 72\text{ B}$).
2. **Chi phí CPU mật mã không đáng kể:** Nhờ kiến trúc *End-to-End* (relay chuyển tiếp trong suốt không giải mã), tổng năng lượng CPU mật mã cho toàn bộ $25.000$ gói tin chỉ đạt **$0,3600\text{ mJ}$** ($\approx 0,00016\%$ tổng tiêu thụ năng lượng), nhỏ hơn tới $5$ bậc độ lớn so với chi phí phát sóng vô tuyến.
3. **Độ trễ đầu-cuối tăng nhẹ và bảo toàn toàn vẹn:** Độ trễ trung bình tăng thêm **+$1,086\text{ ms}$ (+$8,89\%$)** lên $13,310\text{ ms}$, hoàn toàn nằm gọn trong biên độ cho phép của ứng dụng quan trắc môi trường chu kỳ 1 giờ/mẫu, trong khi giữ nguyên **PDR = $100,00\%$** và chặn $100\%$ gói tin giả mạo nhờ xác thực AAD 12-byte.

## 4.6. Đánh giá chất lượng thu thập dữ liệu môi trường, nội suy IDW và chỉ số ELQI

### 4.6.1. Ảnh hưởng của giao thức định tuyến đến sản lượng mẫu theo loại cảm biến và vùng khoảng cách

Sự suy giảm kết nối do *Energy Hole* tác động trực tiếp đến tính đầy đủ của 5 nhóm dữ liệu quan trắc thu nhận tại Sink. **Hình 4.9** phân tích sản lượng mẫu giao thành công trên từng loại cảm biến xuyên suốt toàn vòng đời ($0 \to \text{LND}$) và diễn biến tỷ lệ nhận tin theo 4 vùng khoảng cách địa lý dưới cấu hình chính thức ($E_{basal} = 0,002\text{ J/round}$).

![Hình 4.9: Ảnh hưởng của định tuyến đến thu thập dữ liệu môi trường theo loại cảm biến và cự ly](figures/hinh_4_2_network_env_impact.png)  
*Hình 4.9. Ảnh hưởng của giao thức định tuyến đến thu thập dữ liệu môi trường (Seed 42, $E_0 = 20,0\text{ J}$, $R = 250\text{ m}$, $E_{basal} = 0,002\text{ J/round}$): (A) Tổng mẫu nhận toàn vòng đời trên 5 loại cảm biến; (B) Tỷ lệ đáp ứng lịch quan trắc theo cự ly ở giai đoạn tích cực R1–1.000 (tính cả nút chết); (C) Suy giảm theo cự ly khi bước vào Energy Hole R1.001–2.000 và R2.001–LND.*

Từ kết quả định lượng trên **Hình 4.9**, trong toàn bộ vòng đời ở Đồ thị (A), `LB-ECMHR` chuyển thành công tổng cộng **$589.784$ mẫu đo** (gồm Nhiệt độ $138.456$; Độ ẩm $109.361$; Bụi $\text{PM}_{2.5}$ $109.236$; Gió $116.680$; Chất lượng nước $116.051$ mẫu), cao hơn **+$7.128$ mẫu (+$1,22\%$)** so với `Minimum-Hop` ($582.656$ mẫu) — trong đó đặc biệt cải thiện ở nhóm độ ẩm (+$7.272$ mẫu) và chất lượng nước (+$6.082$ mẫu) vốn có mật độ nút phụ thuộc nhiều vào chuyển tiếp đa chặng ở vòng ngoài. Ở Đồ thị (B), khi đánh giá bằng **tỷ lệ đáp ứng lịch quan trắc theo cự ly** (*Scheduled Delivery Ratio*, tính trên tổng số nút ban đầu trong từng vùng ở $1.000$ rounds đầu), sự khác biệt do *Energy Hole* hiện ra rất rõ nét: `LB-ECMHR` giữ trọn **$100,0\%$** trên cả 4 vùng địa lý với toàn bộ $500/500$ nút đều sống ($500.000$ mẫu thu được), trong khi `Minimum-Hop` bị hụt mạnh ngay tại vùng cận Sink **`<300m` chỉ còn $77,21\%$** (trên 38 nút) và vùng trung tâm **`300–600m` còn $87,37\%$** (trên 97 nút), còn vùng ngoại vi `600–1000m` ($98,73\%$) và vùng biên `>1000m` ($99,98\%$) ít bị chết nút hơn — tổng cộng mất $77$ nút chết và hụt $24.077$ bản ghi không gian ($475.923$ mẫu). Sang Đồ thị (C), ở giai đoạn phân mảnh *Energy Hole* (Rounds $1.001 - 2.000$), các cảm biến vùng cận Sink ($< 300\text{ m}$) vẫn giữ được tỷ lệ gửi tin trực tiếp rất cao (**$99,30\%$** ở LB-ECMHR và $92,78\%$ ở Minimum-Hop), nhưng các vùng từ $300\text{ m}$ trở ra tụt mạnh xuống mức $8,97\% - 14,54\%$ và về $0,00\%$ ở giai đoạn hậu phân mảnh (sau Round $2.000$). Kết quả này cho thấy với Sink cố định, giá trị cốt lõi của định tuyến cân bằng tải nằm ở việc kéo dài tối đa thời gian thu thập đồng bộ trên toàn diện tích trước khi vòng 1-hop kiệt quệ.

### 4.6.2. Tác động kép của định tuyến và AES-128-CCM-8 đến chỉ số ELQI và độ phủ quan trắc

Nhằm kiểm chứng sự liên kết giữa bảo mật, định tuyến và khả năng duy trì bản đồ ELQI dài hạn, hệ thống chạy kịch bản tích hợp `2.500 rounds` khi bật đồng thời **`AES-128-CCM-8` ($72\text{ B}$)** và năng lượng nền **$0,002\text{ J/round}$** cho cả `Minimum-Hop` và `LB-ECMHR`. Kết quả được tổng hợp trong **Bảng 4.6** và trực quan hóa ở **Hình 4.10**.

**Bảng 4.6.** Tổng hợp tác động của định tuyến và AES-128-CCM-8 đến chất lượng quan trắc ELQI qua 2.500 rounds ($E_{basal} = 0,002\text{ J/round}$)

| Chỉ số đánh giá tích hợp (`2.500 rounds`, `72 B AES-CCM`) | Minimum-Hop + AES | LB-ECMHR + AES | Nhận xét tác động |
| :--- | :---: | :---: | :--- |
| **Vòng có nút chết đầu tiên (FND)** | Round $90$ | **Round $926$** | LB trì hoãn FND **gấp $10,29\times$** ngay cả khi bật AES |
| **Vòng mất $50\%$ kết nối chức năng (`Func50`)** | Round $996$ | Round $981$ | Giảm $\sim 10\%$ so với Plaintext do $+8\text{ B}$ tag |
| **Tổng mẫu đo hợp lệ thu được tại Sink** | $484.123$ gói | **$504.769$ gói** | LB thu thêm **+$20.646$ gói (+$4,26\%$)** không lỗi xác thực |
| **Vòng cuối cùng còn $100/100$ phân khu đủ tin cậy** | Round $1.000$ | Round $975$ | Nhờ cửa sổ độ tươi 6h trước ngưỡng cắt |
| **Vòng đầu tiên độ phủ tin cậy giảm $< 50\%$ bản đồ** | Round $1.025$ | Round $1.000$ | Suy giảm tập trung sau khi vành đai 1-hop cạn pin |
| **Độ phủ tin cậy ở Round $1.025$–$1.075$** | $0,0\%$ (mù vùng ngoài) | **$8,0\% - 14,0\%$** | LB giữ thêm vùng trung tâm qua đỉnh ô nhiễm ngắn |

![Hình 4.10: Tác động kép của định tuyến và AES-128-CCM-8 đến ELQI và độ phủ quan trắc](figures/hinh_4_3_elqi_routing_impact_way1.png)  
*Hình 4.10. Đánh giá tác động của định tuyến và AES-128-CCM-8 (72 B, $E_{basal} = 0,002\text{ J/round}$) qua 2.500 rounds: (A) Điểm ELQI TB vùng tin cậy; (B–C) ELQI vùng gần (<400m) vs xa (>800m); (D) Tỷ lệ phân khu đạt chuẩn tin cậy ($C \ge 0,45$).*

Quan sát **Bảng 4.6** và **Hình 4.10**, việc kích hoạt `AES-128-CCM-8` (tăng tải trọng truyền sóng $+12,5\%$) làm thời điểm `FND` dịch chuyển tỷ lệ thuận khoảng $10\% - 11\%$ từ Round $101$ về **Round $90$** ở `Minimum-Hop` và từ Round $1.026$ về **Round $926$** ở `LB-ECMHR`. Trong toàn bộ $\sim 975$ rounds đầu tiên (**Hình 4.10(A–C)**), điểm ELQI trung bình vùng gần Sink ($< 400\text{ m}$) và vùng xa Sink ($> 800\text{ m}$) cùng dao động đồng bộ trong khoảng $72 - 89$ điểm theo diễn biến ngày–đêm và đợt ô nhiễm định kỳ, không có sai lệch đo lường do rớt gói. Tại **Hình 4.10(D)**, sau mốc $975$ rounds, vì toàn bộ 26 nút 1-hop của `LB-ECMHR` được san tải đồng đều nên chúng đồng loạt bước qua ngưỡng cắt dự phòng quanh Round $981 - 1.000$, khiến tỷ lệ phân khu đủ tin cậy rơi qua ngưỡng $50\%$ tại Round $1.000$ (nhưng vẫn giữ được $8\% - 14\%$ vùng trung tâm thêm $75$ rounds so với cú rơi thẳng về $0\%$ tại Round $1.025$ của `Minimum-Hop`), đồng thời thu được tổng cộng nhiều hơn **+$20.646$ mẫu đo xác thực** ($504.769$ vs $484.123$ mẫu).

### 4.6.3. Kết quả nội suy không gian IDW 5 thông số môi trường và chuỗi thời gian 8 ngày tại Sink

Trên kịch bản quan trắc kéo dài `192 rounds` ($8\text{ ngày mô phỏng}$ liên tục, bật `LB-ECMHR + AES-128-CCM-8` và $E_{basal} = 0,002\text{ J/round}$), toàn bộ $96.000$ gói tin sinh ra đều vượt qua xác thực mật mã và đến Sink thành công (**PDR = $100,0\%$**, $0$ lỗi `CRYPTO_AUTH_FAILED`, tiêu thụ $649,56\text{ J}$ radio và $192,00\text{ J}$ basal). **Hình 4.11** trình bày 5 bản đồ nhiệt nội suy không gian IDW ($p = 2$, lưới $70 \times 70$) tại thời điểm Round $192$, còn **Hình 4.12** theo dõi chuỗi thời gian $192$ giờ của cả 5 chỉ số thu nhận tại Sink.

![Hình 4.11: Bản đồ nhiệt nội suy không gian IDW 5 chỉ số môi trường tại Sink](figures/hinh_4_5_env_5_heatmaps.png)  
*Hình 4.11. Kết quả nội suy không gian IDW trên lưới 70×70 cho 5 thông số môi trường (Nhiệt độ, Độ ẩm, PM2.5, Gió, Chất lượng nước) tại Round 192 trên cấu hình 0,002 J/round.*

Qua **Hình 4.11**, thuật toán IDW tái hiện rõ nét cấu trúc không gian của khu vực $2.000 \times 2.000\text{ m}$ tại Round 192:
- **Nhiệt độ** dao động từ **$26,86^\circ\text{C}$ đến $32,39^\circ\text{C}$** (trung bình **$29,20^\circ\text{C}$**), nổi bật vùng đảo nhiệt đô thị phía Đông Nam $(1400, 660)$ và vùng mát hơn tại công viên cây xanh Tây Bắc $(800, 1500)$.
- **Độ ẩm** phân bố nghịch chiều trong khoảng **$62,78\% - 82,23\%$** (trung bình **$70,41\%$**), đạt cực đại ở vùng cây xanh mặt nước phía Bắc.
- **Bụi mịn $\text{PM}_{2.5}$** đạt đỉnh cục bộ **$73,84\,\mu\text{g/m}^3$** (tối thiểu $16,95$, trung bình $34,48\,\mu\text{g/m}^3$) ngay tại tâm khu công nghiệp phía Đông Bắc $(1560, 1360)$ và vệt giao thông phía Tây Nam.
- **Tốc độ gió** nằm trong dải **$1,17 - 3,60\text{ m/s}$** (trung bình **$2,62\text{ m/s}$**), phản ánh vùng khuất gió cục bộ gần trung tâm đô thị.
- **Chất lượng nguồn nước** đạt trung bình **$71,94$ điểm** nhưng sụt giảm mạnh xuống tới **$23,11$ điểm** (tối đa $89,14$) tại hai điểm xả thải công nghiệp ở phía Bắc bản đồ.

![Hình 4.12: Chuỗi thời gian 5 chỉ số môi trường thu nhận tại Sink qua 192 giờ](figures/hinh_4_9_env_5_timeseries.png)  
*Hình 4.12. Biến thiên chuỗi thời gian thực tế của 5 thông số môi trường thu nhận tại Sink qua 192 giờ (8 ngày liên tục, kèm dải phân vị P10–P90 toàn mạng).*

Quan sát **Hình 4.12**, chuỗi dữ liệu thu nhận tại Sink thể hiện trọn vẹn tính chân thực của mô hình chuỗi thời gian không gian – thời gian: giá trị trung bình nhiệt độ dao động nhịp nhàng theo chu kỳ ngày–đêm $24\text{ giờ}$ từ **$25,08^\circ\text{C}$** (02:00 sáng) lên **$34,20^\circ\text{C}$** (14:00 chiều), ngược pha chặt chẽ với độ ẩm ($59,67\% - 79,17\%$) và song hành với chu kỳ gió ($1,50 - 4,06\text{ m/s}$); nồng độ $\text{PM}_{2.5}$ ghi nhận hai xung giao thông sáng/chiều rõ rệt kết hợp đợt ô nhiễm giữa tuần khiến mức trung bình toàn mạng chạm đỉnh **$47,07\,\mu\text{g/m}^3$** quanh ngày thứ 3 – thứ 4 (dải phân vị $P_{90}$ vượt $75\,\mu\text{g/m}^3$), còn chất lượng nước giữ quanh **$69,49 - 70,68$ điểm** với độ trải rộng $P_{10} - P_{90}$ ổn định ($42 - 88$ điểm), chứng minh quá trình $\text{AR}(1)$ ($\rho = 0,72$) loại bỏ hiện tượng giật cục phi vật lý giữa các round liên tiếp.

### 4.6.4. Bản đồ ELQI 100 phân khu, xu hướng suy giảm tuần $\Delta\text{ELQI}$ và độ tin cậy dữ liệu

Từ 5 lớp bản đồ thành phần trên cấu hình chuẩn `0,002 J/round`, hệ thống tổng hợp theo bộ trọng số EPI (Bảng 2.4) để dựng đồng thời **bản đồ ELQI** (**Hình 4.13**), **bản đồ xu hướng suy giảm tuần $\Delta\text{ELQI}$** (**Hình 4.14**) và **bản đồ độ tin cậy dữ liệu nội suy** (**Hình 4.15**) trên toàn bộ 100 phân khu quản lý (`Z001`–`Z100`) tại Round 192.

![Hình 4.13: Bản đồ Chỉ số Chất lượng Sống ELQI 100 phân khu tại Round 192](figures/hinh_4_7_elqi_100_zones_fixed.png)  
*Hình 4.13. Bản đồ Chỉ số Chất lượng Môi trường Sống ELQI trên 100 phân khu (10×10 Zones, trọng số EPI) tái tạo tại Sink ở Round 192.*

Kết quả trên **Hình 4.13** cho thấy điểm ELQI toàn vùng tại Round 192 dao động từ **$76,74$ đến $94,25$ điểm** với giá trị trung bình đạt **$87,81$ điểm**. Ánh xạ theo 5 ngưỡng phân loại chuẩn (Bảng 2.5), có đúng **$95/100$ phân khu** đạt hạng **Rất tốt ($\ge 80$, màu xanh đậm)** và **$5/100$ phân khu** xếp mức **Tốt ($65 - 79,9$, màu xanh nhạt)** gồm `Z068` ($79,9$), `Z069` ($78,7$), `Z077` ($78,7$), `Z078` ($76,7$) và `Z079` ($78,5$), khu trú chính xác tại góc Đông Bắc nơi giao thoa giữa điểm nóng bụi mịn $\text{PM}_{2.5}$ khu công nghiệp và vùng suy giảm nguồn nước phía Bắc.

![Hình 4.14: Bản đồ xu hướng suy giảm chất lượng môi trường ΔELQI trên 100 phân khu](figures/hinh_4_6_degradation_map_fixed.png)  
*Hình 4.14. Bản đồ xu hướng suy giảm chất lượng môi trường ΔELQI trên 100 phân khu tại Round 192 (so sánh với 7 ngày trước - Round 24, lookback = 168 rounds).*

Đối chiếu lịch sử cách đúng 1 tuần tại **Hình 4.14** ($\text{ELQI}(192) - \text{ELQI}(24)$), giá trị $\Delta\text{ELQI}$ trên toàn bộ $100/100$ phân khu chỉ biến thiên nhẹ từ **$-0,69$ đến $+1,46$ điểm** do khác biệt nhiễu ngẫu nhiên $\text{AR}(1)$ tại cùng pha giờ trong ngày (`00:00` của ngày thứ 8 so với ngày thứ 1), không xuất hiện lỗi biên hay báo động giả (`WARNING`/`CRITICAL` chỉ kích hoạt khi $\Delta\text{ELQI} \le -8,0$ hoặc $-15,0$ điểm).

![Hình 4.15: Bản đồ mức độ tin cậy dữ liệu nội suy Confidence Map 100 phân khu](figures/hinh_4_8_confidence_map_fixed.png)  
*Hình 4.15. Bản đồ mức độ tin cậy dữ liệu nội suy (Confidence Map 10×10 Zones) trên 100 phân khu tại Round 192.*

Cuối cùng, **Hình 4.15** kiểm chứng tính vững chắc thống kê của các ước lượng ELQI nêu trên: chỉ số độ tin cậy dữ liệu trên toàn bộ $100/100$ phân khu đạt từ **$79,2\%$ đến $94,2\%$** (trung bình **$88,3\%$**, $0$ phân khu bị gắn cờ `DATA Alert`), vượt xa ngưỡng cảnh báo thiếu dữ liệu $45\%$. Trong đó các ô trung tâm có nhiều cảm biến trong bán kính hỗ trợ $450\text{ m}$ đạt $90\% - 94\%$, còn các ô góc rìa vẫn giữ mức $79\% - 85\%$. Sự kết hợp giữa **Hình 4.13**, **Hình 4.14** và **Hình 4.15** khẳng định hoàn chỉnh giá trị ứng dụng của hệ thống: chừng nào hạ tầng WSN dùng `LB-ECMHR` và `AES-128-CCM-8` còn duy trì vùng phủ toàn mạng (trong gần $1.000\text{ giờ}$ hoạt động), trạm Sink luôn tạo lập được bản đồ chất lượng sống ELQI xác thực, kịp thời và có độ tin cậy cao trên toàn vùng đô thị.

---

# CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 5.1. Kết luận khoa học

Nghiên cứu đã hoàn thành việc thiết kế, hiệu chỉnh mô hình năng lượng nền thực tế ($E_{basal} = 0,002\text{ J/nút/round}$), kiểm chứng tự động (`81/81 pytest passed`) và thực thi bộ thực nghiệm đối chứng tinh gọn đánh giá giao thức định tuyến **LB-ECMHR**, cơ chế bảo mật nhẹ **AES-128-CCM-8** và chuỗi xử lý dữ liệu môi trường **IDW/ELQI** trên WSN 500 nút. Bốn kết luận chính được rút ra từ số liệu thực chứng gồm:

1. **LB-ECMHR cải thiện mạnh mẽ độ bền giai đoạn hoạt động tích cực và cân bằng tải vùng 1-hop:** Trên cấu hình chuẩn (`Seed 42`), **LB-ECMHR** trì hoãn nút chết đầu tiên (**FND**) từ Round $101$ lên Round **$1.026$** (**gấp $10,16\times$**), giữ nguyên $500/500$ nút sống và $100\%$ lịch quan trắc trong $1.000$ round đầu, đồng thời giảm đỉnh tải 1-hop xuống **-$52,4\%$** ($44.633$ vs $93.778$ gói) và giảm hệ số biến thiên tải trên tập cố định 26 nút 1-hop xuống **-$39,8\%$** ($0,5719$ vs $0,9506$). Thí nghiệm kiểm chứng 3 seeds (`42, 101, 2024`) xác nhận xu hướng trì hoãn FND vượt trội ($815,0 \pm 182,7$ vs $102,7 \pm 1,5$), đồng thời bóc tách **EC-only** chứng minh cơ chế cân bằng tải + detour mang lại mức giảm thêm **-$22,7\%$ Peak Load** và **-$21,0\%$ $CV_{1\text{-hop}}$** so với việc chỉ bảo vệ ngưỡng năng lượng.
2. **Vai trò chi phối của năng lượng nền và giới hạn vật lý Sink tĩnh ở cuối vòng đời:** Dưới mô hình có $E_{basal} = 0,002\text{ J/round}$, các cột mốc muộn như **HND** ($8.231$ vs $8.132$), **TND** ($9.093$ vs $9.089$) và **LND** ($9.926$ vs $9.872$) hội tụ gần nhau giữa hai thuật toán vì phần lớn nút vùng ngoài sau khi bị cô lập đều cạn pin theo tốc độ nền đồng nhất ($64\% - 66\%$ tổng ngân sách năng lượng). Tương tự, **LB-ECMHR không xóa bỏ hoàn toàn hiện tượng Energy Hole** khi trạm Sink đứng yên tại tâm, mà phân tán đều tải qua vành đai 1-hop khiến thời điểm cắt ngưỡng chung (`Func50`) xảy ra tập trung quanh Round $1.090$.
3. **AES-128-CCM-8 đầu-cuối khả thi cao cho WSN quan trắc môi trường:** Việc gắn thẻ xác thực 8 bytes và AAD 12 bytes bảo đảm **PDR = $100,00\%$** ($0$ lỗi giải mã/xác thực), chi phí CPU mật mã chỉ $0,3600\text{ mJ}$ cho $25.000$ gói ($\sim 0,00016\%$ tổng năng lượng), mức tăng tổng năng lượng là **+$9,38\%$** (+$12,50\%$ riêng radio) và độ trễ đầu-cuối tăng **+$1,086\text{ ms}$ (+$8,89\%$)**.
4. **Hiệu năng mạng quyết định trực tiếp chất lượng nội suy không gian IDW và độ tin cậy bản đồ ELQI:** Trong $192$ giờ quan trắc (`LB-ECMHR + AES-128-CCM-8`, $E_{basal} = 0,002\text{ J/round}$), toàn bộ $96.000$ gói đều về Sink không lỗi xác thực, giúp tái tạo chính xác 5 lớp bản đồ IDW $70 \times 70$ và 100 phân khu ELQI (trung bình $87,81$ điểm, độ tin cậy $79,2\% - 94,2\%$, phát hiện đúng 5 phân khu `Tốt` quanh cụm công nghiệp Đông Bắc). Trên cửa sổ `2.500 rounds`, `LB-ECMHR + AES` thu được $504.769$ mẫu hợp lệ (**+$4,26\%$** so với `Minimum-Hop + AES`), trì hoãn `FND` từ Round $90$ lên **Round $926$ ($10,29\times$)** và bảo toàn vùng phủ tin cậy trung tâm $8\% - 14\%$ thêm $75$ rounds qua mốc phân mảnh `Round 1.000`.

## 5.2. Hạn chế của nghiên cứu và hướng phát triển tiếp theo

Báo cáo ghi nhận trung thực bốn giới hạn phạm vi của nghiên cứu hiện tại nhằm định hướng cải tiến trong tương lai:
1. **Mô hình kênh truyền và tầng MAC lý tưởng hóa:** Chưa mô phỏng xung đột gói tin (*MAC contention/CSMA-CA*), suy hao ngẫu nhiên theo thời gian hay cơ chế truyền lại khi mất gói. Hướng mở rộng kế tiếp là tích hợp mô hình nhiễu kênh và tỷ lệ lỗi bit (*BER*) phụ thuộc khoảng cách.
2. **Hạn chế hình học của Sink tĩnh:** Khi vành đai 1-hop có số lượng nút ít (như `Seed 2024` chỉ có 14 nút 1-hop), ngay cả định tuyến cân bằng tải cũng gặp trần nghẽn cổ chai. Việc triển khai **Mobile Sink** hoặc đa Sink sẽ giúp dịch chuyển điểm hội tụ và giải quyết triệt để vấn đề *Energy Hole*.
3. **Chưa tối ưu hóa tham số toàn cục và quy mô Monte Carlo lớn:** Bộ tham số của LB-ECMHR ($\alpha, W, \beta, \gamma, \Delta H$) được lựa chọn theo cơ sở thiết kế và kiểm chứng bước đầu trên 3 seeds; trong nghiên cứu tiếp theo cần phân tích độ nhạy đa chiều trên tập topology lớn hơn ($10 - 30$ seeds) và tối ưu hóa thích nghi theo mật độ vùng 1-hop.
4. **Cộng phần Header vào năng lượng vô tuyến lớp PHY và phân phối khóa động:** Thực nghiệm AES-128-CCM-8 hiện mới tính phần tăng $+8\text{ B}$ thẻ xác thực trên payload mô hình ($64\text{ B} \to 72\text{ B}$), chưa tính $12\text{ B}$ header vào phát sóng vật lý và đang sử dụng khóa đối xứng nạp sẵn; cần bổ sung cơ chế xoay vòng khóa định kỳ và chuẩn hóa mô hình khung vật lý đầy đủ.

---

## TÀI LIỆU THAM KHẢO

1. Akyildiz, I. F., Su, W., Sankarasubramaniam, Y., & Cayirci, E. (2002). Wireless sensor networks: a survey. *Computer Networks*, 38(4), 393–422.
2. Al-Karaki, J. N., & Kamal, A. E. (2004). Routing techniques in wireless sensor networks: a survey. *IEEE Wireless Communications*, 11(6), 6–28.
3. Block, S., Emerson, J. W., Esty, D. C., de Sherbinin, A., Wendling, Z. A., et al. (2024). *2024 Environmental Performance Index (EPI)*. New Haven, CT: Yale Center for Environmental Law & Policy.
4. Dworkin, M. (2004). *Recommendation for Block Cipher Modes of Operation: The CCM Mode for Authentication and Confidentiality* (NIST Special Publication 800-38C). National Institute of Standards and Technology.
5. Heinzelman, W. R., Chandrakasan, A., & Balakrishnan, H. (2000). Energy-efficient communication protocol for wireless microsensor networks. *Proceedings of the 33rd Annual Hawaii International Conference on System Sciences (HICSS)*, 1–10.
6. Heinzelman, W. B., Chandrakasan, A. P., & Balakrishnan, H. (2002). An application-specific protocol architecture for wireless microsensor networks. *IEEE Transactions on Wireless Communications*, 1(4), 660–670.
7. Li, J., & Heap, A. D. (2014). Spatial interpolation methods applied in the environmental sciences: A review. *Environmental Modelling & Software*, 53, 173–189.
8. Shepard, D. (1968). A two-dimensional interpolation function for irregularly-spaced data. *Proceedings of the 1968 23rd ACM National Conference*, 517–524.
9. Whiting, D., Housley, R., & Ferguson, N. (2003). *Counter with CBC-MAC (CCM)* (RFC 3610). Internet Engineering Task Force (IETF).
10. World Health Organization (WHO). (2021). *WHO Global Air Quality Guidelines*. Geneva: World Health Organization.
