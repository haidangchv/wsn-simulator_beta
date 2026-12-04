# Thiết kế và Mô phỏng Mạng Cảm biến Không dây Tiết kiệm Năng lượng (WSN Simulator)

**Dự án Công nghệ Thông tin** — Khoa Công nghệ Thông tin, Trường Đại học Tôn Đức Thắng (2026)  
**Sinh viên thực hiện:** Nguyễn Hải Đăng (`52300186`) · Tiêu Thế Bảo (`52300180`)  
**Người hướng dẫn:** TS. Trần Thanh Nam

---

## 1. Giới thiệu

Hệ thống mô phỏng Mạng Cảm biến Không dây (WSN) quy mô **500 nút** trên vùng quan trắc $2.000 \times 2.000\text{ m}$ (Sink cố định tại tâm $(1000, 1000)$, bán kính truyền $R = 250\text{ m}$, pin khởi tạo $E_0 = 20,0\text{ J/nút}$, $1\text{ round} = 1\text{ giờ}$), tập trung đánh giá:

- **Định tuyến đa chặng tiết kiệm năng lượng & cân bằng tải:** So sánh **Minimum-Hop (BFS)**, biến thể đối chứng **EC-only** và **LB-ECMHR** (*Load-Balanced Energy-Constrained Minimum-Hop Routing* với hai ngưỡng pin $\alpha = 0,20$, $\alpha_{soft} = 0,02$, cửa sổ trượt $W = 24$, hysteresis $\beta = 2,0, \gamma = 1,2$ và đi vòng giới hạn $\Delta H = 1\text{ hop}$).
- **Mô hình năng lượng thực tế:** Mô hình vô tuyến bậc nhất Heinzelman ($E_{elec}, \epsilon_{fs}, \epsilon_{mp}$) kết hợp **năng lượng nền $E_{basal} = 0,002\text{ J/nút/round}$** cho mọi nút còn sống.
- **Bảo mật gói tin nhẹ đầu-cuối (`AES-128-CCM-8`):** Thẻ xác thực $8\text{ bytes}$, AAD $12\text{ bytes}$, Nonce $13\text{ bytes}$ tái tạo tất định ($0\text{ byte}$ overhead) và chuyển tiếp trong suốt tại relay.
- **Quan trắc môi trường & ELQI:** Sinh dữ liệu tương quan không gian–thời gian (`AR(1)`, $\rho = 0,72$) cho 5 loại cảm biến (Nhiệt độ, Độ ẩm, $\text{PM}_{2.5}$, Gió, Chất lượng nước), nội suy **IDW** ($p = 2$, lưới $70 \times 70$), tính **ELQI** theo trọng số **EPI** trên 100 phân khu và cảnh báo suy giảm $\Delta\text{ELQI}$.
- **Trực quan hóa & Lưu trạng thái:** Giao diện demo **Streamlit + Plotly WebGL** (`app.py`) và cơ chế lưu/khôi phục snapshot tất định `.wsnchk.gz`.

---

## 2. Cấu trúc thư mục

