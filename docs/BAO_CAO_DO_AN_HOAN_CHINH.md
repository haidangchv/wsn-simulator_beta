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

Chúng em xin đặc biệt trân trọng cảm ơn **TS. Trần Thanh Nam**, người đã tận tình hướng dẫn, góp ý sâu sắc về hướng tiếp cận khoa học cũng như phương pháp đánh giá thực nghiệm. Trong quá trình thực hiện dự án, những nhận xét và định hướng của thầy đã giúp chúng em nhận ra nhiều vấn đề kỹ thuật cốt lõi, hoàn thiện mô hình và nâng cao tính chặt chẽ cho toàn bộ báo cáo. Dù kiến thức và kinh nghiệm thực tế còn hạn chế, chúng em đã nỗ lực vận dụng tối đa khả năng của bản thân để hoàn thành đề tài một cách nghiêm túc và trung thực nhất. Chúng em rất mong tiếp tục nhận được những ý kiến đóng góp quý báu từ quý thầy cô để hoàn thiện hơn kỹ năng nghiên cứu của mình.

Kính chúc quý thầy cô luôn dồi dào sức khỏe và gặt hái nhiều thành công trên con đường giảng dạy, nghiên cứu khoa học và đào tạo thế hệ sinh viên ưu tú.

*TP. Hồ Chí Minh, ngày ... tháng ... năm 2026*  
**Tác giả**  
*(Ký tên và ghi rõ họ tên)*

| Nguyễn Hải Đăng | Tiêu Thế Bảo |
| :---: | :---: |

---

## LỜI CAM ĐOAN

**CÔNG TRÌNH ĐƯỢC HOÀN THÀNH TẠI TRƯỜNG ĐẠI HỌC TÔN ĐỨC THẮNG**

Chúng tôi xin cam đoan đây là công trình nghiên cứu của riêng chúng tôi dưới sự hướng dẫn khoa học của **TS. Trần Thanh Nam**. Các nội dung nghiên cứu, mã nguồn mô phỏng và số liệu thực nghiệm trong đề tài này là hoàn toàn trung thực và chưa từng được công bố dưới bất kỳ hình thức nào trước đây. Những nhận định, công thức và số liệu tham khảo từ các công trình nghiên cứu trước đó đều được trích dẫn và chú thích nguồn gốc rõ ràng trong phần Tài liệu tham khảo.

Nếu phát hiện có bất kỳ sự gian lận nào, chúng tôi xin hoàn toàn chịu trách nhiệm về nội dung Dự án của mình. Trường Đại học Tôn Đức Thắng không liên quan đến những vi phạm tác quyền, bản quyền do chúng tôi gây ra trong quá trình thực hiện (nếu có).

*TP. Hồ Chí Minh, ngày ... tháng ... năm 2026*  
**Tác giả**  
*(Ký tên và ghi rõ họ tên)*

| Nguyễn Hải Đăng | Tiêu Thế Bảo |
| :---: | :---: |

---

## TÓM TẮT

Đề tài xây dựng mô hình mô phỏng mạng cảm biến không dây (WSN) gồm 500 nút cảm biến phân bố ngẫu nhiên trên khu vực đô thị $2.000 \times 2.000\text{ m}$ cùng một trạm thu trung tâm (Sink) đặt cố định tại tâm $(1000, 1000)$. Trọng tâm nghiên cứu của đề tài là phân tích hiệu năng giao thức định tuyến đa chặng **LB-ECMHR (*Load-Balanced Energy-Constrained Minimum-Hop Routing*)** nhằm khắc phục hiện tượng lỗ hổng năng lượng (*Energy Hole*) mà định tuyến đường ngắn nhất truyền thống (*Minimum-Hop*) thường gặp phải. LB-ECMHR được lựa chọn vì khả năng kết hợp đồng thời ngưỡng bảo vệ năng lượng relay ($\alpha = 0,20$, kèm cơ chế dự phòng mềm hai giai đoạn $\alpha_{soft} = 0,02$), theo dõi tải chuyển tiếp trong cửa sổ trượt có trễ kép (*hysteresis*) và giới hạn đường đi vòng ($\Delta H \le 1\text{ hop}$).

Bên cạnh tầng định tuyến, đề tài lựa chọn và tích hợp cơ chế mã hóa có xác thực nhẹ **AES-128-CCM-8** theo kiến trúc đầu-cuối (mã hóa tại cảm biến nguồn, chuyển tiếp trong suốt tại relay, xác thực 12-byte AAD và giải mã tại Sink với Nonce 13-byte tái tạo không tốn băng thông) nhằm bảo vệ tính bí mật và toàn vẹn dữ liệu quan trắc trước nguy cơ nghe lén hoặc sửa đổi gói tin. Toàn bộ dữ liệu thu thập hợp lệ tại Sink được nội suy không gian bằng thuật toán **IDW** ($p = 2$) và tổng hợp thành **Chỉ số Chất lượng Môi trường Sống (ELQI)** trên 100 phân khu theo bộ trọng số chuẩn hóa từ khung chỉ số EPI. Kết quả thực nghiệm trên cấu hình chuẩn ($E_0 = 20,0\text{ J}$, $R = 250\text{ m}$, gói tin $64\text{ bytes}$, khung 10.000 rounds) cho thấy LB-ECMHR trì hoãn thời điểm nút chết đầu tiên (FND) từ vòng 102 lên vòng **1.215** (gấp **11,9 lần**), giảm **54,1%** số nút chết cuối kỳ (45 so với 98 nút), tăng sản lượng dữ liệu giao thành công thêm **+4,5%** và nâng hiệu suất năng lượng lên **92.551,7 bit/J** (**+7,0%**), trong khi chi phí CPU cho mã hóa AES-128-CCM-8 chỉ tiêu tốn $0,36\text{ mJ}$ cho $25.000$ gói tin và giữ nguyên **PDR = 100%**.

---

## MỤC LỤC

- **CHƯƠNG 1. MỞ ĐẦU VÀ TỔNG QUAN ĐỀ TÀI**
  - 1.1. Đặt vấn đề
  - 1.2. Mục tiêu đề tài
  - 1.3. Phạm vi và giới hạn nghiên cứu
- **CHƯƠNG 2. CƠ SỞ LÝ THUYẾT**
  - 2.1. Mạng cảm biến không dây (WSN)
    - 2.1.1. Kiến trúc và các thành phần
    - 2.1.2. Đặc điểm và thách thức
    - 2.1.3. Vấn đề lỗ hổng năng lượng (Energy Hole)
  - 2.2. Mô hình năng lượng bậc nhất (First-Order Radio Model)
    - 2.2.1. Mô hình Heinzelman
    - 2.2.2. Trạng thái năng lượng nút cảm biến
  - 2.3. Định tuyến đa chặng trong WSN
    - 2.3.1. Đặc điểm định tuyến WSN
    - 2.3.2. Định tuyến Minimum-Hop (BFS)
    - 2.3.3. Giao thức đề xuất LB-ECMHR
  - 2.4. Đánh giá hiệu năng mạng
    - 2.4.1. Các chỉ số đánh giá hiệu năng
    - 2.4.2. Tuổi thọ mạng và hiện tượng phân mảnh
  - 2.5. Dữ liệu môi trường và nội suy không gian
    - 2.5.1. Sinh dữ liệu môi trường tổng hợp không gian – thời gian
    - 2.5.2. Thuật toán nội suy IDW (*Inverse Distance Weighting*)
    - 2.5.3. Bản đồ nhiệt (Heatmap)
  - 2.6. Chỉ số Chất lượng Môi trường Sống (ELQI)
    - 2.6.1. Chuẩn hóa chỉ số thành phần
    - 2.6.2. Công thức tổng hợp ELQI và trọng số EPI
    - 2.6.3. Phân loại chất lượng sống theo ELQI
    - 2.6.4. Phân vùng quản lý, độ tin cậy dữ liệu và đánh giá suy giảm
- **CHƯƠNG 3. MÔ HÌNH ĐỀ XUẤT**
  - 3.1. Kiến trúc tổng thể hệ thống
  - 3.2. Mô hình mạng và đồ thị láng giềng
    - 3.2.1. Triển khai nút mạng
    - 3.2.2. Đồ thị láng giềng (*Neighbor Graph*)
    - 3.2.3. Phân tích đặc trưng Topology mạng
  - 3.3. Cơ chế định tuyến LB-ECMHR
    - 3.3.1. Mục tiêu và dữ liệu đầu vào
    - 3.3.2. Ràng buộc năng lượng hai giai đoạn và trạng thái relay
    - 3.3.3. Đo tải chuyển tiếp và phát hiện quá tải có trễ kép
    - 3.3.4. Hai đồ thị định tuyến $G_E$ và $G_B$
    - 3.3.5. Giới hạn đường đi vòng và cơ chế dự phòng
    - 3.3.6. Quy trình thực hiện trong mỗi round mô phỏng
    - 3.3.7. Ví dụ minh họa và giới hạn của thuật toán
  - 3.4. Cơ chế mã hóa và giải mã gói tin nhẹ AES-128-CCM-8
    - 3.4.1. Nguyên tắc bảo vệ đầu-cuối và chuyển tiếp trong suốt
    - 3.4.2. Cấu trúc gói tin, Nonce 13-byte và AAD 12-byte
    - 3.4.3. Chi phí truyền thông, độ an toàn và kiểm thử tự động
  - 3.5. Quy trình xử lý dữ liệu môi trường (Environment Pipeline)
    - 3.5.1. Luồng xử lý 8 bước từ đo lường đến phân tích ELQI
    - 3.5.2. Mô hình hóa kịch bản biến thiên môi trường theo chu kỳ
- **CHƯƠNG 4. THỰC NGHIỆM VÀ ĐÁNH GIÁ**
  - 4.1. Môi trường và tham số thực nghiệm
  - 4.2. Kịch bản thực nghiệm và phân tích chuyên đề
    - 4.2.1. Thiết lập đối chứng giữa Minimum-Hop và LB-ECMHR
    - 4.2.2. Phân tích hiện tượng Energy Hole theo khoảng cách tới Sink
    - 4.2.3. Ảnh hưởng của định tuyến đến thu thập dữ liệu môi trường
    - 4.2.4. Tác động của định tuyến đến chỉ số ELQI và độ phủ quan trắc
    - 4.2.5. Đánh giá chi phí thực nghiệm của cơ chế mã hóa AES-128-CCM-8
  - 4.3. Kết quả thực nghiệm và thảo luận tổng hợp
    - 4.3.1. Bảng so sánh hiệu năng mạng tổng thể và phân bố bước nhảy
    - 4.3.2. Kết quả nội suy không gian, ELQI, suy giảm và độ tin cậy dữ liệu
    - 4.3.3. Ưu điểm của giao thức LB-ECMHR
    - 4.3.4. Hạn chế của giao thức LB-ECMHR
    - 4.3.5. Ưu điểm của cơ chế mã hóa AES-128-CCM-8
    - 4.3.6. Hạn chế của cơ chế mã hóa AES-128-CCM-8
- **CHƯƠNG 5. KẾT LUẬN**
  - 5.1. Tóm tắt các đóng góp chính
  - 5.2. Hướng phát triển trong tương lai
  - 5.3. Kết luận chung
- **TÀI LIỆU THAM KHẢO**

---

## DANH MỤC HÌNH VẼ

- **Hình 2.1.** Lưu đồ thuật toán tìm đường ngắn nhất Minimum-Hop (BFS).
- **Hình 2.2.** Biểu đồ cấu trúc trọng số Chỉ số Hiệu suất Môi trường (EPI).
- **Hình 3.1.** Mô hình Topology mạng WSN 500 nút trên khu vực $2000 \times 2000\text{ m}$ ($R = 250\text{ m}$, Seed 42).
- **Hình 3.2.** Minh họa tuyến định tuyến đa chặng LB-ECMHR từ Sensor 10 về Sink (`10 → 66 → 281 → 252 → 472 → SINK`).
- **Hình 3.3.** Minh họa cơ chế tránh nút quá tải và đi vòng có giới hạn ($\Delta H = 1\text{ hop}$) trong LB-ECMHR.
- **Hình 3.4.** Luồng xử lý dữ liệu môi trường 8 bước từ đo lường tại cảm biến đến phân tích ELQI tại Sink.
- **Hình 4.1.** Phân tích hiện tượng Energy Hole: Phân bố năng lượng còn lại theo khoảng cách tới Sink ($E_0 = 20,0\text{ J}$, $R = 250\text{ m}$).
- **Hình 4.2.** Ảnh hưởng của định tuyến đến thu thập dữ liệu môi trường theo loại cảm biến và vùng địa lý.
- **Hình 4.3.** Đánh giá tác động của định tuyến đến chỉ số ELQI và độ phủ quan trắc (2.500 rounds, bật AES-128-CCM-8).
- **Hình 4.4.** Chi phí kích thước gói tin và kết quả đối chứng thực nghiệm AES-128-CCM-8 trên mạng 500 nút (50 rounds).
- **Hình 4.5.** So sánh tỷ lệ phân phát gói tin thành công (PDR) theo 4 vùng khoảng cách địa lý.
- **Hình 4.6.** So sánh số gói tin sinh ra, số gói tin giao thành công theo round và phân bố số bước nhảy (Hop).
- **Hình 4.7.** Bản đồ nhiệt nội suy không gian IDW 5 chỉ số môi trường tại Sink (Round 192).
- **Hình 4.8.** Bản đồ Chỉ số Chất lượng Sống ELQI trên 100 phân khu quan trắc ($10 \times 10$ Zones, trọng số EPI).
- **Hình 4.9.** Bản đồ xu hướng suy giảm chất lượng môi trường $\Delta\text{ELQI}$ so với 7 ngày trước ($10 \times 10$ Zones).
- **Hình 4.10.** Bản đồ mức độ tin cậy dữ liệu nội suy (Confidence Map $10 \times 10$ Zones).
- **Hình 4.11.** Chuỗi thời gian 5 chỉ số môi trường thu nhận tại Sink trong 192 giờ liên tục (8 ngày mô phỏng).

---

## DANH MỤC BẢNG BIỂU

- **Bảng 2.1.** So sánh đặc tính vận hành cơ bản giữa Minimum-Hop và LB-ECMHR.
- **Bảng 2.2.** Định nghĩa các trạng thái năng lượng của nút cảm biến.
- **Bảng 2.3.** So sánh các tiêu chí thiết kế giữa Minimum-Hop và LB-ECMHR.
- **Bảng 2.4.** Các chỉ số đánh giá hiệu năng hệ thống mạng WSN.
- **Bảng 2.5.** Bảng quy đổi tỷ lệ trọng số chuẩn hóa từ khung EPI cho 5 loại cảm biến.
- **Bảng 2.6.** Thang phân loại mức độ chất lượng môi trường sống theo điểm ELQI.
- **Bảng 4.1.** Bộ tham số cấu hình hệ thống thực nghiệm.
- **Bảng 4.2.** Các chỉ số kỳ vọng khi sử dụng LB-ECMHR so với Minimum-Hop.
- **Bảng 4.3.** Kết quả đối chứng thực nghiệm giữa chế độ Plaintext và AES-128-CCM-8 (50 rounds).
- **Bảng 4.4.** Bảng tổng hợp so sánh hiệu năng mạng giữa Minimum-Hop và LB-ECMHR trên 10.000 rounds.

---

## DANH MỤC CÁC CHỮ VIẾT TẮT

