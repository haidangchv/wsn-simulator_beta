# Wireless Sensor Network (WSN) Simulator

Mô phỏng Mạng Cảm Biến Không Dây (WSN) 500 nút trên Python phục vụ nghiên cứu định tuyến tiết kiệm năng lượng & cân bằng tải (**LB-ECMHR** vs **Minimum-Hop**), bảo mật gói tin nhẹ đầu-cuối (**AES-128-CCM-8**), nội suy không gian (**IDW**) và đánh giá chất lượng môi trường sống (**ELQI**).

Báo cáo khoa học đầy đủ được lưu tại [docs/BAO_CAO_DO_AN_HOAN_CHINH.md](docs/BAO_CAO_DO_AN_HOAN_CHINH.md).

---

## Key Features

- **500-Node Heterogeneous Topology ($2000 \times 2000\text{ m}$):** 500 cảm biến (Nhiệt độ, Độ ẩm, PM2.5, Gió, Chất lượng nước — mỗi loại 100 nút) kết nối về Sink trung tâm $(1000, 1000)$ với bán kính $R = 250\text{ m}$.
- **Routing Protocols:**
  - **Minimum-Hop (BFS):** Tìm đường ngắn nhất theo số hop, tự loại bỏ nút `DEAD`.
  - **LB-ECMHR (*Load-Balanced Energy-Constrained Minimum-Hop Routing*):** Bảo vệ năng lượng hai ngưỡng ($\alpha = 0,20$, $\alpha_{soft} = 0,02$), theo dõi tải cửa sổ trượt $W = 24$ có hysteresis ($\beta = 2,0, \gamma = 1,2$) và đi vòng giới hạn ($\Delta H = 1\text{ hop}$), kèm biến thể đối chứng `EC-only`.
- **Realistic Radio + Basal Energy Model:** Mô hình Heinzelman ($E_{elec}, \epsilon_{fs}, \epsilon_{mp}$) kết hợp **năng lượng nền $E_{basal} = 0,002\text{ J/nút/round}$** ($E_0 = 20,0\text{ J/nút}$, $1\text{ round} = 1\text{ giờ}$).
- **Lightweight End-to-End Security (`AES-128-CCM-8`):** Tag xác thực 8 bytes, AAD 12 bytes, Nonce 13 bytes tái tạo tất định 0-byte overhead và relay forwarding trong suốt.
- **Environmental Analytics (`IDW` & `ELQI`):** Sinh trường dữ liệu tương quan không gian–thời gian (`AR(1)` $\rho = 0,72$), nội suy IDW ($p=2$, lưới $70 \times 70$), tính điểm ELQI theo trọng số EPI trên 100 phân khu và cảnh báo suy giảm $\Delta\text{ELQI}$.
- **Interactive Demo & Deterministic Checkpointing:** Giao diện **Streamlit + Plotly WebGL** phục vụ trực quan hóa/demo bảo vệ và cơ chế lưu/khôi phục snapshot `.wsnchk.gz`.

---

## Project Structure

```text
wsn-simulator_beta/
├── app.py                          # Streamlit interactive demo dashboard
├── run_simulation.py               # Headless CLI simulation runner
├── config.yaml                     # Official system parameters (E_basal = 0.002 J/r)
├── requirements.txt                # Python dependencies
├── core/                           # Network, SensorNode, SinkNode, Packet
├── data/                           # Environmental generator, data models, AES-128-CCM-8
├── energy/                         # First-order Heinzelman radio energy model
├── environment/                    # Collector, IDW interpolation, scoring, ELQI, alerts
├── metrics/                        # CSV/DataFrame telemetry & export utilities
├── routing/                        # Minimum-Hop, LB-ECMHR, LoadTracker, RouteManager
├── simulation/                     # Round-based engine, clock, checkpointing
├── topology/                       # Deployment & geometric neighbor graph
├── experiments/                    # Algorithm comparison helpers (used by app.py)
├── visualization/                  # Plotly routing & environment figures (used by app.py)
├── streamlit_components/           # WebGL network topology visualization for Streamlit
├── scripts/                        # Reproducibility & benchmark scripts (0.002 J model)
│   ├── run_lean_research_experiments.py
│   ├── export_lean_summary_csvs.py
│   ├── generate_lean_research_charts.py
│   ├── generate_lean_env_supplement.py
│   └── benchmark_packet_crypto.py
├── outputs/lean_research/          # Aggregated official summary CSV/JSON tables & logs
├── docs/
│   ├── BAO_CAO_DO_AN_HOAN_CHINH.md # Final TDTU technical report
│   └── figures/                    # 20 official 300 DPI Matplotlib figures
└── tests/                          # 81 automated unit tests across 17 test files
```

---

## Official Configuration (`config.yaml`)

Key official parameters matching the report:

```yaml
network:
  width_m: 2000
  height_m: 2000
  num_sensors: 500
  random_seed: 42

energy:
  e_elec_nj_per_bit: 50
  eps_fs_pj_per_bit_m2: 10
  eps_mp_pj_per_bit_m4: 0.0013
  idle_energy_per_round_j: 0.002
  beacon_energy_per_round_j: 0.0

sensor:
  initial_energy_j: 20.0
  transmission_range_m: 250
  energy_threshold_ratio: 0.20

packet:
  payload_size_bytes: 64

routing:
  algorithm: "lb_ecmhr"
  lb_ecmhr:
    load_window_rounds: 24
    overload_factor: 2.0
    recovery_factor: 1.2
    max_extra_hops: 1
    allow_low_energy_fallback: true
    soft_energy_threshold_ratio: 0.02
    route_update_interval_rounds: 6
    candidate_routes_per_source: 6

packet_crypto:
  enabled: true
  algorithm: "aes_ccm_128"
  tag_bytes: 8
  header_bytes: 12
  cpu_energy_nj_per_byte: 1.2
```

---

## Installation & Usage

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 1. Launch Interactive Demo (Streamlit)
```bash
streamlit run app.py
```

### 2. Run Quick Headless Simulation (CLI)
```bash
python run_simulation.py --algorithm lb_ecmhr --rounds 100
python run_simulation.py --algorithm minimum_hop --rounds 200 --no-crypto --export-csv
```

### 3. Run Automated Unit Tests (81 tests / 17 files)
```bash
pytest -q
```

### 4. Reproduce Research Experiments & Report Figures
```bash
python scripts/run_lean_research_experiments.py
python scripts/export_lean_summary_csvs.py
python scripts/generate_lean_research_charts.py
python scripts/generate_lean_env_supplement.py
python scripts/benchmark_packet_crypto.py
```
