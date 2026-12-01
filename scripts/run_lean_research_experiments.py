from __future__ import annotations

from copy import deepcopy
import csv
from datetime import datetime
import json
import math
from pathlib import Path
import platform
import statistics
import subprocess
import sys
import time
import yaml

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.network import WirelessSensorNetwork
from simulation.simulator import WSNSimulator
from topology.deployment import create_sink, deploy_sensors


OUT_DIR = ROOT / "outputs" / "lean_research"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def save_json(obj: dict, path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False, default=str)


def load_base_config() -> dict:
    with open(ROOT / "config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def get_git_commit() -> str:
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=5,
        )
        if res.returncode == 0:
            return res.stdout.strip()
    except Exception:
        pass
    return "unknown"


def build_simulator(cfg: dict) -> tuple[WirelessSensorNetwork, WSNSimulator]:
    sensors = deploy_sensors(cfg)
    sink = create_sink(cfg)
    network = WirelessSensorNetwork(sensors=sensors, sink=sink)
    network.build_topology()
    simulator = WSNSimulator(network=network, config=cfg)
    return network, simulator


def inspect_topology(cfg: dict, seed: int) -> dict:
    c = deepcopy(cfg)
    c["network"]["random_seed"] = seed
    sensors = deploy_sensors(c)
    sink = create_sink(c)
    net = WirelessSensorNetwork(sensors=sensors, sink=sink)
    net.build_topology()
    sink_id = sink.node_id
    ring1 = list(net.graph.neighbors(sink_id)) if sink_id in net.graph else []
    import networkx as nx
    comp = nx.node_connected_component(net.graph, sink_id) if sink_id in net.graph else set()
    phys_conn = len([n for n in comp if n != sink_id])
    degrees = [net.graph.degree(s.node_id) for s in sensors]
    isolated = [s.node_id for s in sensors if s.node_id not in comp]
    return {
        "seed": seed,
        "num_sensors": len(sensors),
        "sink_xy": [sink.x, sink.y],
        "transmission_range_m": float(c["sensor"]["transmission_range_m"]),
        "one_hop_neighbors": len(ring1),
        "physically_connected_nodes": phys_conn,
        "initially_isolated_nodes": len(isolated),
        "isolated_node_ids": isolated,
        "total_edges": net.graph.number_of_edges(),
        "mean_sensor_degree": round(sum(degrees) / len(degrees), 3),
        "min_sensor_degree": min(degrees),
        "max_sensor_degree": max(degrees),
    }


def _cv(values: list[float]) -> float | None:
    if not values:
        return None
    s = sum(values)
    if s <= 0:
        return None
    mean = s / len(values)
    var = sum((x - mean) ** 2 for x in values) / len(values)
    return math.sqrt(var) / mean


def capture_node_snapshot(sim: WSNSimulator, ring1_ids: set[int], isolated_ids: set[int]) -> dict:
    sink = sim.network.sink
    nodes = []
    all_fwd = []
    ring1_fwd = []
    active_fwd = []
    for s in sim.network.sensors:
        dist = math.hypot(s.x - sink.x, s.y - sink.y)
        is_1hop = s.node_id in ring1_ids
        is_iso = s.node_id in isolated_ids
        nodes.append(
            {
                "node_id": s.node_id,
                "x": round(s.x, 3),
                "y": round(s.y, 3),
                "distance_to_sink_m": round(dist, 3),
                "is_1hop": is_1hop,
                "is_initially_isolated": is_iso,
                "remaining_energy_j": round(s.remaining_energy, 8),
                "state": s.state,
                "death_round": s.death_round,
                "generated_packets": s.generated_packets,
                "forwarded_packets": s.forwarded_packets,
            }
        )
        all_fwd.append(s.forwarded_packets)
        if is_1hop:
            ring1_fwd.append(s.forwarded_packets)
        if s.forwarded_packets > 0:
            active_fwd.append(s.forwarded_packets)

    return {
        "round": sim.current_round,
        "metrics": sim.get_metrics(),
        "relay_load_stats": {
            "peak_relay_load_all": max(all_fwd) if all_fwd else 0,
            "mean_relay_load_all": sum(all_fwd) / len(all_fwd) if all_fwd else 0.0,
            "cv_all_500": _cv(all_fwd),
            "ring1_count": len(ring1_fwd),
            "peak_relay_load_1hop": max(ring1_fwd) if ring1_fwd else 0,
            "mean_relay_load_1hop": sum(ring1_fwd) / len(ring1_fwd) if ring1_fwd else 0.0,
            "cv_1hop_fixed": _cv(ring1_fwd),
            "active_relay_count": len(active_fwd),
            "cv_active_relays": _cv(active_fwd),
        },
        "nodes": nodes,
    }