| Chữ viết tắt | Tên đầy đủ tiếng Anh / Diễn giải |
| :--- | :--- |
| **AAD** | Additional Authenticated Data (Dữ liệu đi kèm được xác thực toàn vẹn) |
| **AES** | Advanced Encryption Standard (Chuẩn mã hóa tiên tiến) |
| **AI** | Artificial Intelligence (Trí tuệ nhân tạo) |
| **AR(1)** | Autoregressive Model of Order 1 (Mô hình tự hồi quy bậc nhất) |
| **BFS** | Breadth-First Search (Tìm kiếm theo chiều rộng) |
| **CBC-MAC** | Cipher Block Chaining Message Authentication Code |
| **CCM** | Counter with CBC-MAC (Chế độ mã hóa có xác thực AEAD) |
| **CPU** | Central Processing Unit (Bộ xử lý trung tâm) |
| **CSV** | Comma-Separated Values (Định dạng tệp dữ liệu dạng bảng) |
| **ELQI** | Environmental Living Quality Index (Chỉ số Chất lượng Môi trường Sống) |
| **EPI** | Environmental Performance Index (Chỉ số Hiệu suất Môi trường) |
| **FND** | First Node Dead (Vòng xuất hiện nút chết đầu tiên) |
| **GNN** | Graph Neural Network (Mạng nơ-ron đồ thị) |
| **GRU** | Gated Recurrent Unit (Đơn vị hồi quy có cổng) |
| **HND** | Half Nodes Dead (Vòng có 50% số nút đã chết) |
| **ID** | Identifier (Định danh nút) |
| **IDW** | Inverse Distance Weighting (Nội suy nghịch đảo khoảng cách có trọng số) |
| **IETF** | Internet Engineering Task Force |
| **IoT** | Internet of Things (Internet vạn vật) |
| **IP** | Internet Protocol (Giao thức liên mạng) |
| **LB-ECMHR** | Load-Balanced Energy-Constrained Minimum-Hop Routing |
| **LND** | Last Node Dead (Vòng mà toàn bộ nút mạng đã chết) |
| **LSTM** | Long Short-Term Memory (Mạng bộ nhớ ngắn-dài hạn) |
| **MAC** | Message Authentication Code (Mã xác thực thông điệp) |
| **NaN** | Not a Number (Giá trị khuyết dữ liệu) |
| **NIST** | National Institute of Standards and Technology |
| **PDR** | Packet Delivery Ratio (Tỷ lệ phân phát gói tin thành công) |
| **PM2.5** | Particulate Matter 2.5 (Bụi mịn có đường kính $\le 2,5\,\mu\text{m}$) |
| **QCVN** | Quy chuẩn kỹ thuật quốc gia |
| **Rx** | Receive / Reception (Thu nhận gói tin) |
| **TND** | Three-Quarter Nodes Dead (Vòng có 75% số nút đã chết) |
| **TSP** | Traveling Salesman Problem (Bài toán người du lịch) |
| **Tx** | Transmit / Transmission (Phát gói tin) |
| **WHO** | World Health Organization (Tổ chức Y tế Thế giới) |
| **WSN** | Wireless Sensor Network (Mạng cảm biến không dây) |

---

# CHƯƠNG 1. MỞ ĐẦU VÀ TỔNG QUAN ĐỀ TÀI

## 1.1. Đặt vấn đề

Mạng cảm biến không dây (WSN) ngày càng được ứng dụng rộng rãi trong giám sát thông minh ở các lĩnh vực môi trường, nông nghiệp, y tế và hạ tầng đô thị. Trong bài toán giám sát chất lượng môi trường đô thị, WSN cho phép triển khai hàng trăm nút cảm biến để thu thập liên tục các thông số như nhiệt độ, độ ẩm, nồng độ bụi mịn $\text{PM}_{2.5}$, tốc độ gió và chất lượng nguồn nước trên một khu vực rộng lớn. Do công suất phát vô tuyến bị giới hạn và các cảm biến vận hành bằng nguồn pin không thể thay thế thường xuyên, dữ liệu phải được chuyển tiếp đa chặng (*multi-hop*) qua các nút trung gian về trạm thu trung tâm (Sink). Trong mô hình thu thập dữ liệu tập trung (*Many-to-One*), những cảm biến nằm gần Sink phải gánh lưu lượng chuyển tiếp cho toàn bộ mạng nên cạn kiệt năng lượng sớm hơn nhiều so với các nút ở vùng ngoài. Hiện tượng này gọi là **lỗ hổng năng lượng (*Energy Hole*)**, gây đứt gãy đường truyền, cô lập các nút còn pin ở ngoại vi và làm suy giảm nghiêm trọng tuổi thọ mạng.

Để giải quyết bài toán trên, đề tài **lựa chọn nghiên cứu và đánh giá giao thức định tuyến đa chặng LB-ECMHR (*Load-Balanced Energy-Constrained Minimum-Hop Routing*)** thay vì chỉ sử dụng định tuyến đường ngắn nhất truyền thống (*Minimum-Hop*). Lý do lựa chọn là vì *Minimum-Hop* chỉ tối ưu số bước nhảy mà hoàn toàn bỏ qua dung lượng pin còn lại cũng như mật độ tải chuyển tiếp của nút trung gian, dẫn đến việc khai thác quá mức một số ít relay trục chính cận Sink. Trong khi đó, *LB-ECMHR* kết hợp đồng thời ngưỡng bảo vệ năng lượng của relay, cơ chế theo dõi tải chuyển tiếp trong cửa sổ trượt có trễ kép (*hysteresis*) và định tuyến đi vòng có giới hạn ($\Delta H \le 1\text{ hop}$). Cách tiếp cận này giúp phân tán tải đồng đều qua các nút láng giềng khỏe hơn mà không làm bùng nổ độ trễ, qua đó trì hoãn đáng kể thời điểm nút chết đầu tiên (FND), giảm tỷ lệ nút chết và duy trì tính liên tục của việc thu thập dữ liệu quan trắc trên diện rộng.

Song song với bài toán tối ưu năng lượng, các bản tin môi trường truyền qua kênh vô tuyến quảng bá rất dễ bị nghe lén hoặc sửa đổi giá trị trên đường truyền, làm sai lệch bản đồ cảnh báo ô nhiễm. Do tài nguyên tính toán và pin của cảm biến rất hạn chế, đề tài **lựa chọn tích hợp cơ chế mã hóa có xác thực nhẹ AES-128-CCM-8** theo kiến trúc **đầu-cuối (*End-to-End*)** thay cho các thuật toán mật mã khóa công khai (như RSA hay ECC vốn tiêu tốn nhiều năng lượng vi điều khiển) hoặc mã hóa từng chặng (*hop-by-hop* làm tiêu hao pin tại mọi relay trung gian). Giải pháp này chỉ mã hóa một lần tại cảm biến nguồn và giải mã xác thực một lần tại Sink với thẻ xác thực 8 byte cùng Nonce 13 byte tái tạo tất định (không tốn băng thông phát qua sóng vô tuyến), nhờ vậy vừa bảo đảm đồng thời tính bí mật và tính toàn vẹn dữ liệu, vừa triệt tiêu hoàn toàn chi phí tính toán mật mã tại các nút trung gian.

Cuối cùng, dữ liệu thô thu nhận được tại Sink cần được chuẩn hóa và tổng hợp thành thước đo trực quan để hỗ trợ đánh giá chất lượng sống theo từng khu vực. Vì vậy, đề tài **lựa chọn kết hợp thuật toán nội suy không gian IDW (*Inverse Distance Weighting*) và mô hình Chỉ số Chất lượng Môi trường Sống (ELQI)** gắn kèm chỉ số độ tin cậy dữ liệu (*Confidence Score*) trên 100 phân khu quản lý. Quy trình khép kín này cho phép định lượng rõ ràng mức độ ảnh hưởng của chất lượng định tuyến và bảo mật tầng mạng đến độ chính xác của công tác giám sát môi trường thực tế.

## 1.2. Mục tiêu đề tài

Đề tài tập trung thiết kế, cài đặt mô phỏng và đánh giá hiệu năng toàn diện một hệ thống WSN phục vụ giám sát môi trường với quy mô 500 nút cảm biến (gồm 5 nhóm: nhiệt độ, độ ẩm, bụi mịn $\text{PM}_{2.5}$, tốc độ gió và chất lượng nước, mỗi loại 100 nút) phân bố trên khu vực $2\text{ km} \times 2\text{ km}$. Các mục tiêu cụ thể gồm:

1. **Xây dựng mô hình mạng WSN và mô hình tiêu hao năng lượng bậc nhất (Heinzelman):** Tái hiện chính xác đặc trưng phân bố không gian, đồ thị liên thông láng giềng, sự suy giảm pin theo khoảng cách truyền $d$ và phân tách các trạng thái hoạt động của cảm biến (`ALIVE`, `LOW_ENERGY`, `DEAD`).
2. **Đánh giá hiệu năng giao thức đề xuất LB-ECMHR so với thuật toán đối chứng Minimum-Hop:** Đo lường định lượng thông qua bộ chỉ số tiêu chuẩn gồm tỷ lệ phân phát gói tin thành công (**PDR**), thông lượng (**Throughput**), độ trễ đầu-cuối (**End-to-End Delay**), số chặng trung bình (**Average Hop Count**), tổng năng lượng tiêu thụ (**Joules**), hiệu suất năng lượng (**bit/J**), các mốc tuổi thọ mạng (**FND, HND, TND**) và phân bố tải chuyển tiếp.
3. **Tích hợp và định lượng chi phí cơ chế bảo mật nhẹ AES-128-CCM-8:** Kiểm chứng khả năng bảo vệ tính bí mật và phát hiện giả mạo gói tin thông qua thẻ xác thực 8 byte và AAD 12 byte, đồng thời đo đạc chính xác phần tăng thêm về năng lượng vô tuyến, độ trễ truyền dẫn và thời gian xử lý CPU.
4. **Xây dựng quy trình xử lý dữ liệu môi trường (Environment Pipeline) và đánh giá ELQI:** Thực hiện luồng xử lý khép kín từ sinh dữ liệu không gian – thời gian, truyền dẫn qua mạng đa chặng, lọc xác thực tại Sink, nội suy không gian IDW trên lưới $70 \times 70$, đến tính toán ELQI, theo dõi suy giảm và đo lường độ tin cậy dữ liệu trên 100 phân khu.

## 1.3. Phạm vi và giới hạn nghiên cứu

Để đảm bảo tính tập trung và độ chính xác trong kiểm chứng khoa học, đề tài xác định các phạm vi và giả định sau:
- **Môi trường mô phỏng:** Thực hiện mô phỏng rời rạc theo vòng (*round-based simulation*) bằng ngôn ngữ Python trên cấu hình phần cứng chuẩn hóa, không triển khai phần cứng cảm biến vật lý thực tế. Các đại lượng năng lượng và độ trễ được tính theo mô hình toán học chuẩn hóa.
- **Giả định tiêu hao năng lượng nền:** Theo chuẩn của mô hình Heinzelman (*First-Order Radio Model*), năng lượng tiêu thụ chủ yếu xuất phát từ mạch thu/phát vô tuyến ($E_{TX}, E_{RX}$) và xử lý mã hóa tại nguồn; năng lượng rò rỉ hoặc duy trì chế độ ngủ sâu giữa các chu kỳ đo được giả định bỏ qua ($E_{basal} = 0\text{ J/round}$).
- **Quy mô mạng và dữ liệu:** Giới hạn ở 500 cảm biến phân bố ngẫu nhiên cố định (Seed 42) trong vùng $2.000 \times 2.000\text{ m}$, bán kính truyền $R = 250\text{ m}$, dung lượng pin $E_0 = 20,0\text{ J}$, tải trọng gói tin chuẩn $64\text{ bytes}$ và quy ước thời gian 1 round = 1 giờ. Dữ liệu môi trường được sinh tổng hợp bằng mô hình toán học không gian – thời gian, phục vụ thử nghiệm thuật toán và không đại diện cho số liệu quan trắc thực địa của một địa phương cụ thể.
- **Phạm vi bảo mật:** Tập trung vào mã hóa có xác thực đầu-cuối (`AES-128-CCM-8`) với khóa bí mật đối xứng nạp sẵn và cơ chế tái tạo Nonce tất định từ Header; chưa đi sâu vào bài toán phân phối khóa động công khai hay phòng chống tấn công vật lý tầng MAC/PHY như gây nhiễu sóng (*jamming*).

---

# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT

## 2.1. Mạng cảm biến không dây (WSN)

Mạng cảm biến không dây (WSN) là hệ thống gồm một hoặc nhiều trạm thu trung tâm (Sink) kết nối với số lượng lớn các nút cảm biến tự trị phân bố trên một vùng địa lý nhằm thu thập thông tin về các hiện tượng vật lý hoặc môi trường. Dữ liệu sau khi thu thập được truyền về Sink qua các liên kết vô tuyến đa chặng để lưu trữ, phân tích và phục vụ ra quyết định.

### 2.1.1. Kiến trúc và các thành phần
Một hệ thống WSN điển hình bao gồm ba thành phần cốt lõi:
- **Nút cảm biến (*Sensor Node*):** Là các thiết bị nhúng kích thước nhỏ gọn tích hợp bộ vi xử lý, mô-đun thu phát vô tuyến cự ly ngắn, khối cảm biến môi trường và nguồn pin giới hạn. Mỗi nút vừa đóng vai trò nguồn sinh dữ liệu đo, vừa có thể làm trạm chuyển tiếp (*relay*) cho các nút lân cận.
- **Trạm thu trung tâm (*Sink / Base Station*):** Nút có năng lực tính toán lớn và nguồn năng lượng không giới hạn (hoặc kết nối lưới điện), làm đầu mối thu nhận toàn bộ dữ liệu từ mạng cảm biến để thực hiện giải mã, nội suy và đánh giá chất lượng môi trường.
- **Cấu trúc liên kết (*Topology*):** Mạng truyền thông đa chặng dạng phẳng (*flat multi-hop mesh*) với Sink đặt tại trung tâm, trong đó hai nút bất kỳ giao tiếp trực tiếp được với nhau nếu khoảng cách vật lý nằm trong bán kính phủ sóng vô tuyến $R$.

### 2.1.2. Đặc điểm và thách thức
So với mạng máy tính truyền thống, WSN đối mặt với nhiều ràng buộc đặc thù:
- **Tài nguyên năng lượng hữu hạn:** Năng lượng tiêu tốn cho quá trình phát và thu nhận tín hiệu vô tuyến lớn hơn rất nhiều so với năng lượng tính toán cục bộ trên vi điều khiển (Akyildiz, 2002). Do đó, việc tối ưu hóa hoạt động truyền thông là yếu tố sống còn để kéo dài vòng đời mạng.
- **Khả năng chịu lỗi và biến động đường truyền:** Khi một số nút cạn pin, đồ thị truyền thông thay đổi, đòi hỏi giao thức định tuyến phải tự động thích nghi và tìm tuyến thay thế kịp thời (Al-Karaki, 2005).
- **Tính gắn kết giữa truyền thông và độ phủ quan trắc:** Một hệ thống WSN chỉ thực sự phát huy giá trị khi thỏa mãn đồng thời hai điều kiện: đo đạc được đại lượng môi trường tại vị trí triển khai và truyền tải thành công kết quả về trạm trung tâm trước khi dữ liệu mất tính thời sự (Meguerdichian, 2001).

### 2.1.3. Vấn đề lỗ hổng năng lượng (Energy Hole)
Trong mô hình thu thập dữ liệu hội tụ nhiều về một (*Many-to-One*), mọi gói tin từ các nút ở vùng biên xa hàng trăm đến hơn một nghìn mét đều phải đi qua vành đai các nút láng giềng 1-hop quanh Sink. Vì vừa phải gửi dữ liệu của chính mình vừa gánh lưu lượng chuyển tiếp khổng lồ từ các lớp ngoài, nhóm nút cận Sink tiêu hao năng lượng nhanh hơn gấp nhiều lần so với phần còn lại của mạng. Khi các nút vành đai này cạn pin trước tiên, các nút ở xa bị cô lập hoàn toàn khỏi Sink mặc dù dung lượng pin vẫn còn rất dồi dào. Hiện tượng sụp đổ cục bộ quanh Sink này được gọi là *Energy Hole*, và là nguyên nhân chính khiến định tuyến truyền thống thất bại sớm. **Bảng 2.1** tóm tắt sự khác biệt về nguyên lý xử lý hiện tượng này giữa thuật toán đối chứng và thuật toán đề xuất.

**Bảng 2.1.** So sánh đặc tính vận hành cơ bản giữa Minimum-Hop và LB-ECMHR

