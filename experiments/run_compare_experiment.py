import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import copy
import yaml
from experiments.compare_routing import compare_algorithms


with open("config.yaml", "r", encoding="utf-8") as f:
    cfg = yaml.safe_load(f)

# Cấu hình thống nhất Cách 1 kế thừa trực tiếp từ config.yaml:
# Area 2000x2000, 500 sensors, seed 42, Sink (1000, 1000)
# R = 250 m, E0 = 20.0 J, alpha = 0.20, payload = 64 B, idle_energy = 0.0 J
cfg_test = copy.deepcopy(cfg)
cfg_test["packet_crypto"]["enabled"] = False  # Tắt crypto khi chỉ so sánh thuần túy định tuyến

rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
print(f"Đang chạy thực nghiệm so sánh Minimum-Hop và LB-ECMHR ({rounds} rounds, cấu hình config.yaml)...")
df, history_data = compare_algorithms(cfg_test, rounds=rounds, return_history=True)

print("\n" + "=" * 60)
print("       BẢNG KẾT QUẢ SO SÁNH ĐỊNH TUYẾN (100 ROUNDS)")
print("=" * 60)

cols = [
    "average_hop_count", "average_delay_ms", "pdr",
    "throughput_bps", "delivered_data_mb", "fnd_round", "hnd_round", "lnd_round",
    "delivered_bytes_at_fnd", "connectivity_50_round", "relay_load_cv",
    "energy_efficiency_bits_per_j", "total_energy_consumed_j", "dead_nodes"
]

for idx, row in df.iterrows():
    algo = row.get("algorithm", "N/A")
    print(f"\n[+] Thuật toán: {algo.upper()}")
    for c in cols:
        val = row.get(c, "N/A")
        print(f"    - {c:30s}: {val}")

print("\n" + "=" * 60)