```text
Source/
├── app.py                          # Giao diện minh họa trực quan (Streamlit)
├── run_simulation.py               # Chương trình chạy mô phỏng qua dòng lệnh (CLI)
├── config.yaml                     # Bộ tham số hệ thống chính thức (E_basal = 0.002 J/r)
├── requirements.txt                # Danh sách thư viện Python phụ thuộc
├── core/                           # Thực thể mạng: WirelessSensorNetwork, Sensor, Sink, Packet
├── topology/                       # Triển khai 500 nút & đồ thị láng giềng hình học
├── routing/                        # Minimum-Hop, LB-ECMHR, LoadTracker, RouteManager
├── energy/                         # Mô hình tiêu hao vô tuyến bậc nhất (Heinzelman)
├── data/                           # Bộ sinh dữ liệu môi trường & mã hóa AES-128-CCM-8
├── environment/                    # Thu thập tại Sink, nội suy IDW, tính điểm ELQI & cảnh báo
├── simulation/                     # Bộ máy mô phỏng theo round, đồng hồ & checkpoint
├── metrics/                        # Tính toán chỉ số hiệu năng & xuất CSV
├── experiments/                    # Hàm đối chứng thuật toán (phục vụ app.py)
├── visualization/                  # Biểu đồ định tuyến & môi trường (phục vụ app.py)
├── streamlit_components/           # Thành phần đồ thị mạng Plotly WebGL cho Streamlit
├── scripts/                        # 5 script tái lập thực nghiệm & sinh biểu đồ báo cáo
│   ├── run_lean_research_experiments.py
│   ├── export_lean_summary_csvs.py
│   ├── generate_lean_research_charts.py
│   ├── generate_lean_env_supplement.py
│   └── benchmark_packet_crypto.py
├── outputs/lean_research/          # Bảng tổng hợp kết quả thực nghiệm chính thức (JSON/CSV)
└── tests/                          # 81 bài kiểm thử tự động trên 17 file test (pytest)
```

---

## 3. Cài đặt môi trường

Yêu cầu **Python 3.10+** (khuyến nghị Python 3.11):

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

---

## 4. Hướng dẫn chạy dự án

### 4.1. Chạy giao diện demo trực quan (Streamlit)
```bash
streamlit run app.py
```
Mở trình duyệt tại `http://localhost:8501` để quan sát topology 500 nút, tuyến đa chặng, bật/tắt `AES-128-CCM-8`, bản đồ nhiệt IDW và chỉ số ELQI.

### 4.2. Chạy mô phỏng nhanh qua dòng lệnh (CLI)
```bash
python run_simulation.py --algorithm lb_ecmhr --rounds 100
python run_simulation.py --algorithm minimum_hop --rounds 200 --no-crypto --export-csv
```

### 4.3. Chạy bộ kiểm thử tự động (`81 unit tests`)
```bash
pytest -q
```

### 4.4. Tái lập kết quả thực nghiệm & biểu đồ nghiên cứu
```bash
python scripts/run_lean_research_experiments.py
python scripts/export_lean_summary_csvs.py
python scripts/generate_lean_research_charts.py
python scripts/generate_lean_env_supplement.py
python scripts/benchmark_packet_crypto.py
```

---

## 5. Tham số chính thức (`config.yaml`)

| Nhóm | Tham số chính | Giá trị |
| :--- | :--- | :--- |
| **Mạng & Pin** | Kích thước, số nút, bán kính, pin | $2.000 \times 2.000\text{ m}$, $500$ nút, $R = 250\text{ m}$, $E_0 = 20,0\text{ J}$, `seed = 42` |
| **Năng lượng** | Mô hình vô tuyến & năng lượng nền | $E_{elec}=50\text{ nJ/bit}$, $\epsilon_{fs}=10\text{ pJ/bit/m}^2$, $\epsilon_{mp}=0,0013\text{ pJ/bit/m}^4$, **$E_{basal} = 0,002\text{ J/nút/round}$** |
| **LB-ECMHR** | Ngưỡng, cửa sổ, hysteresis, detour | $\alpha=0,20$, $\alpha_{soft}=0,02$, $W=24$, $\beta=2,0$, $\gamma=1,2$, $\Delta H=1$, `interval = 6`, `k = 6` |
| **Bảo mật** | Mã hóa gói tin nhẹ đầu-cuối | `AES-128-CCM-8`, payload $64\text{ B} \to 72\text{ B}$ (`+8 B` tag), AAD $12\text{ B}$, CPU $1,2\text{ nJ/B}$ |
| **Môi trường** | Nội suy & ELQI | IDW ($p=2$, lưới $70 \times 70$), 100 phân khu, trọng số EPI (T $44,4\%$, PM2.5 $25,2\%$, Nước $13,3\%$, Gió $9,0\%$, Ẩm $8,1\%$) |