| Đặc tính vận hành | Minimum-Hop Routing | LB-ECMHR |
| :--- | :--- | :--- |
| **Phân bố tiêu hao pin quanh Sink** | Cực kỳ chênh lệch; một số ít relay trục chính cạn pin nhanh trong khi nút lân cận ít được dùng. | Đồng đều hơn trên vành đai nhờ luân chuyển tuyến đường theo năng lượng và tải. |
| **Hệ số biến thiên tải** | Cao; lưu lượng liên tục bám theo tuyến cố định bất chấp nút đã quá tải hoặc yếu pin. | Thấp và ổn định hơn nhờ theo dõi tải trượt và chuyển hướng đi vòng hợp lý. |
| **Thời điểm nút chết đầu tiên (FND)** | Xuất hiện rất sớm tại vùng cận Sink. | Được trì hoãn đáng kể nhờ bảo vệ ngưỡng pin và phân tán tải relay. |
| **Trạng thái mạng giai đoạn cuối** | Số ít nút chết gây đứt gãy đường truyền, cô lập vô ích nhiều nút sống ở ngoại vi. | Năng lượng được khai thác cân bằng hơn, duy trì vùng phủ quan trắc lâu hơn. |

Qua **Bảng 2.1**, có thể thấy cốt lõi của bài toán cải thiện vòng đời WSN không nằm ở việc giảm tối đa số hop của từng gói tin đơn lẻ, mà nằm ở khả năng điều phối lưu lượng để tránh tạo ra điểm nóng năng lượng cục bộ ngay sát trạm thu.

## 2.2. Mô hình năng lượng bậc nhất (First-Order Radio Model)

### 2.2.1. Mô hình Heinzelman
Nghiên cứu sử dụng mô hình năng lượng vô tuyến bậc nhất của Heinzelman (2000, 2002) làm chuẩn tính toán tiêu hao năng lượng khi truyền và nhận gói tin trên từng chặng vô tuyến. Theo mô hình này, tùy thuộc vào khoảng cách truyền $d$ giữa nút phát và nút thu so với khoảng cách ngưỡng chuyển chế độ $d_0$, bộ khuếch đại công suất phát hoạt động theo mô hình suy hao không gian tự do (*free-space*, $d^2$) hoặc mô hình pha-đinh đa đường (*multipath fading*, $d^4$).

Năng lượng tiêu thụ để truyền một gói tin dài $k$ bits qua khoảng cách $d$ mét là:
$$E_{TX}(k, d) = \begin{cases} k \cdot E_{elec} + k \cdot \epsilon_{fs} \cdot d^2, & \text{nếu } d < d_0 \\ k \cdot E_{elec} + k \cdot \epsilon_{mp} \cdot d^4, & \text{nếu } d \ge d_0 \end{cases}$$

Trong đó ngưỡng khoảng cách chuyển tiếp được xác định bởi:
$$d_0 = \sqrt{\frac{\epsilon_{fs}}{\epsilon_{mp}}}$$

Năng lượng tiêu thụ để thu nhận một gói tin dài $k$ bits tại nút kế tiếp là:
$$E_{RX}(k) = k \cdot E_{elec}$$

Trong các công thức trên, $E_{elec}$ là năng lượng mạch điện tử tiêu thụ để xử lý $1\text{ bit}$ dữ liệu ($\text{J/bit}$), $\epsilon_{fs}$ là hệ số năng lượng bộ khuếch đại không gian tự do ($\text{J/bit/m}^2$), và $\epsilon_{mp}$ là hệ số năng lượng bộ khuếch đại đa đường ($\text{J/bit/m}^4$). Dễ thấy khi khoảng cách truyền vượt ngưỡng $d_0$, năng lượng phát tăng theo lũy thừa bậc 4 của khoảng cách, khiến việc chia chặng đa bước (*multi-hop*) cự ly hợp lý tiết kiệm năng lượng hơn nhiều so với truyền thẳng đường dài.

### 2.2.2. Trạng thái năng lượng nút cảm biến
Trong quá trình vận hành mô phỏng, trạng thái pin của mỗi nút cảm biến được phân thành ba mức rõ rệt như trình bày ở **Bảng 2.2** nhằm phục vụ cơ chế kiểm soát chuyển tiếp của giao thức định tuyến.

**Bảng 2.2.** Định nghĩa các trạng thái năng lượng của nút cảm biến

| Trạng thái | Điều kiện năng lượng còn lại | Vai trò được phép trong mạng |
| :--- | :--- | :--- |
| **`ALIVE`** | $E_i > \alpha E_0$ (trên $20\%$ dung lượng ban đầu) | Tham gia đầy đủ mọi tác vụ: đo đạc, tự phát gói tin và làm relay chuyển tiếp trung gian. |
| **`LOW_ENERGY`** | $0 < E_i \le \alpha E_0$ (từ $0$ đến $20\%$ dung lượng) | Vẫn tự đo đạc và phát gói tin của chính mình; bị hạn chế làm relay ở Giai đoạn 1 để giữ pin. |
| **`DEAD`** | $E_i \le 0$ | Ngừng hoạt động hoàn toàn; không thể đo, phát, nhận hay chuyển tiếp gói tin. |

Việc tách riêng trạng thái `LOW_ENERGY` trong **Bảng 2.2** là điểm bản lề giúp thuật toán bảo toàn pin cho các nút yếu mà vẫn duy trì khả năng tự báo cáo dữ liệu cảm biến tại chỗ của nút đó, tránh đánh mất đột ngột toàn bộ thông tin quan trắc trong vùng có nút sắp cạn pin.

## 2.3. Định tuyến đa chặng trong WSN

### 2.3.1. Đặc điểm định tuyến WSN
Khác với các mạng IP có dây thông thường vốn ưu tiên độ trễ nhỏ nhất hoặc băng thông liên kết cực đại, định tuyến trong WSN phải giải bài toán đa mục tiêu giữa việc rút ngắn số bước nhảy (*hop count*) và bảo vệ tuổi thọ năng lượng của tập nút trung gian. Một thuật toán chỉ tối ưu số hop sẽ vô tình dồn toàn bộ lưu lượng qua cùng một tuyến đường cố định, trong khi đi vòng quá xa lại gây tăng tổng năng lượng phát/nhận toàn mạng và làm tăng độ trễ đầu-cuối.

### 2.3.2. Định tuyến Minimum-Hop (BFS)
Minimum-Hop Routing là thuật toán cơ sở (*baseline*) tìm đường đi có số bước nhảy ít nhất từ nút nguồn $s$ đến trạm thu Sink ($t$) bằng thuật toán Tìm kiếm theo chiều rộng (**BFS – Breadth-First Search**) trên đồ thị láng giềng $G = (V, E)$ chỉ loại bỏ các nút đã chết (`DEAD`):
$$P^* = \arg\min_{P \in \mathcal{P}(s, t)} H(P)$$

**Hình 2.1** trình bày lưu đồ logic chi tiết của thuật toán BFS được sử dụng để xây dựng bảng định tuyến cho mô hình đối chứng.

![Hình 2.1: Lưu đồ thuật toán tìm đường ngắn nhất Minimum-Hop (BFS)](figures/hinh_2_1_bfs_flowchart.png)  
*Hình 2.1. Lưu đồ thuật toán tìm kiếm theo chiều rộng (BFS) xác định tuyến đường ít bước nhảy nhất trong Minimum-Hop Routing.*

Như minh họa ở **Hình 2.1**, BFS duyệt đồ thị theo từng lớp khoảng cách tính từ nguồn $S$ cho tới khi chạm trạm đích $D$, sau đó truy vết ngược mảng `Parent` để thu được tuyến ngắn nhất về số hop. Do tính chất không có trọng số năng lượng và tải, BFS luôn chọn cố định một tuyến ngắn nhất cho tới khi có nút trên tuyến chết hẳn (`DEAD`), từ đó làm xuất hiện sớm điểm nóng năng lượng tại vùng cận Sink.

### 2.3.3. Giao thức đề xuất LB-ECMHR
**LB-ECMHR (*Load-Balanced Energy-Constrained Minimum-Hop Routing*)** là giao thức mở rộng trực tiếp từ Minimum-Hop nhằm giải quyết điểm yếu dồn tải của BFS mà vẫn giữ số hop ở mức thấp. Nguyên lý hoạt động của thuật toán dựa trên 4 trụ cột phối hợp:
1. **Lọc ngưỡng năng lượng bảo vệ relay (Đồ thị $G_E$):** Loại khỏi tập nút chuyển tiếp trung gian các nút đã chết (`DEAD`) và các nút có năng lượng còn lại $\le \alpha E_0$ ($\alpha = 0,20$, trạng thái `LOW_ENERGY`). Nút nguồn còn sống và Sink luôn được giữ lại để nút yếu pin vẫn có thể phát dữ liệu của chính mình. Khi Giai đoạn 1 không còn tuyến khả dụng, cơ chế dự phòng mềm hai giai đoạn (*Soft Reserve Fallback*) cho phép mở khóa có điều kiện vùng năng lượng dự phòng xuống tới ngưỡng sàn $\alpha_{soft} = 0,02$ ($2\%$ pin) để duy trì kết nối dịch vụ mà vẫn không để nút chết hẳn.
2. **Theo dõi tải động và phát hiện quá tải có trễ kép (*Hysteresis Load Tracking*):** Hệ thống thống kê số gói tin thực tế mà mỗi nút đã chuyển tiếp trong cửa sổ trượt $W = 24\text{ rounds}$ gần nhất. Một nút có tải tương đối vượt ngưỡng vào $\beta = 2,0$ lần mức trung bình các nút đang hoạt động sẽ chuyển sang trạng thái `OVERLOADED`, và chỉ được phục hồi về `NORMAL` khi tải giảm xuống $\le \gamma = 1,2$ lần mức trung bình. Khoảng trễ $\gamma < \beta$ ngăn ngừa hiện tượng dao động tuyến liên tục (*Route Flapping*).
3. **Định tuyến tránh nút quá tải có giới hạn đi vòng (Đồ thị $G_B$ và $\Delta H$):** Xây dựng đồ thị cân bằng tải $G_B$ bằng cách loại bỏ thêm các relay đang `OVERLOADED`. Nếu tuyến tìm được trên $G_B$ thỏa mãn điều kiện $H_{balanced} \le H_{base} + \Delta H$ (với $\Delta H = 1\text{ hop}$), thuật toán ưu tiên đi vòng qua tuyến này; ngược lại thuật toán fallback về tuyến cơ sở trên $G_E$.
4. **Phân xử đồng hạng đa tiêu chí (*Tie-breaking*):** Khi có nhiều tuyến ứng viên cùng số bước nhảy tối ưu, LB-ECMHR phân xử theo thứ tự ưu tiên: tổng tải chuyển tiếp cực đại của nút trên tuyến nhỏ nhất $\to$ năng lượng nút cổ chai (*bottleneck residual energy*) lớn nhất $\to$ tổng khoảng cách vật lý Euclid nhỏ nhất.

**Bảng 2.3** đối chiếu trực tiếp các tiêu chí thiết kế giữa hai giao thức.

**Bảng 2.3.** So sánh các tiêu chí thiết kế giữa Minimum-Hop và LB-ECMHR

| Tiêu chí | Minimum-Hop (BFS) | LB-ECMHR |
| :--- | :--- | :--- |
| **Số bước nhảy (Hop count)** | Tối thiểu tuyệt đối. | Tối thiểu hoặc đi vòng có giới hạn $\le +1\text{ hop}$. |
| **Ràng buộc năng lượng relay** | Không xét (chỉ loại nút `DEAD`). | Có (bảo vệ ngưỡng $\alpha = 0,20$, hỗ trợ dự phòng mềm $\alpha_{soft} = 0,02$). |
| **Theo dõi tải chuyển tiếp** | Không có. | Cửa sổ trượt $W = 24$ rounds kết hợp trễ kép ($\beta = 2,0, \gamma = 1,2$). |
| **Phân xử khi nhiều tuyến đồng hạng** | Mặc định theo thứ tự duyệt BFS. | Tối thiểu hóa đỉnh tải relay và tối đa hóa năng lượng nút cổ chai. |
| **Khả năng hạn chế Energy Hole** | Thấp (dễ tụt pin cục bộ quanh Sink). | Cao (xoay vòng lưu lượng sang các nhánh khỏe lân cận). |

Từ đối chiếu ở **Bảng 2.3**, có thể thấy LB-ECMHR kiểm soát được chi phí truyền dẫn thông qua tham số chặn $\Delta H = 1$ trong khi vẫn chủ động né tránh các nút sắp cạn pin hoặc đang quá tải, khắc phục trực diện hai nguyên nhân gốc rễ của hiện tượng *Energy Hole*.

## 2.4. Đánh giá hiệu năng mạng

### 2.4.1. Các chỉ số đánh giá hiệu năng
Để lượng hóa khách quan hiệu quả truyền thông, độ trễ, năng lượng và tuổi thọ của mạng cảm biến, đề tài sử dụng bộ chỉ số chuẩn được tổng hợp trong **Bảng 2.4**.

**Bảng 2.4.** Các chỉ số đánh giá hiệu năng hệ thống mạng WSN

| Chỉ số | Ký hiệu / Đơn vị | Định nghĩa / Công thức tính |
| :--- | :--- | :--- |
| **Packet Delivery Ratio** | **PDR (%)** | $\frac{\text{Số gói tin đến Sink thành công}}{\text{Tổng số gói tin được sinh ra}} \times 100\%$ |
| **Thông lượng ứng dụng** | **Goodput (bps)** | $\frac{\text{Tổng số bits nhận thành công tại Sink}}{\text{Tổng thời gian mô phỏng thực tế (s)}}$ |
| **Độ trễ đầu-cuối** | **E2E Delay (ms)** | Tổng thời gian truyền dẫn, lan truyền và xử lý qua toàn bộ các hop đến Sink |
| **Số chặng trung bình** | **Avg Hop Count** | Tổng số bước nhảy của các gói tin thành công chia cho số gói thành công |
| **Hiệu suất năng lượng** | **bit/J** | $\frac{\text{Tổng số bits nhận thành công tại Sink}}{\text{Tổng năng lượng tiêu thụ toàn mạng (J)}}$ |
| **Vòng có nút chết đầu tiên** | **FND (round)** | Chỉ số vòng đầu tiên mà mạng ghi nhận ít nhất 1 nút đạt trạng thái `DEAD` |
| **Vòng có 50% / 75% nút chết** | **HND / TND (round)** | Chỉ số vòng khi số nút `DEAD` đạt $50\%$ ($250$ nút) / $75\%$ ($375$ nút) toàn mạng |

Việc đánh giá đồng thời nhóm chỉ số truyền dẫn (PDR, Goodput, Delay), nhóm chỉ số năng lượng (Joules, bit/J) và nhóm chỉ số tuổi thọ (FND, HND, TND) trong **Bảng 2.4** giúp tránh góc nhìn phiến diện. Chẳng hạn, một giao thức có tổng năng lượng tiêu thụ thấp nhưng do mất đường truyền sớm không gửi được gói tin thì chỉ số bit/J và PDR vẫn sẽ phản ánh sự suy giảm dịch vụ thực chất của mạng.

### 2.4.2. Tuổi thọ mạng và hiện tượng phân mảnh
Trong mạng WSN, tổng số nút chết (`DEAD`) không phản ánh đầy đủ chất lượng dịch vụ vì mạng có thể bị phân mảnh hoàn toàn ngay khi chỉ có một tỷ lệ nhỏ nút quanh Sink cạn kiệt pin. Do đó, mốc **FND** đo lường thời gian mạng giữ nguyên vẹn cấu trúc vật lý ban đầu, còn sự suy giảm số lượng nút còn đường truyền hợp lệ tới Sink phản ánh trực tiếp thời điểm mạng mất khả năng cung cấp dữ liệu quan trắc hữu ích.

## 2.5. Dữ liệu môi trường và nội suy không gian

### 2.5.1. Sinh dữ liệu môi trường tổng hợp không gian – thời gian
Do thực hiện trên môi trường mô phỏng, bộ dữ liệu quan trắc môi trường gồm 5 thông số (`temperature`, `humidity`, `pm25`, `wind`, `water_quality`) được tổng hợp dựa trên mô hình toán học không gian – thời gian với quy ước **1 round mô phỏng = 1 giờ thực tế** ($24\text{ rounds/ngày}$, $168\text{ rounds/tuần}$). Giá trị đo của nút cảm biến $i$ tại round $r$ tuân theo quá trình tự hồi quy bậc nhất $\text{AR}(1)$:
$$X_i(r) = \rho X_i(r - 1) + (1 - \rho)\,\mu_i(r) + \eta_{process, i}(r)$$
$$Y_i(r) = \text{clip}\big(X_i(r) + \eta_{meas, i}(r),\; Y_{\min}, Y_{\max}\big)$$