def write_history_csv(history: list[dict], path: Path) -> None:
    if not history:
        return
    fieldnames = list(history[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(history)


def verify_smoke_100(sim: WSNSimulator, label: str) -> dict:
    hist = sim.history[:100]
    alive_series = [h["alive_nodes"] for h in hist]
    dead_series = [h["dead_nodes"] for h in hist]
    monotonic_alive = all(alive_series[i] >= alive_series[i + 1] for i in range(len(alive_series) - 1))
    monotonic_dead = all(dead_series[i] <= dead_series[i + 1] for i in range(len(dead_series) - 1))
    sum_ok = all((h["alive_nodes"] + h["dead_nodes"]) == len(sim.network.sensors) for h in hist)
    min_energy = min(s.remaining_energy for s in sim.network.sensors)
    initial_total = sum(s.initial_energy for s in sim.network.sensors)
    rem_total = sum(s.remaining_energy for s in sim.network.sensors)
    cons_diff = abs((initial_total - rem_total) - sim.total_energy_consumed_j)
    decomp_diff = abs(
        sim.total_energy_consumed_j
        - (sim.radio_energy_consumed_j + sim.basal_energy_consumed_j + sim.crypto_cpu_energy_j)
    )
    pdr_ok = all(0.0 <= h["pdr"] <= 1.0 for h in hist)
    assert monotonic_alive, f"{label}: alive_nodes not monotonic"
    assert monotonic_dead, f"{label}: dead_nodes not monotonic"
    assert sum_ok, f"{label}: alive + dead != N"
    assert min_energy >= 0.0, f"{label}: negative energy {min_energy}"
    assert cons_diff < 1e-6, f"{label}: energy conservation diff {cons_diff}"
    assert decomp_diff < 1e-6, f"{label}: energy breakdown diff {decomp_diff}"
    assert pdr_ok, f"{label}: invalid pdr"
    m100 = hist[-1]
    return {
        "label": label,
        "round": m100["round"],
        "alive_nodes": m100["alive_nodes"],
        "dead_nodes": m100["dead_nodes"],
        "pdr": m100["pdr"],
        "delivered_packets": m100["delivered_packets"],
        "total_energy_consumed_j": m100["total_energy_consumed_j"],
        "radio_energy_consumed_j": m100["radio_energy_consumed_j"],
        "basal_energy_consumed_j": m100["basal_energy_consumed_j"],
        "total_remaining_energy_j": m100["total_remaining_energy_j"],
        "conservation_error_j": cons_diff,
        "breakdown_error_j": decomp_diff,
        "min_sensor_energy_j": min_energy,
        "passed": True,
    }


def extract_summary(metrics: dict, snap_stats: dict | None = None) -> dict:
    out = {
        "round": metrics["round"],
        "alive_nodes": metrics["alive_nodes"],
        "low_energy_nodes": metrics["low_energy_nodes"],
        "dead_nodes": metrics["dead_nodes"],
        "fnd_round": metrics["fnd_round"],
        "hnd_round": metrics["hnd_round"],
        "tnd_round": metrics["tnd_round"],
        "lnd_round": metrics["lnd_round"],
        "first_disconnection_round": metrics["first_disconnection_round"],
        "connectivity_90_round": metrics["connectivity_90_round"],
        "connectivity_50_round": metrics["connectivity_50_round"],
        "functional_50_round": metrics["functional_50_round"],
        "zero_connectivity_round": metrics["zero_connectivity_round"],
        "generated_packets": metrics["generated_packets"],
        "delivered_packets": metrics["delivered_packets"],
        "dropped_packets": metrics["dropped_packets"],
        "pdr": metrics["pdr"],
        "delivered_ratio_scheduled": metrics["delivered_ratio_scheduled"],
        "delivered_data_mib": metrics["delivered_data_mib"],
        "energy_efficiency_bits_per_j": metrics["energy_efficiency_bits_per_j"],
        "average_hop_count": metrics["average_hop_count"],
        "full_conn_avg_hop_count": metrics["full_conn_avg_hop_count"],
        "average_delay_ms": metrics["average_delay_ms"],
        "total_energy_consumed_j": metrics["total_energy_consumed_j"],
        "radio_energy_consumed_j": metrics["radio_energy_consumed_j"],
        "basal_energy_consumed_j": metrics["basal_energy_consumed_j"],
        "crypto_cpu_energy_j": metrics["crypto_cpu_energy_j"],
        "total_remaining_energy_j": metrics["total_remaining_energy_j"],
        "drop_no_route_energy": metrics["drop_no_route_energy"],
        "drop_no_route_partition": metrics["drop_no_route_partition"],
        "drop_tx_energy": metrics["drop_tx_energy"],
        "drop_rx_energy": metrics["drop_rx_energy"],
        "cumulative_relay_load_cv_all": metrics["cumulative_relay_load_cv_all"],
        "cumulative_relay_load_cv_1hop": metrics["cumulative_relay_load_cv_1hop"],
        "cumulative_relay_load_cv_active": metrics["cumulative_relay_load_cv"],
        "total_detour_packets": metrics["total_detour_packets"],
        "total_soft_fallback_packets": metrics["total_soft_fallback_packets"],
    }
    if snap_stats:
        out["peak_relay_load_all"] = snap_stats["peak_relay_load_all"]
        out["peak_relay_load_1hop"] = snap_stats["peak_relay_load_1hop"]
        out["mean_relay_load_1hop"] = snap_stats["mean_relay_load_1hop"]
    return out


def verify_env_invariance(base_cfg: dict) -> dict:
    results = {}
    for env_flag in (False, True):
        c = deepcopy(base_cfg)
        c["network"]["random_seed"] = 42
        c["routing"]["algorithm"] = "lb_ecmhr"
        c["packet_crypto"]["enabled"] = False
        c["environment"]["enabled"] = env_flag
        _, sim = build_simulator(c)
        for _ in range(50):
            sim.run_round()
        m = sim.get_metrics()
        results[str(env_flag)] = {
            "delivered_packets": m["delivered_packets"],
            "dropped_packets": m["dropped_packets"],
            "fnd_round": m["fnd_round"],
            "radio_energy_consumed_j": m["radio_energy_consumed_j"],
            "basal_energy_consumed_j": m["basal_energy_consumed_j"],
        }
    assert results["False"] == results["True"], f"Environment toggle altered routing: {results}"
    return results


def run_full_lifecycle(
    base_cfg: dict,
    algorithm: str,
    seed: int = 42,
    extra_snapshot_rounds: set[int] | None = None,
    max_cap: int = 10050,
) -> dict:
    t0 = time.time()
    c = deepcopy(base_cfg)
    c["network"]["random_seed"] = seed
    c["routing"]["algorithm"] = algorithm
    c["packet_crypto"]["enabled"] = False
    c["environment"]["enabled"] = False
    c["checkpoint"]["auto_save"] = False

    net, sim = build_simulator(c)
    sink_id = net.sink.node_id
    ring1_ids = set(net.graph.neighbors(sink_id))
    import networkx as nx
    comp = nx.node_connected_component(net.graph, sink_id)
    isolated_ids = {s.node_id for s in net.sensors if s.node_id not in comp}

    fixed_rounds = {100, 500, 1000, 1200, 1500, 2000, 3000, 5000}
    if extra_snapshot_rounds:
        fixed_rounds |= extra_snapshot_rounds

    snapshots = {}
    smoke = None
    prev_fnd = None
    prev_func50 = None
    prev_hnd = None
    prev_tnd = None
    prev_zeroconn = None

    for _ in range(max_cap):
        sim.run_round()
        r = sim.current_round

        if r == 100:
            smoke = verify_smoke_100(sim, f"{algorithm}_seed{seed}")

        if r in fixed_rounds:
            snapshots[f"round_{r}"] = capture_node_snapshot(sim, ring1_ids, isolated_ids)

        if prev_fnd is None and sim.fnd_round is not None:
            prev_fnd = sim.fnd_round
            snapshots["milestone_FND"] = capture_node_snapshot(sim, ring1_ids, isolated_ids)
        if prev_func50 is None and sim.functional_50_round is not None:
            prev_func50 = sim.functional_50_round
            snapshots["milestone_Func50"] = capture_node_snapshot(sim, ring1_ids, isolated_ids)
        if prev_hnd is None and sim.hnd_round is not None:
            prev_hnd = sim.hnd_round
            snapshots["milestone_HND"] = capture_node_snapshot(sim, ring1_ids, isolated_ids)
        if prev_tnd is None and sim.tnd_round is not None:
            prev_tnd = sim.tnd_round
            snapshots["milestone_TND"] = capture_node_snapshot(sim, ring1_ids, isolated_ids)
        if prev_zeroconn is None and sim.zero_connectivity_round is not None:
            prev_zeroconn = sim.zero_connectivity_round
            snapshots["milestone_ZeroConn"] = capture_node_snapshot(sim, ring1_ids, isolated_ids)

        if r % 1000 == 0:
            m = sim.get_metrics()
            print(
                f"  [{algorithm} seed={seed}] r={r:5d} | alive={m['alive_nodes']:3d} | "
                f"deliv={m['delivered_packets']:7d} | func={m['routing_connectivity_ratio']*100:5.1f}% | "
                f"rem={m['total_remaining_energy_j']:7.2f}J",
                flush=True,
            )

        if sim.lnd_round is not None:
            snapshots["milestone_LND"] = capture_node_snapshot(sim, ring1_ids, isolated_ids)
            break

    elapsed = round(time.time() - t0, 2)
    final_metrics = sim.get_metrics()
    assert sim.lnd_round is not None, f"{algorithm} did not reach LND within {max_cap}"
    assert sim.hnd_round is not None and sim.tnd_round is not None

    return {
        "algorithm": algorithm,
        "seed": seed,
        "elapsed_s": elapsed,
        "smoke_100": smoke,
        "history": sim.history,
        "final_summary": extract_summary(final_metrics, snapshots["milestone_LND"]["relay_load_stats"]),
        "slice_2000": extract_summary(
            snapshots["round_2000"]["metrics"], snapshots["round_2000"]["relay_load_stats"]
        ),
        "slice_1000": extract_summary(
            snapshots["round_1000"]["metrics"], snapshots["round_1000"]["relay_load_stats"]
        ),
        "snapshots": snapshots,
    }


def run_fixed_rounds(
    base_cfg: dict,
    algorithm: str,
    seed: int,
    rounds: int,
    ec_only: bool = False,
    crypto_enabled: bool = False,
    env_enabled: bool = False,
    capture_rounds: set[int] | None = None,
) -> dict:
    t0 = time.time()
    c = deepcopy(base_cfg)
    c["network"]["random_seed"] = seed
    c["routing"]["algorithm"] = algorithm
    c["packet_crypto"]["enabled"] = crypto_enabled
    c["environment"]["enabled"] = env_enabled
    c["checkpoint"]["auto_save"] = False

    if ec_only:
        lb = c["routing"]["lb_ecmhr"]
        lb["load_balancing_enabled"] = False
        lb["hysteresis_enabled"] = False
        lb["max_extra_hops"] = 0
        # keep energy_threshold_ratio=0.20, allow_low_energy_fallback=True, soft_energy_threshold_ratio=0.02

    net, sim = build_simulator(c)
    sink_id = net.sink.node_id
    ring1_ids = set(net.graph.neighbors(sink_id))
    import networkx as nx
    comp = nx.node_connected_component(net.graph, sink_id)
    isolated_ids = {s.node_id for s in net.sensors if s.node_id not in comp}

    snaps = {}
    cap_set = set(capture_rounds or set()) | {rounds}
    for _ in range(rounds):
        sim.run_round()
        if sim.current_round in cap_set:
            snaps[f"round_{sim.current_round}"] = capture_node_snapshot(sim, ring1_ids, isolated_ids)

    elapsed = round(time.time() - t0, 2)
    final_snap = snaps[f"round_{rounds}"]
    return {
        "label": "ec_only" if ec_only else algorithm,
        "seed": seed,
        "rounds": rounds,
        "elapsed_s": elapsed,
        "history": sim.history,
        "final_summary": extract_summary(sim.get_metrics(), final_snap["relay_load_stats"]),
        "snapshots": snaps,
        "simulator_extra": {
            "total_transmission_time_ms": sim.total_transmission_time_ms,
            "total_propagation_delay_ms": sim.total_propagation_delay_ms,
            "total_processing_delay_ms": sim.total_processing_delay_ms,
            "total_delay_ms": sim.total_delay_ms,
            "crypto_total_enc_time_ms": sim.crypto_total_enc_time_ms,
            "crypto_total_dec_time_ms": sim.crypto_total_dec_time_ms,
            "crypto_encrypted_packets": sim.crypto_encrypted_packets,
            "crypto_decrypted_packets": sim.crypto_decrypted_packets,
            "crypto_auth_failures": sim.crypto_auth_failures,
            "crypto_total_overhead_bytes": sim.crypto_total_overhead_bytes,
            "packet_size_bytes": sim.packet_size_bytes,
            "crypto_tag_bytes": sim.crypto_tag_bytes,
            "header_bytes": int(c.get("packet_crypto", {}).get("header_bytes", 12)),
        },
    }


def _agg_mean_std(vals: list[float | None]) -> dict:
    clean = [v for v in vals if v is not None]
    n = len(clean)
    if n == 0:
        return {"mean": None, "sample_std": None, "pop_std": None, "n": 0, "all_reached": False}
    mean = statistics.mean(clean)
    s_std = statistics.stdev(clean) if n > 1 else 0.0
    p_std = statistics.pstdev(clean) if n > 1 else 0.0
    return {
        "mean": mean,
        "sample_std": s_std,
        "pop_std": p_std,
        "n": n,
        "all_reached": n == len(vals),
    }


def main():
    base_cfg = load_base_config()
    assert abs(float(base_cfg["energy"]["idle_energy_per_round_j"]) - 0.002) < 1e-12

    print("Checking topology summary for seeds 42, 101, 2024...")
    topo_summary = {str(s): inspect_topology(base_cfg, s) for s in (42, 101, 2024)}

    print("Verifying environment.enabled invariance on routing/energy (50 rounds)...")
    env_inv = verify_env_invariance(base_cfg)

    manifest = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "python_version": platform.python_version(),
        "git_commit": get_git_commit(),
        "resolved_base_config": base_cfg,
        "topology_summary": topo_summary,
        "environment_invariance_50r": env_inv,
    }
    save_json(manifest, OUT_DIR / "experiment_manifest.json")

    # ------------------------------------------------------------------
    # RUN 1 & RUN 2: Full-lifecycle Minimum-Hop vs LB-ECMHR (Seed 42)
    # ------------------------------------------------------------------
    print("\n=== RUN 1/9: Minimum-Hop full lifecycle (Seed 42) ===")
    mh_full = run_full_lifecycle(base_cfg, "minimum_hop", seed=42)
    mh_fnd = mh_full["final_summary"]["fnd_round"]

    print(f"\n=== RUN 2/9: LB-ECMHR full lifecycle (Seed 42), extra snapshot at MH FND={mh_fnd} ===")
    extra_r = {mh_fnd} if mh_fnd else set()
    lb_full = run_full_lifecycle(base_cfg, "lb_ecmhr", seed=42, extra_snapshot_rounds=extra_r)

    save_json(
        {"minimum_hop": mh_full["smoke_100"], "lb_ecmhr": lb_full["smoke_100"]},
        OUT_DIR / "smoke_test_100r.json",
    )

    write_history_csv(mh_full["history"], OUT_DIR / "mh_seed42_full_per_round.csv")
    write_history_csv(lb_full["history"], OUT_DIR / "lb_seed42_full_per_round.csv")

    save_json(
        {"minimum_hop": mh_full["snapshots"], "lb_ecmhr": lb_full["snapshots"]},
        OUT_DIR / "snapshots_seed42.json",
    )

    main_comparison = {
        "full_lifecycle_seed42": {
            "minimum_hop": mh_full["final_summary"],
            "lb_ecmhr": lb_full["final_summary"],
            "runtime_seconds": {"minimum_hop": mh_full["elapsed_s"], "lb_ecmhr": lb_full["elapsed_s"]},
        },
        "slice_round_1000_seed42": {
            "minimum_hop": mh_full["slice_1000"],
            "lb_ecmhr": lb_full["slice_1000"],
        },
        "slice_round_2000_seed42": {
            "minimum_hop": mh_full["slice_2000"],
            "lb_ecmhr": lb_full["slice_2000"],
        },
    }
    save_json(main_comparison, OUT_DIR / "main_comparison_seed42.json")

    # ------------------------------------------------------------------
    # RUNS 3-6: 3-Seed stability check (Seeds 101 & 2024, 2,000 rounds)
    # ------------------------------------------------------------------
    print("\n=== RUNS 3-6/9: 3-Seed Check (Seeds 101 & 2024, 2,000 rounds) ===")
    mh_101 = run_fixed_rounds(base_cfg, "minimum_hop", 101, 2000)
    lb_101 = run_fixed_rounds(base_cfg, "lb_ecmhr", 101, 2000)
    mh_2024 = run_fixed_rounds(base_cfg, "minimum_hop", 2024, 2000)
    lb_2024 = run_fixed_rounds(base_cfg, "lb_ecmhr", 2024, 2000)

    write_history_csv(mh_101["history"], OUT_DIR / "mh_seed101_2000r_per_round.csv")
    write_history_csv(lb_101["history"], OUT_DIR / "lb_seed101_2000r_per_round.csv")
    write_history_csv(mh_2024["history"], OUT_DIR / "mh_seed2024_2000r_per_round.csv")
    write_history_csv(lb_2024["history"], OUT_DIR / "lb_seed2024_2000r_per_round.csv")

    seed_records = {
        "minimum_hop": {
            "42": mh_full["slice_2000"],
            "101": mh_101["final_summary"],
            "2024": mh_2024["final_summary"],
        },
        "lb_ecmhr": {
            "42": lb_full["slice_2000"],
            "101": lb_101["final_summary"],
            "2024": lb_2024["final_summary"],
        },
    }
    agg_metrics = [
        "fnd_round",
        "functional_50_round",
        "delivered_packets",
        "pdr",
        "energy_efficiency_bits_per_j",
        "total_energy_consumed_j",
        "radio_energy_consumed_j",
        "basal_energy_consumed_j",
        "peak_relay_load_all",
        "peak_relay_load_1hop",
        "cumulative_relay_load_cv_1hop",
        "cumulative_relay_load_cv_all",
        "average_hop_count",
        "alive_nodes",
    ]
    seed_summary = {"per_seed_2000r": seed_records, "aggregate_n3": {"minimum_hop": {}, "lb_ecmhr": {}}}
    for alg in ("minimum_hop", "lb_ecmhr"):
        for k in agg_metrics:
            vals = [seed_records[alg][s][k] for s in ("42", "101", "2024")]
            seed_summary["aggregate_n3"][alg][k] = _agg_mean_std(vals)

    save_json(seed_summary, OUT_DIR / "three_seed_2000r_summary.json")

    # ------------------------------------------------------------------
    # RUN 7: EC-only controlled ablation (Seed 42, 2,000 rounds)
    # ------------------------------------------------------------------
    print("\n=== RUN 7/9: EC-only controlled ablation (Seed 42, 2,000 rounds) ===")
    ec_only = run_fixed_rounds(
        base_cfg,
        "lb_ecmhr",
        seed=42,
        rounds=2000,
        ec_only=True,
        capture_rounds={1000, 2000},
    )
    write_history_csv(ec_only["history"], OUT_DIR / "ec_only_seed42_2000r_per_round.csv")
    save_json(ec_only["snapshots"], OUT_DIR / "ec_only_snapshots_seed42.json")

    ablation_summary = {
        "round_1000_seed42": {
            "minimum_hop": mh_full["slice_1000"],
            "ec_only": extract_summary(
                ec_only["snapshots"]["round_1000"]["metrics"],
                ec_only["snapshots"]["round_1000"]["relay_load_stats"],
            ),
            "lb_ecmhr": lb_full["slice_1000"],
        },
        "round_2000_seed42": {
            "minimum_hop": mh_full["slice_2000"],
            "ec_only": ec_only["final_summary"],
            "lb_ecmhr": lb_full["slice_2000"],
        },
    }
    save_json(ablation_summary, OUT_DIR / "ablation_ec_only_2000r_summary.json")

    # ------------------------------------------------------------------
    # RUNS 8 & 9: AES-128-CCM-8 vs Plaintext (Seed 42, LB-ECMHR, 50 rounds)
    # ------------------------------------------------------------------
    print("\n=== RUNS 8-9/9: Plaintext vs AES-128-CCM-8 (Seed 42, LB-ECMHR, 50 rounds) ===")
    plain_50 = run_fixed_rounds(
        base_cfg, "lb_ecmhr", seed=42, rounds=50, crypto_enabled=False, env_enabled=True
    )
    aes_50 = run_fixed_rounds(
        base_cfg, "lb_ecmhr", seed=42, rounds=50, crypto_enabled=True, env_enabled=True
    )
    write_history_csv(plain_50["history"], OUT_DIR / "crypto_plaintext_50r_per_round.csv")
    write_history_csv(aes_50["history"], OUT_DIR / "crypto_aes_ccm_50r_per_round.csv")

    p_sum = plain_50["final_summary"]
    a_sum = aes_50["final_summary"]
    p_ext = plain_50["simulator_extra"]
    a_ext = aes_50["simulator_extra"]

    assert a_ext["crypto_auth_failures"] == 0, "Unexpected crypto auth failure!"
    crypto_summary = {
        "accounting_notes": {
            "modeled_plaintext_payload_bytes": p_ext["packet_size_bytes"],
            "modeled_aes_payload_bytes": p_ext["packet_size_bytes"] + a_ext["crypto_tag_bytes"],
            "auth_tag_bytes": a_ext["crypto_tag_bytes"],
            "encrypted_measurement_bytes": 4,
            "ciphertext_field_bytes": 12,
            "aad_header_bytes": a_ext["header_bytes"],
            "header_included_in_radio_energy": False,
            "idle_energy_per_round_j": float(base_cfg["energy"]["idle_energy_per_round_j"]),
            "cpu_energy_nj_per_byte": float(base_cfg["packet_crypto"]["cpu_energy_nj_per_byte"]),
        },
        "plaintext_50r": {**p_sum, "extra": p_ext},
        "aes_128_ccm_8_50r": {**a_sum, "extra": a_ext},
        "deltas_pct": {
            "radio_energy_pct": (a_sum["radio_energy_consumed_j"] / p_sum["radio_energy_consumed_j"] - 1.0) * 100.0,
            "total_energy_pct": (a_sum["total_energy_consumed_j"] / p_sum["total_energy_consumed_j"] - 1.0) * 100.0,
            "delay_ms_pct": (a_sum["average_delay_ms"] / p_sum["average_delay_ms"] - 1.0) * 100.0,
            "delivered_packets_diff": a_sum["delivered_packets"] - p_sum["delivered_packets"],
            "pdr_diff_pct_pts": (a_sum["pdr"] - p_sum["pdr"]) * 100.0,
        },
    }
    save_json(crypto_summary, OUT_DIR / "crypto_50r_summary.json")

    print("\nALL 9 LEAN RESEARCH RUNS COMPLETED SUCCESSFULLY!")
    print("Main full-lifecycle (Seed 42):")
    print("  MH:", json.dumps(mh_full["final_summary"], indent=2))
    print("  LB:", json.dumps(lb_full["final_summary"], indent=2))
    print("\nAblation 2000r (Seed 42) - Peak 1-hop & CV 1-hop:")
    for k in ("minimum_hop", "ec_only", "lb_ecmhr"):
        s = ablation_summary["round_2000_seed42"][k]
        print(
            f"  {k:12s}: FND={s['fnd_round']} Func50={s['functional_50_round']} "
            f"Deliv={s['delivered_packets']} Peak1Hop={s['peak_relay_load_1hop']} "
            f"CV1Hop={s['cumulative_relay_load_cv_1hop']:.4f} CVAll={s['cumulative_relay_load_cv_all']:.4f}"
        )


if __name__ == "__main__":
    main()