Trong đó $\mu_i(r)$ là giá trị mục tiêu phụ thuộc vào vị trí $(x_i, y_i)$ và thời gian round $r$, bao gồm:
- **Trường không gian Gaussian 2D:** Mô hình hóa các vùng đặc trưng địa lý như khu công nghiệp phát thải cao, trục giao thông mật độ cao, đảo nhiệt đô thị, vùng cây xanh điều hòa và vùng xả thải ô nhiễm nguồn nước.
- **Chu kỳ thời gian 24 giờ và biến động tuần:** Chu kỳ ngày-đêm với pha $\phi(r) = \frac{2\pi(h - 8)}{24}$ ($h = (r - 1) \bmod 24$, nhiệt độ đạt đỉnh lúc 14:00 và cực tiểu lúc 02:00), kết hợp hai đỉnh giao thông lúc 08:00 và 18:00 cùng đợt ô nhiễm giữa tuần.
- **Hệ số tự tương quan $\rho = 0,72$:** Đảm bảo giá trị môi trường hiện tại phụ thuộc khoảng $72\%$ vào trạng thái giờ liền trước, tái hiện quán tính tự nhiên của khí quyển và nguồn nước.
- **Nhiễu quá trình và nhiễu phép đo ($\eta_{process}, \eta_{meas}$):** Phân bố chuẩn $\mathcal{N}(0, \sigma^2)$ đặc trưng cho sai số cảm biến thực tế.

### 2.5.2. Thuật toán nội suy IDW (*Inverse Distance Weighting*)
Để ước lượng giá trị môi trường tại những vị trí không đặt trực tiếp cảm biến, hệ thống sử dụng phương pháp nội suy xác định IDW của Shepard (1968):
$$\hat{Z}(x_0, y_0) = \frac{\sum_{i=1}^{n} w_i \cdot z_i}{\sum_{i=1}^{n} w_i}, \quad w_i = \frac{1}{\max\big(d((x_0, y_0), (x_i, y_i)), \epsilon\big)^p}$$

Trong đó $d((x_0, y_0), (x_i, y_i)) = \sqrt{(x_0 - x_i)^2 + (y_0 - y_i)^2}$ là khoảng cách Euclid từ điểm cần ước lượng đến nút cảm biến thứ $i$, $z_i$ là giá trị đo nhận được tại Sink, và $p = 2$ là tham số lũy thừa. Theo quy luật nghịch đảo bình phương khoảng cách ($p = 2$), một nút cảm biến ở khoảng cách xa gấp đôi ($2d$) có trọng số ảnh hưởng giảm $2^2 = 4$ lần, giúp bề mặt nội suy giữ được độ mượt tự nhiên mà vẫn phản ánh chính xác điểm đo cục bộ (Li & Heap, 2014).

### 2.5.3. Bản đồ nhiệt (Heatmap)
Từ các mẫu đo hợp lệ thu nhận được tại Sink trong cửa sổ độ tươi tối đa $\Delta r_{fresh} = 6\text{ rounds}$, thuật toán IDW nội suy trên lưới vuông $70 \times 70$ điểm phủ kín vùng $2.000 \times 2.000\text{ m}$ để xây dựng bản đồ nhiệt cho từng thông số môi trường. Một nguyên tắc quan trọng của hệ thống là mọi bản tin bị rớt trên đường truyền hoặc không vượt qua kiểm tra xác thực mật mã đều bị loại bỏ hoàn toàn khỏi bước nội suy, đảm bảo bản đồ nhiệt phản ánh trung thực chất lượng quan trắc tại trạm trung tâm.

## 2.6. Chỉ số Chất lượng Môi trường Sống (ELQI)

### 2.6.1. Chuẩn hóa chỉ số thành phần
Do 5 thông số môi trường có đơn vị vật lý và ngưỡng đánh giá hoàn toàn khác nhau, mỗi giá trị ước lượng được quy đổi về cùng thang điểm chuẩn hóa $s_i \in [0, 100]$:
- **Hàm miền tối ưu (`optimal_range` – áp dụng cho Nhiệt độ, Độ ẩm, Tốc độ gió):** Đạt 100 điểm khi nằm trong miền lý tưởng (nhiệt độ $22 - 30^\circ\text{C}$, độ ẩm $40 - 70\%$, tốc độ gió $0,5 - 5,0\text{ m/s}$) và giảm tuyến tính về 0 điểm khi chạm ngưỡng khắc nghiệt.
- **Hàm nội suy từng đoạn (`breakpoints` – áp dụng cho Bụi mịn $\text{PM}_{2.5}$):** Nội suy tuyến tính theo các ngưỡng khuyến nghị chất lượng không khí của WHO (2021) và QCVN (từ $0\,\mu\text{g/m}^3 \to 100$ điểm giảm dần về $200\,\mu\text{g/m}^3 \to 0$ điểm).
- **Điểm trực tiếp (`direct_score` – áp dụng cho Chất lượng nước):** Giá trị đo được biểu diễn trực tiếp trên thang chất lượng $[0, 100]$.

### 2.6.2. Công thức tổng hợp ELQI và trọng số EPI
Tại mỗi phân khu quản lý $z$, khi có đủ tối thiểu 3 trên 5 loại chỉ số khả dụng trong cửa sổ độ tươi dữ liệu, Chỉ số Chất lượng Môi trường Sống (**ELQI**) được tính theo trung bình có trọng số chuẩn hóa:
$$\text{ELQI}(z) = \frac{\sum_{i \in \text{available}} P_i \cdot s_i}{\sum_{i \in \text{available}} P_i}$$

Để thiết lập bộ trọng số $P_i$ có cơ sở khoa học, nghiên cứu tham chiếu cấu trúc phân bổ trọng số của **Chỉ số Hiệu suất Môi trường toàn cầu (EPI – Environmental Performance Index)** do Trung tâm Luật và Chính sách Môi trường Đại học Yale công bố (Block et al., 2024). **Hình 2.2** minh họa cơ cấu thành phần các nhóm chỉ số trong khung đánh giá EPI, làm cơ sở trích xuất trọng số cho 5 loại cảm biến tương ứng của hệ thống.

*(Chú thích nguồn Hình 2.2: Trích từ Environmental Performance Index – EPI, Carbon Trail / Yale Center for Environmental Law & Policy; giữ nguyên biểu đồ cấu trúc EPI của tác giả trong bản tài liệu chính).*

Từ cơ cấu tỷ lệ các nhóm chỉ số trên **Hình 2.2**, đề tài trích xuất trọng số gốc $w_i$ của từng nhóm liên quan và quy đổi chuẩn hóa về tổng $100\%$ theo công thức:
$$P_i = \frac{w_i}{\sum_{k=1}^{5} w_k} \times 100\% = \frac{w_i}{67,5\%} \times 100\%$$

Kết quả quy đổi trọng số chi tiết cho 5 loại cảm biến được trình bày trong **Bảng 2.5** và được cấu hình đồng bộ trực tiếp vào tham số `environment.living_quality.weights` của bộ mô phỏng.

**Bảng 2.5.** Bảng quy đổi tỷ lệ trọng số chuẩn hóa từ khung EPI cho 5 loại cảm biến

| STT | Loại cảm biến | Nhóm chỉ số tương ứng trên EPI | Trọng số gốc $w_i$ | Trọng số chuẩn hóa $P_i$ |
| :---: | :--- | :--- | :---: | :---: |
| **1** | **Nhiệt độ (`temperature`)** | Climate Change (Biến đổi khí hậu) | $30,0\%$ | **$44,4\%$ ($0,444$)** |
| **2** | **Bụi mịn (`pm25`)** | Air Quality (Chất lượng không khí & PM2.5) | $17,0\%$ | **$25,2\%$ ($0,252$)** |
| **3** | **Chất lượng nước (`water_quality`)** | Drinking Water ($5\%$) + Wastewater ($4\%$) | $9,0\%$ | **$13,3\%$ ($0,133$)** |
| **4** | **Tốc độ gió (`wind`)** | Air Pollution Trend (Xu hướng phát tán ô nhiễm) | $6,0\%$ | **$9,0\%$ ($0,090$)** |
| **5** | **Độ ẩm (`humidity`)** | Forests ($5\%$) + Bioclimatic Resilience ($0,5\%$) | $5,5\%$ | **$8,1\%$ ($0,081$)** |
| | **Tổng cộng 5 nhóm cảm biến** | — | **$67,5\%$** | **$100,0\%$ ($1,000$)** |

Như thể hiện ở **Bảng 2.5**, bộ trọng số chuẩn hóa phản ánh mức độ ảnh hưởng tương đối giữa biến động nhiệt độ ($44,4\%$), ô nhiễm bụi mịn ($25,2\%$), nguồn nước ($13,3\%$) và các yếu tố vi khí hậu còn lại ($17,1\%$), đồng thời đảm bảo khả năng tính toán linh hoạt ngay cả khi một phân khu chỉ nhận đủ 3 hoặc 4 trong tổng số 5 loại chỉ số.

### 2.6.3. Phân loại chất lượng sống theo ELQI
Điểm số ELQI của từng phân khu được quy chiếu sang 5 bậc đánh giá chất lượng môi trường sống như quy định tại **Bảng 2.6**.

**Bảng 2.6.** Thang phân loại mức độ chất lượng môi trường sống theo điểm ELQI

| Khoảng điểm ELQI | Mức phân loại | Ngưỡng cảnh báo hệ thống |
| :---: | :--- | :--- |
| $\ge 80$ | **Rất tốt** | Môi trường trong lành, an toàn. |
| $65 - 79,9$ | **Tốt** | Chất lượng môi trường đạt chuẩn sinh hoạt. |
| $50 - 64,9$ | **Trung bình** | Xuất hiện dấu hiệu suy giảm cục bộ, cần theo dõi. |
| $35 - 49,9$ | **Kém** | Kích hoạt cảnh báo mức `WARNING`. |
| $< 35$ | **Rất kém** | Kích hoạt báo động khẩn cấp mức `CRITICAL`. |

Thang phân loại trong **Bảng 2.6** giúp chuyển đổi các con số vật lý rời rạc thành nhãn trạng thái trực quan, phục vụ tự động hóa việc khoanh vùng các khu vực có nguy cơ ô nhiễm cao.

### 2.6.4. Phân vùng quản lý, độ tin cậy dữ liệu và đánh giá suy giảm
Khu vực $2.000 \times 2.000\text{ m}$ được chia đều thành lưới $10 \times 10$ gồm **100 phân khu** (`Z001` đến `Z100`, mỗi ô kích thước $200 \times 200\text{ m}$). Bên cạnh điểm ELQI, hệ thống đánh giá **Độ tin cậy dữ liệu nội suy $C(z, t) \in [0, 1]$** dựa trên ba thành phần: độ gần không gian tới cảm biến hỗ trợ gần nhất trong bán kính $450\text{ m}$ (trọng số $50\%$), độ tươi dữ liệu trong cửa sổ $6\text{ giờ}$ (trọng số $25\%$) và tỷ lệ giao gói thành công của loại cảm biến đó (trọng số $25\%$), nhân với tỷ lệ số loại cảm biến khả dụng. Khi $C(z, t) < 0,45$, phân khu được gắn cờ `DATA Alert` (*Độ tin cậy dữ liệu thấp*) nhằm cảnh báo nguy cơ mất vùng phủ quan trắc do sự cố định tuyến hoặc đứt gãy mạng.

---

# CHƯƠNG 3. MÔ HÌNH ĐỀ XUẤT

## 3.1. Kiến trúc tổng thể hệ thống

Hệ thống mô phỏng WSN được tổ chức theo kiến trúc phân lớp mô-đun hóa gồm 6 khối chức năng liên kết chặt chẽ:
1. **Network Core:** Quản lý các thực thể mạng gồm tập nút cảm biến (`SensorNode`), trạm thu trung tâm cố định (`SinkNode`), cấu trúc gói tin (`Packet`) và đối tượng mạng (`WirelessSensorNetwork`).
2. **Routing Layer:** Cài đặt song song hai giao thức định tuyến `Minimum-Hop` (BFS) và `LB-ECMHR`, kết hợp bộ theo dõi tải chuyển tiếp (`RelayLoadTracker`) và trình quản lý bảng định tuyến động (`RouteManager`).
3. **Energy Model:** Tính toán tiêu hao năng lượng phát/nhận vô tuyến ($E_{TX}, E_{RX}$) trên từng chặng theo mô hình Heinzelman và cập nhật trạng thái pin của từng nút.
4. **Packet Security Layer:** Thực thi mã hóa có xác thực đầu-cuối nhẹ `AES-128-CCM-8` tại nút nguồn, tái tạo Nonce 13-byte và xác thực AAD 12-byte tại Sink (`PacketCrypto`).
5. **Simulation Engine:** Điều phối vòng lặp mô phỏng theo thời gian thực (`1 round = 1 giờ`), thu thập chỉ số hiệu năng mạng và hỗ trợ lưu/khôi phục trạng thái mô phỏng tất định (`.wsnchk.gz`).
6. **Environment Pipeline:** Sinh dữ liệu môi trường không gian – thời gian, lưu trữ bản ghi tách biệt giữa dữ liệu sinh ra (`Generated`) và nhận thành công (`Received`), thực hiện nội suy IDW, tính toán ELQI, độ tin cậy dữ liệu và theo dõi suy giảm theo chu kỳ tuần.

Luồng xử lý tổng quát diễn ra theo trình tự khép kín: Cảm biến đo giá trị môi trường $\to$ Mã hóa tải trọng và gắn thẻ xác thực 8 byte tại nguồn $\to$ LB-ECMHR lựa chọn tuyến đường cân bằng tải $\to$ Các nút relay chuyển tiếp trong suốt và trừ năng lượng TX/RX $\to$ Sink kiểm tra thẻ xác thực, AAD và giải mã $\to$ Nạp dữ liệu hợp lệ vào bộ phân tích IDW/ELQI và xuất kết quả thống kê.

## 3.2. Mô hình mạng và đồ thị láng giềng

### 3.2.1. Triển khai nút mạng
Mạng bao gồm $500$ nút cảm biến được gieo rắc ngẫu nhiên đều trên vùng không gian hai chiều $2.000 \times 2.000\text{ m}$ với hạt giống ngẫu nhiên cố định (`random_seed = 42`) để đảm bảo tính lặp lại tuyệt đối khi đối chứng giữa các giao thức. Trạm thu `SINK` đặt cố định tại trung tâm tọa độ $(1000, 1000)$. Mỗi cảm biến được gán định danh duy nhất `node_id`, thuộc một trong 5 nhóm quan trắc (`100 nút/nhóm`) với mức pin khởi tạo $E_0 = 20,0\text{ J}$ và trạng thái ban đầu `ALIVE`.

### 3.2.2. Đồ thị láng giềng (*Neighbor Graph*)
Hai nút $u$ và $v$ thiết lập được một cạnh liên kết truyền thông vô tuyến trong đồ thị láng giềng $G = (V, E)$ khi và chỉ khi khoảng cách Euclid giữa chúng thỏa mãn:
$$d(u, v) = \sqrt{(x_u - x_v)^2 + (y_u - y_v)^2} \le R = 250\text{ m}$$

Vị trí vật lý và đồ thị láng giềng gốc là bất biến suốt quá trình mô phỏng; trong quá trình hoạt động, các nút chỉ thay đổi điều kiện tham gia làm relay trung gian dựa trên trạng thái năng lượng còn lại và mức tải chuyển tiếp gần đây.

### 3.2.3. Phân tích đặc trưng Topology mạng
**Hình 3.1** trình bày cấu trúc không gian của mạng WSN 500 nút cùng vùng phủ sóng 1-hop quanh trạm thu Sink được khởi tạo từ cấu hình chuẩn của hệ thống.

![Hình 3.1: Mô hình Topology mạng WSN 500 nút trên khu vực 2000 × 2000 m](figures/hinh_3_2_topology_500_nodes.png)  
*Hình 3.1. Không gian triển khai mạng WSN gồm 500 nút cảm biến và trạm thu trung tâm Sink (R = 250 m, Seed 42).*

Như quan sát trên **Hình 3.1**, với bán kính truyền dẫn $R = 250\text{ m}$, đồ thị láng giềng hình thành **5.419 liên kết truyền thông**, đạt tỷ lệ kết nối vật lý toàn vẹn **100%** ($500/500$ nút có đường đi về Sink, $0$ nút cô lập) và bậc kết nối trung bình đạt **$21,62$ láng giềng/nút**. Đáng chú ý, chỉ có đúng **26 nút cảm biến** (các điểm xanh dương nằm trong vòng tròn nét đứt bán kính $250\text{ m}$ quanh tâm) có thể truyền thẳng 1-hop về Sink; toàn bộ lưu lượng đa chặng từ 474 nút còn lại đều buộc phải hội tụ qua vành đai 26 nút này, chứng minh rõ sự tồn tại của nút cổ chai năng lượng ngay từ cấu trúc hình học của mạng.

## 3.3. Cơ chế định tuyến LB-ECMHR

### 3.3.1. Mục tiêu và dữ liệu đầu vào
Đầu vào của bộ định tuyến LB-ECMHR ở mỗi round gồm đồ thị láng giềng $G = (V, E)$, định danh nút nguồn $s$, nút đích Sink cố định, năng lượng còn lại $E_i$ của từng nút, lịch sử gói tin đã chuyển tiếp trong cửa sổ $W$ rounds gần nhất và trạng thái quá tải hiện hành. Đầu ra là tuyến đường hợp lệ $P = [s, v_1, \dots, \text{Sink}]$ hoặc thông báo không có đường truyền khả dụng.

### 3.3.2. Ràng buộc năng lượng hai giai đoạn và trạng thái relay
Mức ngưỡng năng lượng bảo vệ cơ sở của relay được xác định bởi:
$$E_{th} = \alpha \times E_0$$
Với cấu hình thực nghiệm $E_0 = 20,0\text{ J}$ và $\alpha = 0,20$, ngưỡng bảo vệ ở Giai đoạn 1 là **$E_{th} = 4,0\text{ J}$**. Một cảm biến trung gian chỉ được phép chuyển tiếp gói tin trong Giai đoạn 1 khi đang còn sống và $E_i > 4,0\text{ J}$. Nếu $0 < E_i \le 4,0\text{ J}$, nút chuyển sang trạng thái `LOW_ENERGY`: vẫn tự gửi được dữ liệu đo của chính mình nếu tìm được tuyến hợp lệ, nhưng được bảo vệ khỏi gánh nặng chuyển tiếp cho nút khác khi mạng vẫn còn đường khỏe.

Để khắc phục tình trạng nghẽn cục bộ khi toàn bộ các nút quanh Sink đồng loạt giảm pin xuống dưới $20\%$ trong giai đoạn cuối vòng đời, thuật toán trang bị **Giai đoạn 2 – Cơ chế Dự phòng Mềm (*Soft Reserve Fallback*)** với ngưỡng sàn khẩn cấp:
$$E_{th,soft} = \alpha_{soft} \times E_0 = 0,02 \times 20,0\text{ J} = 0,40\text{ J}$$
Chỉ khi một nút nguồn không còn bất kỳ tuyến đường nào tới Sink ở Giai đoạn 1, cơ chế này mới mở khóa có điều kiện vùng năng lượng dự phòng $[0,40\text{ J}, 4,0\text{ J}]$ kết hợp xoay vòng theo năng lượng nút cổ chai, giúp tiếp tục duy trì dịch vụ quan trắc mà vẫn giữ lại phần pin cuối cùng để tránh nút chết đột ngột.

### 3.3.3. Đo tải chuyển tiếp và phát hiện quá tải có trễ kép
Tổng tải chuyển tiếp gần đây của nút $i$ tại thời điểm đầu round $t$ được tính tích lũy trên cửa sổ trượt $W = 24$ rounds đã hoàn thành (tương ứng 1 ngày mô phỏng):
$$F_i(t) = \sum_{r = \max(1,\, t - W)}^{t - 1} f_i(r), \qquad L_i(t) = \frac{F_i(t)}{\bar{F}_{active}(t)}$$
Trong đó $f_i(r)$ là số gói tin nút $i$ đã thực sự chuyển tiếp ở round $r$, còn $\bar{F}_{active}(t)$ là mức tải trung bình của các nút có phát sinh chuyển tiếp (quy ước $L_i(t) = 0$ nếu $\bar{F}_{active}(t) = 0$). Để tránh dao động chuyển tuyến liên tục khi tải mấp mé ngưỡng, thuật toán áp dụng luật cập nhật trạng thái có trễ kép (*Hysteresis*):
$$\text{NORMAL} \longrightarrow \text{OVERLOADED} \quad \text{khi } L_i(t) \ge \beta \quad (\beta = 2,0)$$
$$\text{OVERLOADED} \longrightarrow \text{NORMAL} \quad \text{khi } L_i(t) \le \gamma \quad (\gamma = 1,2)$$
Khoảng đệm giữa $\gamma = 1,2$ và $\beta = 2,0$ giúp nút vừa được giảm tải không bị lập tức gánh lại lưu lượng ở ngay round kế tiếp, giữ tính ổn định cho bảng định tuyến.

### 3.3.4. Hai đồ thị định tuyến $G_E$ và $G_B$
Từ topology gốc $G$, ở mỗi kỳ cập nhật bảng định tuyến, LB-ECMHR hình thành hai đồ thị con:
- **Đồ thị đáp ứng năng lượng ($G_E$):** Loại bỏ các nút `DEAD` và các nút có năng lượng dưới ngưỡng bảo vệ (ngoại trừ nút nguồn đang xét để không làm mất quyền tự gửi của nút yếu pin).
- **Đồ thị cân bằng tải ($G_B$):** Từ $G_E$, tiếp tục loại bỏ các nút relay đang ở trạng thái `OVERLOADED`.

Trên mỗi đồ thị, thuật toán chạy tìm kiếm BFS ngược từ `SINK` để xác định tập tất cả các tuyến có số hop nhỏ nhất, sau đó phân xử đồng hạng bằng cách chọn tuyến có **tải chuyển tiếp cực đại nhỏ nhất**, tiếp theo là **năng lượng nút cổ chai lớn nhất** và cuối cùng là **tổng khoảng cách truyền nhỏ nhất**.

### 3.3.5. Giới hạn đường đi vòng và cơ chế dự phòng
Nếu tuyến tìm được trên đồ thị tránh quá tải $G_B$ có độ dài $H_{balanced}$ thỏa mãn giới hạn:
$$H_{balanced} \le H_{base} + \Delta H \qquad (\Delta H = 1\text{ hop})$$
thuật toán sẽ sử dụng tuyến cân bằng tải $P_{balanced}$. Ngược lại, nếu đường vòng vượt quá $+1\text{ hop}$ hoặc $G_B$ không có đường đi, hệ thống chuyển dự phòng (*overload fallback*) về tuyến cơ sở trên $G_E$ nhằm tránh tiêu tốn năng lượng vô ích do đi đường vòng quá dài. **Hình 3.2** minh họa một tuyến định tuyến thực tế do LB-ECMHR thiết lập trên mạng 500 nút, và **Hình 3.3** minh họa cơ chế chọn đường đi vòng có giới hạn khi gặp relay quá tải.

![Hình 3.2: Tuyến định tuyến đa chặng LB-ECMHR từ Sensor 10 về Sink](figures/hinh_3_3_route_sensor_10.png)  
*Hình 3.2. Minh họa tuyến truyền tin đa chặng thực tế do LB-ECMHR thiết lập từ Sensor 10 về Sink trên mạng 500 nút.*

Như thể hiện trong **Hình 3.2**, tuyến đường đi từ nút nguồn góc Đông Nam (**Sensor 10**) về Sink là **`10 → 66 → 281 → 252 → 472 → SINK`**, gồm **5 bước nhảy** với tổng cự ly truyền dẫn $1.029,3\text{ m}$. Nếu nút trung gian như `472` tích lũy tải chuyển tiếp cao vượt ngưỡng $\beta = 2,0$ ở các round tiếp theo, LB-ECMHR sẽ chủ động chuyển luồng qua nút 1-hop khác lân cận thông qua cơ chế được mô tả chi tiết hơn ở **Hình 3.3**.

![Hình 3.3: Cơ chế tránh nút quá tải và đi vòng có giới hạn trong LB-ECMHR](figures/hinh4_lb_ecmhr_detour_example.png)  
*Hình 3.3. Minh họa cơ chế đi vòng có giới hạn ($\Delta H = 1\text{ hop}$) để né tránh nút quá tải trong LB-ECMHR.*

Từ **Hình 3.3**, ta thấy rõ nguyên tắc cân bằng của thuật toán: khi nút trung gian $B$ rơi vào trạng thái quá tải, tuyến vòng dài 4 hop ($S \to C \to D \to E \to \text{Sink}$) chỉ chênh $+1\text{ hop}$ so với tuyến gốc 3 hop ($4 \le 3 + 1$) nên được chấp nhận để giải tỏa điểm nóng tại $B$; trong khi nếu tuyến vòng kéo dài đến 5 hop ($> 3 + 1$), thuật toán sẽ từ chối nhằm bảo vệ tổng năng lượng mạng và kiểm soát độ trễ truyền dẫn.

### 3.3.6. Quy trình thực hiện trong mỗi round mô phỏng
Mỗi round mô phỏng tuần tự thực hiện 7 bước:
1. Đọc mức pin hiện tại và thống kê số lượng gói tin chuyển tiếp từ các round đã hoàn thành.
2. Cập nhật chỉ số tải chuẩn hóa $F_i(t), L_i(t)$ và trạng thái `OVERLOADED`/`NORMAL` theo luật trễ kép.
3. Xây dựng đồ thị cơ sở $G_E$ và đồ thị tránh quá tải $G_B$ trên topology vật lý cố định.
4. Tìm tuyến đường ngắn nhất trên $G_E$ và tuyến tránh quá tải trên $G_B$ bằng BFS đa tiêu chí.
5. Áp dụng luật chấp nhận đi vòng $H_{balanced} \le H_{base} + \Delta H$ hoặc thực hiện cơ chế fallback (gồm cả Soft Reserve Fallback khi cần thiết).
6. Thực hiện truyền phát gói tin cho từng nút còn sống, cập nhật năng lượng TX/RX, bộ đếm chuyển tiếp và kiểm chứng xác thực tại Sink.
7. Chốt dữ liệu lịch sử cuối round và ghi nhận snapshot môi trường nếu đến chu kỳ phân tích.

### 3.3.7. Ví dụ minh họa và giới hạn của thuật toán
LB-ECMHR là thuật toán heuristic cục bộ – trượt thời gian nên không đảm bảo tối ưu toàn cục trên mọi cấu trúc đồ thị bất kỳ. Do đặc tính hình học cố định của mạng *Many-to-One*, hiệu quả phân tải của LB-ECMHR phụ thuộc vào mật độ nút lân cận quanh Sink; khi toàn bộ các nút 1-hop và 2-hop đồng loạt giảm pin ở cuối vòng đời, độ dài tuyến và sản lượng dữ liệu vẫn bị giới hạn bởi tổng ngân sách pin của vành đai hội tụ quanh Sink.

## 3.4. Cơ chế mã hóa và giải mã gói tin nhẹ AES-128-CCM-8

### 3.4.1. Nguyên tắc bảo vệ đầu-cuối và chuyển tiếp trong suốt
Nhằm bảo vệ tính bí mật và toàn vẹn của dữ liệu môi trường mà không làm gián đoạn cơ chế chọn đường của LB-ECMHR, hệ thống áp dụng chuẩn mã hóa có xác thực **AES-128-CCM-8** (NIST SP 800-38C / RFC 3610) theo mô hình **End-to-End**. Số đo cảm biến chỉ được mã hóa duy nhất **một lần tại nút nguồn** và giải mã/kiểm tra thẻ xác thực duy nhất **một lần tại Sink**. Toàn bộ các nút chuyển tiếp trung gian thực hiện **chuyển tiếp trong suốt (*Transparent Forwarding*)**, hoàn toàn không cần sở hữu khóa bí mật hay giải mã gói tin, giúp chi phí tính toán mật mã tại relay bằng 0 và tránh lộ khóa ngay cả khi một nút trung gian bị thỏa hiệp.

### 3.4.2. Cấu trúc gói tin, Nonce 13-byte và AAD 12-byte
Gói tin dữ liệu được thiết kế gọn nhẹ với tổng chiều dài truyền sóng:
$$L_{wire} = L_{payload} + L_{tag} \quad (+ L_{header})$$
Trong mô hình năng lượng vô tuyến, tải trọng gốc $64\text{ bytes}$ sau khi gắn thẻ xác thực CBC-MAC dài **8 bytes** sẽ có kích thước tải trọng truyền sóng là $72\text{ bytes}$ (hoặc $84\text{ bytes}$ nếu tính đầy đủ cả phần Header bất biến $12\text{ bytes}$ gồm `source_id` 4 bytes và `sequence_number` 8 bytes). Nhờ sử dụng chế độ Counter (AES-CTR), phần bản mã không cần đệm (*padding*) nên độ dài ciphertext giữ nguyên bằng plaintext gốc.

Để tránh truyền thêm 13 bytes Nonce qua kênh vô tuyến gây lãng phí băng thông, hệ thống áp dụng kỹ thuật **Zero-Overhead Deterministic Nonce**:
$$\text{Nonce (13 B)} = \text{source\_id (4 B)} \;\|\; \text{sequence\_number (8 B)} \;\|\; \texttt{0x00}\text{ (1 B)}$$
Đồng thời, chuỗi 12 bytes bất biến `source_id || sequence_number` được truyền trực tiếp qua tham số **AAD (*Associated Authenticated Data*)** (`PacketCrypto.build_aad()`) trong cả bước mã hóa tại nguồn lẫn bước giải mã tại Sink. Nhờ ràng buộc AAD, mọi hành vi sửa đổi 1 bit trên bản mã, trên thẻ xác thực 8 byte hoặc giả mạo địa chỉ nguồn/số thứ tự trên đường truyền đều làm quá trình xác thực tại Sink thất bại ngay lập tức (`CRYPTO_AUTH_FAILED`), ngăn chặn tuyệt đối dữ liệu giả mạo xâm nhập vào bộ tính ELQI.

### 3.4.3. Chi phí truyền thông, độ an toàn và kiểm thử tự động
Với tải trọng chuẩn $64\text{ bytes}$, việc bổ sung thẻ xác thực 8 bytes làm kích thước payload truyền vô tuyến tăng $12,5\%$ (lên $72\text{ bytes}$), tương đương $64\text{ bits}$ bổ sung làm tăng thời gian phát sóng lý thuyết khoảng $\frac{64}{250.000} = 0,256\text{ ms/hop}$ ở tốc độ vật lý $250\text{ kbps}$. Với thẻ xác thực 8 bytes ($64\text{ bits}$), xác suất kẻ tấn công đoán trúng thẻ hợp lệ chỉ ở mức $1/2^{64} \approx 5,42 \times 10^{-20}$, cân bằng tốt giữa độ an toàn mật mã và chi phí truyền thông trong WSN.

Ngoài ra, để phục vụ lưu trữ và khôi phục trạng thái mô phỏng dài ngày (`.wsnchk.gz`), tệp checkpoint sử dụng khung nhị phân thuần (`b"WSNCHK01"` 8 byte magic + 32 byte SHA-256 digest + payload nén Gzip) giúp xác minh tính toàn vẹn dữ liệu **trước khi** giải tuần tự, đồng thời bảo toàn nguyên vẹn khóa bí mật và bộ đếm `sequence_number` nhằm ngăn chặn lỗi tái sử dụng Nonce khi chạy tiếp tục.

## 3.5. Quy trình xử lý dữ liệu môi trường (Environment Pipeline)

### 3.5.1. Luồng xử lý 8 bước từ đo lường đến phân tích ELQI
Toàn bộ vòng đời của một mẫu đo môi trường từ lúc khởi tạo tại cảm biến cho đến khi hình thành bản đồ chất lượng sống ELQI tại trạm thu được tổ chức thành 8 bước tuần tự như minh họa trong **Hình 3.4**.

![Hình 3.4: Luồng xử lý dữ liệu môi trường 8 bước](figures/hinh_3_4_env_pipeline.png)  
*Hình 3.4. Kiến trúc luồng xử lý dữ liệu môi trường 8 bước từ đo lường tại cảm biến đến phân tích suy giảm ELQI tại Sink.*

Như trình bày ở **Hình 3.4**, hệ thống áp dụng nguyên tắc phân tách nghiêm ngặt tại Bước 4 và Bước 5: bộ thu thập `EnvironmentCollector` tách riêng danh sách dữ liệu sinh ra (`Generated`) và dữ liệu nhận hợp lệ (`Received`). Mọi gói tin bị rớt dọc đường hoặc thất bại trong quá trình giải mã `AES-128-CCM` tại Sink đều không được đưa vào bước nội suy IDW (Bước 6) hay tính điểm ELQI (Bước 7), qua đó phản ánh trung thực tác động của tầng mạng lên khả năng giám sát môi trường.

### 3.5.2. Mô hình hóa kịch bản biến thiên môi trường theo chu kỳ
Với quy ước 1 round = 1 giờ thực tế, chuỗi thời gian môi trường phản ánh đầy đủ chu kỳ ngày-đêm 24 giờ, hai đỉnh ô nhiễm giao thông sáng/chiều (08:00 và 18:00), chu kỳ 7 ngày (168 rounds) phục vụ đánh giá xu hướng suy giảm tuần ($\Delta\text{ELQI}$) và quá trình tự tương quan $\text{AR}(1)$ ($\rho = 0,72$). Hệ số tin cậy của mỗi phân khu tự động giảm khi mất tín hiệu kéo dài quá 6 giờ (`freshness_max_rounds = 6`).

---

# CHƯƠNG 4. THỰC NGHIỆM VÀ ĐÁNH GIÁ

## 4.1. Môi trường và tham số thực nghiệm

Toàn bộ các kịch bản mô phỏng trong chương này được thực thi trên nền tảng Python 3.11 với các thư viện tính toán khoa học chuyên dụng gồm `NetworkX`, `NumPy`, `Pandas`, `Cryptography` và `Matplotlib`. Để đảm bảo tính nhất quán, công bằng và khả năng tái lập kết quả tuyệt đối khi đối chứng giữa các giao thức định tuyến, **Bảng 4.1** tổng hợp đầy đủ bộ tham số cấu hình chuẩn của hệ thống (`config.yaml`) được áp dụng thống nhất xuyên suốt các thí nghiệm.

**Bảng 4.1.** Bộ tham số cấu hình hệ thống thực nghiệm

| Nhóm tham số | Tham số | Giá trị cấu hình | Ý nghĩa / Cơ sở lựa chọn |
| :--- | :--- | :---: | :--- |
| **Mạng & Topology** | Vùng triển khai | $2.000 \times 2.000\text{ m}$ | Mô phỏng khu vực quan trắc đô thị diện tích $4\text{ km}^2$ |
| | Quy mô nút mạng | $500\text{ Sensor} + 1\text{ Sink}$ | 5 loại cảm biến ($100\text{ nút/loại}$); Sink đặt tại $(1000, 1000)$ |
| | Hạt giống ngẫu nhiên | `random_seed = 42` | Bảo đảm cùng một cấu trúc mạng khi so sánh đối chứng |
| | Bán kính truyền dẫn ($R$) | $250\text{ m}$ | Đảm bảo đồ thị liên thông $100\%$ ($5.419$ cạnh, bậc TB $21,62$) |
| | Dung lượng pin ($E_0$) | $20,0\text{ J}$ | Cho phép quan sát đầy đủ hành vi vòng đời tới $10.000\text{ rounds}$ |
| | Tải trọng gói tin | $64\text{ bytes}$ ($512\text{ bits}$) | Kích thước gói telemetry chuẩn cho mạng IEEE 802.15.4 |
| | Quy ước thời gian | $1\text{ round} = 1\text{ giờ}$ | $24\text{ rounds/ngày}$; khung vòng đời chuẩn $10.000\text{ rounds}$ |
| **Mô hình Heinzelman** | $E_{elec}$ | $50\text{ nJ/bit}$ | Năng lượng mạch điện tử phát/nhận tiêu chuẩn |
| | $\epsilon_{fs}$ / $\epsilon_{mp}$ | $10\text{ pJ/bit/m}^2$ / $0,0013\text{ pJ/bit/m}^4$ | Hệ số khuếch đại free-space và multipath ($d_0 \approx 87,7\text{ m}$) |
| | Năng lượng nền ($E_{basal}$) | $0,0\text{ J/round}$ | Giả định chuẩn First-Order Radio Model (bỏ qua dòng rò ngủ) |
| **Định tuyến LB-ECMHR** | Ngưỡng năng lượng ($\alpha$) | $0,20$ ($E_{th} = 4,0\text{ J}$) | Bảo vệ $20\%$ pin dự phòng cho relay ở Giai đoạn 1 |
| | Ngưỡng dự phòng mềm ($\alpha_{soft}$) | $0,02$ ($E_{th,soft} = 0,40\text{ J}$) | Mở khóa có điều kiện khi Giai đoạn 1 hết đường |
| | Cửa sổ tải & Hysteresis | $W = 24$, $\beta = 2,0$, $\gamma = 1,2$ | Đánh giá tải trong 24 giờ gần nhất, chống dao động tuyến |
| | Giới hạn đi vòng ($\Delta H$) | $1\text{ hop}$ | Cho phép đi vòng tối đa $+1\text{ chặng}$ để tránh nút quá tải |
| **Bảo mật & ELQI** | Mã hóa gói tin | `AES-128-CCM-8` | Thẻ xác thực $8\text{ B}$, AAD $12\text{ B}$, Nonce $13\text{ B}$ ($0\text{ B}$ overhead) |
| | Nội suy & Phân khu | IDW ($p = 2$, lưới $70 \times 70$) | $100$ phân khu ($200 \times 200\text{ m}$), bán kính hỗ trợ $450\text{ m}$ |
| | Trọng số ELQI (từ EPI) | T: $44,4\%$, PM2.5: $25,2\%$, Nước: $13,3\%$, Gió: $9,0\%$, Ẩm: $8,1\%$ | Đồng bộ trực tiếp với quy đổi EPI tại Bảng 2.5 |

Trong **Bảng 4.1**, các tham số mạch vô tuyến ($E_{elec}, \epsilon_{fs}, \epsilon_{mp}$) được giữ nguyên theo công trình chuẩn của Heinzelman (2000) để kết quả có thể đối chiếu trực tiếp với các nghiên cứu về WSN. Với kích thước vùng $2.000 \times 2.000\text{ m}$, việc bố trí $500$ nút ở bán kính $R = 250\text{ m}$ tạo nên mạng liên thông toàn vẹn với $26$ nút trong vành đai 1-hop quanh Sink, đảm bảo độ dư thừa liên kết đủ lớn để kiểm chứng hiệu quả chuyển hướng đi vòng $\Delta H = 1$ của LB-ECMHR. Đồng thời, mức năng lượng $E_0 = 20,0\text{ J}$ cùng giả định $E_{basal} = 0,0\text{ J/round}$ giúp cô lập hoàn toàn ảnh hưởng của tiêu hao truyền dẫn đa chặng và sự hình thành *Energy Hole* trong suốt chu kỳ quan sát 10.000 rounds.

## 4.2. Kịch bản thực nghiệm và phân tích chuyên đề

### 4.2.1. Thiết lập đối chứng giữa Minimum-Hop và LB-ECMHR
Trên cùng topology chuẩn (Seed 42, $E_0 = 20,0\text{ J}$, $R = 250\text{ m}$, gói tin $64\text{ bytes}$), hệ thống tiến hành chạy song song giao thức đối chứng `Minimum-Hop` và giao thức đề xuất `LB-ECMHR` trong 10.000 rounds để đánh giá hiệu năng định tuyến thuần túy (tắt crypto ở bước này để đo độc lập tầng định tuyến), sau đó chạy kịch bản tích hợp `AES-128-CCM-8` để đánh giá đồng thời bảo mật và bản đồ chất lượng sống ELQI. **Bảng 4.2** tổng hợp các giả thuyết kỳ vọng trước khi phân tích số liệu thực tế.

**Bảng 4.2.** Các chỉ số kỳ vọng khi sử dụng LB-ECMHR so với Minimum-Hop

| Chỉ số | Kỳ vọng ở LB-ECMHR | Cơ sở lý thuyết |
| :--- | :--- | :--- |
| **PDR giai đoạn đầu (trước FND)** | Tương đương ($100\%$) | Mạng còn dồi dào năng lượng, chưa xuất hiện nút chết. |
| **Thời điểm FND** | Muộn hơn rõ rệt | Bảo vệ ngưỡng $\alpha = 0,20$ và xoay vòng tải tránh nút yếu cận Sink. |
| **Mức độ Energy Hole** | Giảm đáng kể | Lưu lượng được san sẻ qua nhiều relay trong vành đai 1-hop và 2-hop. |
| **Tổng dữ liệu & hiệu suất bit/J** | Cao hơn | Duy trì mạng khỏe lâu hơn, giảm tổn thất do sập đường đột ngột. |
| **Số hop trung bình** | Tương đương hoặc tăng nhẹ | Có chọn tuyến vòng $+1\text{ hop}$ để tránh điểm nóng trong giới hạn $\Delta H = 1$. |

Các giả thuyết trong **Bảng 4.2** đóng vai trò khung kiểm chứng cho từng biểu đồ thực nghiệm ở các mục tiếp theo; mọi sự sai khác (ví dụ hiện tượng số hop trung bình toàn vòng đời bị ảnh hưởng bởi *Survivorship Bias*) sẽ được bóc tách và giải thích định lượng rõ ràng.

### 4.2.2. Phân tích hiện tượng Energy Hole theo khoảng cách tới Sink
Để kiểm chứng trực tiếp khả năng giải tỏa điểm nóng năng lượng, **Hình 4.1** biểu diễn mức năng lượng còn lại của toàn bộ 500 cảm biến theo khoảng cách tới Sink tại thời điểm xuất hiện nút chết đầu tiên (FND) và các mốc cuối chu kỳ quan sát 10.000 rounds.

![Hình 4.1: Phân tích hiện tượng Energy Hole trên cấu hình chuẩn 20 J](figures/hinh_4_1_energy_hole_fixed.png)  
*Hình 4.1. Phân bố năng lượng còn lại của 500 cảm biến theo khoảng cách tới Sink (E₀ = 20,0 J, R = 250 m, gói 64 B) tại mốc FND và cuối chu kỳ 10.000 rounds.*

Như thể hiện ở **Hình 4.1**, tại mốc FND (đồ thị bên trái), thuật toán `Minimum-Hop` ghi nhận nút chết đầu tiên ngay tại **Round 102** trong vùng bán kính $< 250\text{ m}$ quanh Sink, trong khi phần lớn các nút từ $400\text{ m}$ đến $1.400\text{ m}$ vẫn còn gần nguyên $18 - 20\text{ J}$. Điều này cho thấy các luồng lưu lượng của `Minimum-Hop` bị khóa chặt vào một số ít relay cố định sát Sink, khiến chúng nhanh chóng cạn kiệt pin. Ngược lại, `LB-ECMHR` nhờ cơ chế bảo vệ ngưỡng năng lượng và xoay vòng tải liên tục đã trì hoãn được mốc FND tới tận **Round 1.215** — kéo dài thời gian vận hành nguyên vẹn của mạng **gấp $11,9$ lần**. Đồng thời, đường xu hướng năng lượng của `LB-ECMHR` trong vùng $250 - 1.200\text{ m}$ phân bố trải đều hơn đáng kể, chứng tỏ năng lượng toàn mạng được huy động đồng bộ thay vì bị cô lập vô ích. Đến hết 10.000 rounds (hai đồ thị bên phải), `LB-ECMHR` chỉ có **45 nút chết ($9,0\%$)**, giảm **$54,1\%$** so với **98 nút chết ($19,6\%$)** của `Minimum-Hop`.

### 4.2.3. Ảnh hưởng của định tuyến đến thu thập dữ liệu môi trường
Sự suy giảm kết nối do *Energy Hole* tác động trực tiếp đến số lượng bản tin môi trường thu nhận được tại Sink. **Hình 4.2** tổng hợp sản lượng mẫu đo thu được trên từng loại cảm biến và tỷ lệ nhận tin theo 4 dải khoảng cách địa lý từ Sink ra vùng biên.

![Hình 4.2: Ảnh hưởng của định tuyến đến thu thập dữ liệu môi trường](figures/hinh_4_2_network_env_impact.png)  
*Hình 4.2. So sánh tổng số mẫu môi trường thu được trên 5 loại cảm biến (A) và tỷ lệ nhận tin theo 4 dải khoảng cách địa lý ở giai đoạn giữa (B) và cuối chu kỳ (C).*

Từ kết quả trên **Hình 4.2**, ở Đồ thị (A), tổng số gói tin môi trường đến được Sink trong 10.000 rounds khi dùng `LB-ECMHR` đạt **689.367 mẫu**, vượt trội hơn **+29.593 mẫu (+4,5%)** so với `Minimum-Hop` (659.774 mẫu) và phân bổ ổn định trên cả 5 nhóm chỉ số quan trắc. Đồ thị (B) cho thấy sự phân hóa rõ rệt giữa các vòng khoảng cách ở giai đoạn sau FND: các nút nằm trong vùng cận Sink ($< 300\text{ m}$) duy trì tỷ lệ nhận tin rất cao ($93,5\%$ ở Minimum-Hop và $89,7\%$ ở LB-ECMHR) do có khả năng truyền thẳng 1-hop. Tuy nhiên, đối với vùng trung tâm ($300 - 600\text{ m}$) và vùng ngoại vi ($> 600\text{ m}$), ngay khi các nút cầu nối quanh Sink đồng loạt chạm ngưỡng cạn pin ở giai đoạn cuối (Đồ thị C), toàn bộ đường truyền đa chặng từ vùng xa đều bị cắt đứt về $0\%$. Vì vậy, việc kéo dài được giai đoạn hoạt động trước FND thêm hơn $1.100$ giờ ở LB-ECMHR có ý nghĩa quyết định đối với tổng sản lượng dữ liệu thu thập được từ vùng ngoại vi.

### 4.2.4. Tác động của định tuyến đến chỉ số ELQI và độ phủ quan trắc
Để quan sát trực tiếp sự liên kết giữa tầng mạng và chất lượng bản đồ ELQI khi vận hành đầy đủ cả lớp bảo mật `AES-128-CCM-8` (tức tải trọng truyền sóng $72\text{ bytes}$), **Hình 4.3** theo dõi diễn tiến điểm ELQI theo hai vùng khoảng cách (gần Sink $< 400\text{ m}$ và xa Sink $> 800\text{ m}$) cùng tỷ lệ phần trăm phân khu đạt chuẩn độ tin cậy ($C(z, t) \ge 0,45$) xuyên suốt 2.500 rounds.

![Hình 4.3: Tác động của định tuyến đến chỉ số ELQI và độ phủ quan trắc](figures/hinh_4_3_elqi_routing_impact_way1.png)  
*Hình 4.3. So sánh điểm ELQI vùng gần/xa Sink và tỷ lệ phân khu đạt chuẩn tin cậy tính ELQI (Conf ≥ 45%) qua 2.500 rounds khi kích hoạt AES-128-CCM-8.*

Kết quả trên **Hình 4.3** phản ánh chính xác tác động kép của lớp bảo mật và giao thức định tuyến: khi bật `AES-128-CCM-8` (+8 bytes thẻ xác thực), mức FND dịch chuyển tỷ lệ thuận khoảng $12\%$ từ Round 102 xuống **Round 90** ở `Minimum-Hop` và từ Round 1.215 xuống **Round 1.075** ở `LB-ECMHR`. Trong toàn bộ $1.075$ rounds đầu tiên (Đồ thị A, B, C), cả vùng gần Sink và vùng xa Sink đều duy trì độ phủ quan trắc ổn định với điểm ELQI trung bình khoảng $86,5$ điểm. Tại Đồ thị (D), khi vành đai cầu nối suy giảm pin mạnh, tỷ lệ phân khu đạt chuẩn tin cậy của `Minimum-Hop` rơi xuống dưới $50\%$ tại **Round 1.075** và về $0\%$ ở Round 1.200; trong khi `LB-ECMHR` giữ vững ngưỡng $\ge 50\%$ lâu hơn tới **Round 1.100** và tại mốc Round 1.200 vẫn bảo toàn được **$16\%$** số phân khu có dữ liệu tươi đáng tin cậy quanh vùng trung tâm trước khi mặt cắt quanh Sink cạn pin hoàn toàn.

### 4.2.5. Đánh giá chi phí thực nghiệm của cơ chế mã hóa AES-128-CCM-8
Để lượng hóa chính xác cái giá phải trả về năng lượng và độ trễ khi tích hợp bảo mật đầu-cuối, nhóm thực nghiệm chạy đối chứng có kiểm soát 50 rounds ($25.000$ gói tin) trên mạng 500 nút định tuyến `LB-ECMHR` giữa hai chế độ: *Plaintext* ($64\text{ bytes}$) và *AES-128-CCM-8* ($72\text{ bytes}$). Kết quả đo đạc được minh họa trực quan trong **Hình 4.4** và tổng hợp chi tiết ở **Bảng 4.3**.

![Hình 4.4: Chi phí kích thước gói tin và kết quả đối chứng thực nghiệm AES-128-CCM-8](figures/chart_crypto_overhead.png)  
*Hình 4.4. (a) Tỷ lệ tăng kích thước gói tin theo độ dài payload khi gắn thẻ xác thực 8 byte; (b) So sánh thực nghiệm năng lượng tiêu thụ, độ trễ đầu-cuối và PDR giữa Plaintext và AES-128-CCM-8.*

**Bảng 4.3.** Kết quả đối chứng thực nghiệm giữa chế độ Plaintext và AES-128-CCM-8 (50 rounds)

| Chỉ số đánh giá ($25.000$ gói tin) | Chế độ Plaintext | Chế độ AES-128-CCM-8 | Chênh lệch (Overhead) |
| :--- | :---: | :---: | :---: |
| **Kích thước tải trọng truyền sóng** | $64\text{ bytes}$ | $72\text{ bytes}$ | **+$8\text{ bytes}$ (+$12,5\%$)** |
| **Tỷ lệ phân phát gói tin (PDR)** | $100,0\%$ | $100,0\%$ | **$0,0\%$ ($0$ lỗi xác thực)** |
| **Độ trễ trung bình đầu-cuối (E2E)** | $12,22\text{ ms}$ | $13,26\text{ ms}$ | **+$1,04\text{ ms}$ (+$8,5\%$)** |
| **Tổng năng lượng vô tuyến tiêu thụ** | $150,19\text{ J}$ | $168,96\text{ J}$ | **+$18,77\text{ J}$ (+$12,5\%$)** |
| **Năng lượng CPU mã hóa toàn mạng** | $0,0\text{ J}$ | $0,00036\text{ J}$ ($0,36\text{ mJ}$) | **$\sim 14,4\text{ nJ/gói}$** |

Từ **Hình 4.4** và **Bảng 4.3**, có thể rút ra hai kết luận quan trọng. Thứ nhất, chi phí tính toán mật mã trên CPU cảm biến là cực kỳ nhỏ, chỉ tiêu tốn $0,36\text{ mJ}$ cho toàn bộ $25.000$ gói tin (tốc độ xử lý đạt $\sim 49.735\text{ gói/giây}$ khi mã hóa và $\sim 50.354\text{ gói/giây}$ khi giải mã trên môi trường thử nghiệm), nhờ hoàn toàn không phát sinh tính toán tại các nút trung gian. Thứ hai, mức tăng năng lượng vô tuyến $+12,5\%$ và độ trễ $+1,04\text{ ms}$ khớp hoàn toàn với dự đoán lý thuyết từ việc phát thêm $64\text{ bits}$ thẻ xác thực qua tuyến trung bình 4 hop, trong khi vẫn giữ nguyên **PDR = 100%** và ngăn chặn triệt để gói tin bị giả mạo xâm nhập vào dữ liệu ELQI.

## 4.3. Kết quả thực nghiệm và thảo luận tổng hợp

### 4.3.1. Bảng so sánh hiệu năng mạng tổng thể và phân bố bước nhảy
Tổng hợp toàn bộ quá trình đối chứng 10.000 rounds trên cấu hình chuẩn ($E_0 = 20,0\text{ J}$, $R = 250\text{ m}$, $64\text{ bytes}$), **Bảng 4.4** trình bày so sánh định lượng đầy đủ giữa `Minimum-Hop` và `LB-ECMHR`.

**Bảng 4.4.** Bảng tổng hợp so sánh hiệu năng mạng giữa Minimum-Hop và LB-ECMHR trên 10.000 rounds

| Chỉ số hiệu năng (10.000 rounds) | Minimum-Hop | LB-ECMHR | Mức chênh lệch (LB-ECMHR vs MH) |
| :--- | :---: | :---: | :---: |
| **Vòng có nút chết đầu tiên (FND)** | Round 102 | **Round 1.215** | **+1.113 rounds (gấp $11,9\times$)** |
| **Số nút chết cuối kỳ (Dead Nodes)** | $98$ nút ($19,6\%$) | **$45$ nút ($9,0\%$)** | **-$53$ nút (-$54,1\%$)** |
| **Tổng số gói tin sinh ra (Generated)** | $4.100.979$ gói | $4.630.751$ gói | +$529.772$ gói (+$12,9\%$) |
| **Tổng gói tin đến Sink (Delivered)** | $659.774$ gói | **$689.367$ gói** | **+$29.593$ gói (+$4,5\%$)** |
| **Tổng năng lượng tiêu thụ (Joules)** | $3.905,72\text{ J}$ | **$3.813,61\text{ J}$** | **-$92,11\text{ J}$ (-$2,4\%$)** |
| **Hiệu suất năng lượng (bit/J)** | $86.489,7\text{ bit/J}$ | **$92.551,7\text{ bit/J}$** | **+$6.062,0\text{ bit/J}$ (+$7,0\%$)** |
| **Số chặng (Hop) trung bình** | $4,35$ hops | **$4,23$ hops** | -$0,12$ hops (-$2,8\%$) |

Số liệu tại **Bảng 4.4** khẳng định ưu thế toàn diện của `LB-ECMHR`: không chỉ bảo toàn phần cứng tốt hơn rõ rệt (trì hoãn FND $11,9\times$ và giảm hơn một nửa số nút chết cuối kỳ), giao thức đề xuất còn chuyển giao thành công nhiều dữ liệu hơn (+$29.593$ gói) với tổng mức tiêu thụ pin thấp hơn (-$92,11\text{ J}$), giúp hiệu suất sử dụng năng lượng toàn mạng tăng **+7,0%**. Đáng chú ý, chỉ số số chặng trung bình của LB-ECMHR ($4,23$ hops) hơi thấp hơn Minimum-Hop ($4,35$ hops) dù có cơ chế đi vòng $+1\text{ hop}$. Nguyên nhân là hiện tượng **thiên lệch sống sót (*Survivorship Bias*)**: ở các vòng cuối sau khi mạng mất kết nối đa chặng, chỉ còn nhóm nút gần Sink truyền 1-hop tiếp tục gửi gói tin thành công về đích, kéo giá trị trung bình cộng gộp toàn chu kỳ xuống thấp.

Để bóc tách rõ diễn biến theo không gian của tỷ lệ giao gói trước và sau khi nút đầu tiên chết, **Hình 4.5** trực quan hóa đường cong PDR trên 4 dải cự ly địa lý.

![Hình 4.5: So sánh tỷ lệ nhận tin PDR theo 4 vùng khoảng cách địa lý](figures/hinh_4_4_pdr_by_distance.png)  
*Hình 4.5. Đường biểu diễn tỷ lệ phân phát gói tin PDR theo 4 dải khoảng cách từ cận Sink đến vùng biên trước và sau mốc FND.*

Quan sát **Hình 4.5** cho thấy, trước mốc FND (đường màu xanh lục), cả hai giao thức đều duy trì đường truyền hoàn hảo với **PDR = 100%** ở mọi khoảng cách từ cận Sink đến vùng biên $> 1.000\text{ m}$. Tuy nhiên, giai đoạn lý tưởng này ở `LB-ECMHR` kéo dài tới $1.215$ rounds so với chỉ $102$ rounds ở `Minimum-Hop`. Sau khi vượt quá ngưỡng cạn pin của vành đai cầu nối, vùng cận Sink ($< 300\text{ m}$) vẫn đạt PDR gần $90\% - 93,5\%$ nhờ liên kết trực tiếp, trong khi các vùng từ $300\text{ m}$ trở ra suy giảm nhanh chóng do thiếu nút chuyển tiếp trung gian.

Song song với tỷ lệ giao gói theo không gian, **Hình 4.6** đối chiếu biến thiên số lượng gói tin sinh ra và nhận thành công theo thời gian cùng phân bố phần trăm số bước nhảy của hai giao thức.

![Hình 4.6: So sánh số gói tin sinh ra/nhận và phân bố số Hop](figures/hinh_4_10_packets_and_hops.png)  
*Hình 4.6. Biến thiên số gói tin sinh ra và giao thành công theo từng round (A) và phân bố tỷ lệ số bước nhảy tới Sink (B) qua 10.000 rounds.*

Trên **Hình 4.6(A)**, đường lưu lượng nhận thành công của `LB-ECMHR` giữ vững trần 500 gói/round dài gấp hơn 10 lần trước khi bắt đầu suy giảm, giúp mạng duy trì trạng thái thu thập dữ liệu toàn diện lâu hơn hẳn `Minimum-Hop`. Trong **Hình 4.6(B)**, phân bố số bước nhảy của cả hai giao thức tập trung chủ yếu trong dải từ 1 đến 6 hop với đỉnh phân bố ở 4–5 hop, xác nhận rằng cơ chế giới hạn đi vòng $\Delta H = 1\text{ hop}$ của LB-ECMHR giúp phân tán tải mà vẫn không gây phình đường truyền sang các tuyến quá dài.

### 4.3.2. Kết quả nội suy không gian, ELQI, suy giảm và độ tin cậy dữ liệu
Trên kịch bản thu thập dữ liệu môi trường kéo dài 192 rounds (8 ngày mô phỏng) với lớp bảo mật `AES-128-CCM-8` được kích hoạt toàn phần, hệ thống tiến hành nội suy IDW ($p = 2$, lưới $70 \times 70$) từ các mẫu đo xác thực thành công tại Sink. **Hình 4.7** trình bày đồng thời 5 bản đồ nhiệt không gian tương ứng với 5 thông số môi trường tại thời điểm Round 192.

![Hình 4.7: Bản đồ nhiệt nội suy không gian IDW 5 chỉ số môi trường](figures/hinh_4_5_env_5_heatmaps.png)  
*Hình 4.7. Kết quả nội suy IDW trên lưới 70×70 cho 5 thông số môi trường (Nhiệt độ, Độ ẩm, PM2.5, Gió, Chất lượng nước) tại Round 192.*

Qua **Hình 4.7**, thuật toán IDW tái tạo sắc nét đặc trưng phân hóa không gian của vùng mô phỏng $2.000 \times 2.000\text{ m}$:
- **Nhiệt độ** dao động từ $26,86^\circ\text{C}$ đến $32,39^\circ\text{C}$ (trung bình $29,20^\circ\text{C}$), nổi bật vùng đảo nhiệt đô thị ở phía Đông Nam.
- **Độ ẩm** biến thiên ngược chiều với nhiệt độ trong khoảng $62,78\% - 82,23\%$ (trung bình $70,41\%$), đạt mức cao hơn tại khu vực cây xanh phía Tây Bắc.
- **Bụi mịn $\text{PM}_{2.5}$** đạt đỉnh cục bộ tới $73,84\,\mu\text{g/m}^3$ (trung bình $34,48\,\mu\text{g/m}^3$) ngay tại khu công nghiệp phía Đông Bắc $(1560, 1360)$ và trục giao thông mật độ cao.
- **Tốc độ gió** phân bố từ $1,17\text{ m/s}$ đến $3,60\text{ m/s}$ (trung bình $2,62\text{ m/s}$), thấp hơn ở vùng khuất gió trung tâm.
- **Chất lượng nguồn nước** đạt trung bình $71,94$ điểm nhưng sụt giảm cục bộ xuống tới $23,11$ điểm tại hai điểm xả thải công nghiệp ở phía Bắc.

Từ 5 lớp bản đồ thành phần trên, hệ thống tổng hợp theo bộ trọng số chuẩn hóa từ EPI (Bảng 2.5) để xây dựng bản đồ Chỉ số Chất lượng Sống ELQI trên 100 phân khu như thể hiện tại **Hình 4.8**.

![Hình 4.8: Bản đồ Chỉ số Chất lượng Sống ELQI 100 phân khu](figures/hinh_4_7_elqi_100_zones_fixed.png)  
*Hình 4.8. Bản đồ Chỉ số Chất lượng Sống ELQI trên lưới 10×10 (100 phân khu Z001–Z100) tại Round 192 theo bộ trọng số EPI.*

Kết quả ở **Hình 4.8** cho thấy điểm ELQI trên toàn bộ 100 phân khu (`Z001`–`Z100`) dao động từ **$76,7$ đến $94,2$ điểm** với giá trị trung bình đạt **$87,8$ điểm**. Trong đó, **$95/100$ phân khu** đạt xếp hạng **Rất tốt ($\ge 80$)** (màu xanh đậm) và **$5/100$ phân khu** đạt mức **Tốt ($65 - 79,9$)** (màu xanh nhạt) tập trung đúng tại góc Đông Bắc nơi giao thoa giữa điểm nóng bụi mịn $\text{PM}_{2.5}$ khu công nghiệp và vùng suy giảm chất lượng nước. Việc ánh xạ màu rời rạc theo đúng 5 ngưỡng đánh giá giúp khoanh vùng trực quan những ô quản lý đang chịu áp lực môi trường cao hơn mặt bằng chung.

Để đánh giá xu hướng biến đổi theo thời gian, **Hình 4.9** biểu diễn bản đồ suy giảm chất lượng môi trường $\Delta\text{ELQI}$ khi đối chiếu giá trị tại Round 192 với thời điểm cách đó đúng 1 tuần (168 rounds trước đó).

![Hình 4.9: Bản đồ xu hướng suy giảm chất lượng môi trường 10×10 Zones](figures/hinh_4_6_degradation_map_fixed.png)  
*Hình 4.9. Bản đồ xu hướng suy giảm chất lượng môi trường ΔELQI trên 100 phân khu (so sánh với 7 ngày trước — 168 rounds).*

Như minh họa trong **Hình 4.9**, sự thay đổi $\Delta\text{ELQI}$ giữa hai chu kỳ cách nhau đúng 168 giờ phản ánh các biến động nhỏ theo pha thời gian và nhiễu ngẫu nhiên trên toàn vùng quản lý, không xuất hiện điểm dị thường hay lỗi biên tại hàng trên cùng và cột ngoài cùng như trong các phiên bản xử lý lưới trước đây. Nếu một khu vực xảy ra sự cố ô nhiễm đột ngột kéo giảm điểm ELQI quá $-8,0$ điểm (với điều kiện độ tin cậy đạt chuẩn $\ge 0,45$), hệ thống sẽ tự động kích hoạt cảnh báo suy giảm nghiêm trọng tại đúng tọa độ phân khu đó.

Nhằm kiểm chứng tính vững chắc thống kê của các ước lượng ELQI nêu trên, **Hình 4.10** trình bày bản đồ phân bố mức độ tin cậy dữ liệu nội suy trên toàn bộ 100 phân khu tại cùng thời điểm đánh giá.

![Hình 4.10: Bản đồ mức độ tin cậy dữ liệu nội suy 10×10 Zones](figures/hinh_4_8_confidence_map_fixed.png)  
*Hình 4.10. Bản đồ mức độ tin cậy dữ liệu nội suy (Confidence Map) trên 100 phân khu tại Round 192.*

Từ **Hình 4.10**, có thể thấy chỉ số độ tin cậy trên toàn bộ 100 phân khu nằm trong khoảng **$79,2\%$ đến $94,2\%$**, cao hơn rất nhiều so với ngưỡng cảnh báo thiếu dữ liệu $45\%$. Những phân khu có mật độ cảm biến lân cận dày (trong bán kính $450\text{ m}$) đạt độ tin cậy vượt $90\%$, trong khi các ô sát rìa bản đồ giữ mức ổn định quanh $80\% - 85\%$. Kết quả này xác nhận rằng khi mạng cảm biến giữ được kết nối toàn vẹn, thuật toán nội suy IDW cho độ tin cậy cao đồng đều trên cả vùng lõi lẫn vùng biên.

Cuối cùng, **Hình 4.11** theo dõi diễn tiến theo thời gian thực của cả 5 thông số môi trường thu nhận được tại Sink xuyên suốt 192 giờ liên tục (8 ngày mô phỏng).

![Hình 4.11: Chuỗi thời gian 5 chỉ số môi trường tại Sink](figures/hinh_4_9_env_5_timeseries.png)  
*Hình 4.11. Biến thiên chuỗi thời gian thực tế của 5 thông số môi trường thu nhận tại Sink qua 192 giờ (kèm dải phân vị P10–P90).*

Quan sát **Hình 4.11** cho thấy chuỗi dữ liệu thu nhận tại Sink tái hiện trọn vẹn động lực học tự nhiên của môi trường đô thị: đường trung bình nhiệt độ và độ ẩm dao động ngược pha rõ rệt với chu kỳ 24 giờ; đường nồng độ $\text{PM}_{2.5}$ xuất hiện các xung tăng nhẹ vào hai khung giờ cao điểm giao thông trong ngày và phồng lên vào đợt ô nhiễm giữa tuần (quanh ngày thứ 3 – thứ 4); đồng thời dải phân vị P10–P90 phản ánh sự phân hóa tự nhiên giữa vùng cây xanh trong lành và vùng công nghiệp phát thải, chứng minh quy trình sinh mẫu – truyền dẫn – giải mã – thu thập hoạt động ổn định và nhất quán.

### 4.3.3. Ưu điểm của giao thức LB-ECMHR
Tổng hợp từ các thực nghiệm trên, giao thức LB-ECMHR thể hiện 4 ưu điểm nổi bật:
1. **Trì hoãn đáng kể thời điểm nút chết đầu tiên (FND) và giảm nút chết cuối kỳ:** Nhờ loại bỏ nút `LOW_ENERGY` khỏi tập relay ở Giai đoạn 1 và san tải qua các láng giềng khỏe, FND được kéo dài gấp **$11,9$ lần** (Round 1.215 vs Round 102) và số nút chết sau 10.000 rounds giảm **$54,1\%$** (45 vs 98 nút).
2. **Nâng cao đồng thời sản lượng dữ liệu và hiệu suất năng lượng:** Giao thức chuyển giao thành công nhiều hơn **+29.593 gói tin** với mức tiêu thụ pin thấp hơn **92,11 J**, đưa hiệu suất năng lượng đạt **$92.551,7\text{ bit/J}$** (+$7,0\%$ so với Minimum-Hop).
3. **Kiểm soát chặt chẽ độ dài tuyến và ổn định định tuyến:** Ràng buộc đi vòng tối đa $\Delta H = 1\text{ hop}$ giữ số chặng trung bình trong giới hạn an toàn ($4,23$ hops), trong khi bộ trễ kép Hysteresis ($\beta = 2,0, \gamma = 1,2$) ngăn ngừa hiện tượng dao động tuyến liên tục.
4. **Duy trì chất lượng giám sát môi trường lâu dài hơn:** Bảo toàn tính liên tục của bản đồ nhiệt và vùng phủ ELQI tin cậy lâu hơn hẳn Minimum-Hop trong các giai đoạn mạng chịu tải cao.

### 4.3.4. Hạn chế của giao thức LB-ECMHR
Bên cạnh những ưu điểm đã chứng minh, thực nghiệm cũng làm rõ một số giới hạn kỹ thuật của LB-ECMHR:
1. **Chi phí tính toán và bộ nhớ bảng định tuyến cao hơn:** Trong khi Minimum-Hop chỉ cần chạy một lần duyệt BFS đơn giản với độ phức tạp $O(V + E)$ và giữ một nút kế tiếp cố định, LB-ECMHR phải duy trì thống kê cửa sổ trượt $W = 24$ rounds cho toàn bộ 500 nút, cập nhật định kỳ hai đồ thị con ($G_E, G_B$) và lưu tập các tuyến ứng viên đồng hạng để phân xử tải/năng lượng.
2. **Phụ thuộc vào cấu trúc vật lý của vành đai 1-hop:** Trong mạng có trạm Sink cố định, dù thuật toán cân bằng tải tốt đến đâu thì mọi luồng dữ liệu vẫn buộc phải đi qua 26 nút nằm trong bán kính $250\text{ m}$ quanh Sink. Khi toàn bộ vành đai này đồng loạt tiến sát ngưỡng cạn pin ở giai đoạn muộn, vùng ngoại vi vẫn suy giảm nhanh khả năng chuyển tiếp đa chặng.
3. **Tác động của ngưỡng bảo vệ ở chế độ khóa cứng:** Nếu tắt cơ chế dự phòng mềm (`allow_low_energy_fallback = false`), việc khóa cứng $20\%$ pin tại các nút cầu nối quanh Sink sẽ làm mất đường đa chặng sớm hơn khi vành đai này chạm ngưỡng `LOW_ENERGY`, đánh đổi trực tiếp giữa thời gian sống phần cứng và độ dài thời gian cung cấp dịch vụ quan trắc.

### 4.3.5. Ưu điểm của cơ chế mã hóa AES-128-CCM-8
1. **Bảo vệ đầu-cuối với chi phí CPU bằng 0 tại relay:** Chỉ mã hóa một lần tại cảm biến nguồn và giải mã một lần tại Sink, giải phóng hoàn toàn các nút chuyển tiếp trung gian khỏi gánh nặng tính toán và nguy cơ lộ khóa bí mật.
2. **Tối ưu băng thông nhờ Zero-Overhead Deterministic Nonce:** Tái tạo Nonce 13-byte trực tiếp từ Header sẵn có giúp tiết kiệm hoàn toàn 13 bytes truyền qua sóng vô tuyến trên mỗi gói tin, chỉ tốn đúng 8 bytes thẻ xác thực.
3. **Bảo vệ đồng thời tính bí mật và toàn vẹn Header (AAD):** Ràng buộc chặt `source_id || sequence_number` vào AAD 12-byte giúp phát hiện chính xác $100\%$ hành vi sửa đổi 1 bit payload, thẻ xác thực hoặc giả mạo nguồn phát, bảo vệ sạch sẽ đầu vào cho hệ thống đánh giá ELQI.

### 4.3.6. Hạn chế của cơ chế mã hóa AES-128-CCM-8
1. **Phụ thu năng lượng vô tuyến theo thẻ xác thực cố định:** Việc gắn thêm cố định 8 bytes thẻ xác thực làm tăng $+12,5\%$ kích thước tải trọng truyền sóng đối với gói tin chuẩn $64\text{ bytes}$, kéo theo tổng năng lượng phát/nhận vô tuyến tăng $+12,5\%$ và dịch chuyển nhẹ mốc FND dài hạn từ Round 1.215 về Round 1.075.
2. **Sử dụng khóa bí mật tĩnh và không che giấu Header định tuyến:** Để relay đọc được địa chỉ chuyển tiếp, phần Header định danh không được mã hóa bí mật (chỉ được bảo vệ toàn vẹn qua AAD). Đồng thời, cơ chế hiện tại sử dụng khóa đối xứng nạp sẵn; khi triển khai quy mô thực tế cần tích hợp thêm giao thức phân phối và xoay vòng khóa định kỳ.

---

# CHƯƠNG 5. KẾT LUẬN

## 5.1. Tóm tắt các đóng góp chính

Đề tài đã hoàn thành việc thiết kế, cài đặt mô phỏng và đánh giá thực nghiệm một hệ thống mạng cảm biến không dây tích hợp đa tầng gồm ba đóng góp kỹ thuật trọng tâm:
1. **Mô hình mạng và giao thức định tuyến cân bằng tải LB-ECMHR:** Thiết lập môi trường mô phỏng WSN 500 nút ($2.000 \times 2.000\text{ m}$, $R = 250\text{ m}$, $E_0 = 20,0\text{ J}$, mô hình năng lượng Heinzelman) và hoàn thiện giao thức `LB-ECMHR` kết hợp ngưỡng năng lượng hai giai đoạn ($\alpha = 0,20 \to \alpha_{soft} = 0,02$), bộ theo dõi tải cửa sổ trượt $W = 24$ có trễ kép Hysteresis ($\beta = 2,0, \gamma = 1,2$) và giới hạn đi vòng $\Delta H = 1\text{ hop}$. Qua kiểm chứng 10.000 rounds, LB-ECMHR kéo dài mốc FND gấp $11,9\times$, giảm $54,1\%$ số nút chết và tăng hiệu suất năng lượng lên $92.551,7\text{ bit/J}$ (+$7,0\%$).
2. **Tầng bảo mật gói tin nhẹ AES-128-CCM-8 đầu-cuối:** Tích hợp thành công cơ chế mã hóa có xác thực với thẻ 8 byte, Nonce 13 byte tái tạo tất định không tốn băng thông, AAD 12 byte bảo vệ Header bất biến và chuyển tiếp trong suốt qua relay. Thực nghiệm đối chứng chứng minh mức tiêu thụ CPU cực thấp ($0,36\text{ mJ}$ cho $25.000$ gói tin) và bảo toàn PDR $100\%$, đi kèm cơ chế lưu/khôi phục checkpoint nhị phân `WSNCHK01` kiểm tra SHA-256 trước khi giải tuần tự.
3. **Quy trình thu thập, nội suy không gian IDW và đánh giá ELQI:** Xây dựng pipeline khép kín gắn kết chặt chẽ chất lượng truyền dẫn tầng mạng với độ tin cậy giám sát môi trường tại Sink thông qua nội suy IDW ($p = 2$), bộ trọng số ELQI quy đổi từ khung chuẩn EPI, phân tích suy giảm chu kỳ 7 ngày và đánh giá độ tin cậy 100 phân khu.

## 5.2. Hướng phát triển trong tương lai

Để nâng cao hơn nữa giá trị khoa học và khả năng ứng dụng thực tế của hệ thống, nhóm định hướng bốn hướng mở rộng tiếp theo:
1. **Triển khai mô hình Trạm thu di động (Mobile Sink):** Cho phép Sink di chuyển theo quỹ đạo định sẵn hoặc ghé thăm các điểm tập kết dữ liệu nhằm dịch chuyển liên tục vùng nút cổ chai, giải quyết triệt để giới hạn vật lý của vành đai 1-hop cố định.
2. **Kết hợp mô hình học sâu (GNN / LSTM) dự báo và khôi phục dữ liệu thiếu:** Huấn luyện mô hình mạng nơ-ron đồ thị không gian – thời gian trên chuỗi lịch sử 100 phân khu để dự báo xu hướng ô nhiễm $\text{PM}_{2.5}$ / ELQI trước $6 - 24\text{ giờ}$ và nội suy thông minh cho các phân khu bị mất kết nối ở cuối vòng đời.
3. **Định tuyến phân cấp ưu tiên cho cảnh báo khẩn cấp:** Tự động gắn cờ ưu tiên cao (`HIGH Priority`, chế độ *zero-detour*) và tăng tần suất gửi khi một cảm biến phát hiện ngưỡng nguy hại (như $\text{PM}_{2.5} > 100\,\mu\text{g/m}^3$ hoặc nhiệt độ tăng đột biến).
4. **Cơ chế quản lý độ tin cậy (Trust-Aware Routing) và phân phối khóa động:** Tích hợp cơ chế giám sát thụ động (*Watchdog*) để phát hiện và loại bỏ nút nội bộ bị chiếm quyền cố ý hủy gói tin (*Blackhole / Selective Forwarding*), kết hợp giao thức trao đổi khóa phiên nhẹ giữa các nút và Sink.

## 5.3. Kết luận chung

Đề tài đã xây dựng và kiểm chứng thành công một khung mô phỏng mạng cảm biến không dây toàn diện, kết nối chặt chẽ giữa bài toán định tuyến tối ưu năng lượng (`LB-ECMHR`), bảo mật gói tin nhẹ (`AES-128-CCM-8`) và phân tích chất lượng môi trường sống (`IDW – ELQI`). Kết quả thực nghiệm trên quy mô 500 nút trong 10.000 rounds đã chứng minh rõ vai trò quyết định của việc cân bằng tải quanh Sink trong việc kéo dài tuổi thọ hoạt động hữu ích của mạng, đồng thời khẳng định tính khả thi của việc triển khai mã hóa có xác thực đầu-cuối với chi phí xử lý vi điều khiển không đáng kể. Hệ thống đóng vai trò là nền tảng thử nghiệm định lượng đáng tin cậy phục vụ nghiên cứu thiết kế các mạng lưới quan trắc môi trường đô thị thông minh tiết kiệm năng lượng và an toàn thông tin, góp phần hạn chế rủi ro báo động giả hoặc gián đoạn dữ liệu tại các trạm giám sát tập trung.

---

## TÀI LIỆU THAM KHẢO

1. Akyildiz, I. F., Su, W., Sankarasubramaniam, Y., & Cayirci, E. (2002). Wireless sensor networks: a survey. *Computer Networks*, 38(4), 393–422.
2. Al-Karaki, J. N., & Kamal, A. E. (2004). Routing techniques in wireless sensor networks: a survey. *IEEE Wireless Communications*, 11(6), 6–28.
3. Block, S., Emerson, J. W., Esty, D. C., de Sherbinin, A., Wendling, Z. A., et al. (2024). *2024 Environmental Performance Index (EPI)*. New Haven, CT: Yale Center for Environmental Law & Policy.
4. Dworkin, M. (2004). *Recommendation for Block Cipher Modes of Operation: The CCM Mode for Authentication and Confidentiality* (NIST Special Publication 800-38C). National Institute of Standards and Technology.
5. Heinzelman, W. R., Chandrakasan, A., & Balakrishnan, H. (2000). Energy-efficient communication protocol for wireless microsensor networks. *Proceedings of the 33rd Annual Hawaii International Conference on System Sciences (HICSS)*, 1–10.
6. Heinzelman, W. B., Chandrakasan, A. P., & Balakrishnan, H. (2002). An application-specific protocol architecture for wireless microsensor networks. *IEEE Transactions on Wireless Communications*, 1(4), 660–670.
7. Li, J., & Heap, A. D. (2014). Spatial interpolation methods applied in the environmental sciences: A review. *Environmental Modelling & Software*, 53, 173–189.
8. Meguerdichian, S., Koushanfar, F., Potkonjak, M., & Srivastava, M. B. (2001). Coverage problems in wireless ad-hoc sensor networks. *Proceedings IEEE INFOCOM 2001*, 3, 1380–1387.
9. Shepard, D. (1968). A two-dimensional interpolation function for irregularly-spaced data. *Proceedings of the 1968 23rd ACM National Conference*, 517–524.
10. Whiting, D., Housley, R., & Ferguson, N. (2003). *Counter with CBC-MAC (CCM)* (RFC 3610). Internet Engineering Task Force (IETF).
11. World Health Organization (WHO). (2021). *WHO Global Air Quality Guidelines: Particulate Matter ($PM_{2.5}$ and $PM_{10}$), Ozone, Nitrogen Dioxide, Sulfur Dioxide and Carbon Monoxide*. Geneva: World Health Organization.
