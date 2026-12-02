"""CLI entry point for running headless WSN simulations."""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

from core.network import WirelessSensorNetwork
from metrics.evaluator import export_environment_results, export_simulation_results
from simulation.simulator import WSNSimulator
from topology.deployment import create_sink, deploy_sensors


def load_config(config_path: Path | None = None) -> dict:
    """Load simulator YAML configuration."""
    path = config_path or (Path(__file__).parent / "config.yaml")
    with open(path, "r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def parse_args() -> argparse.Namespace:
    """Parse CLI simulation arguments."""
    parser = argparse.ArgumentParser(description="Run a headless WSN simulation.")
    parser.add_argument(
        "--algorithm",
        choices=["lb_ecmhr", "minimum_hop"],
        default=None,
        help="Routing algorithm override (defaults to config.yaml).",
    )
    parser.add_argument(
        "--rounds",
        type=int,
        default=None,
        help="Maximum rounds to execute (defaults to config.yaml simulation.max_rounds).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed override (defaults to config.yaml network.random_seed).",
    )
    parser.add_argument(
        "--no-crypto",
        action="store_true",
        help="Disable AES-128-CCM-8 packet encryption.",
    )
    parser.add_argument(
        "--export-csv",
        action="store_true",
        help="Export round history, node summary, and environmental CSVs to outputs/results/.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config = load_config()

    if args.algorithm is not None:
        config["routing"]["algorithm"] = args.algorithm
    if args.seed is not None:
        config["network"]["random_seed"] = args.seed
    if args.no_crypto:
        config.setdefault("packet_crypto", {})["enabled"] = False

    max_rounds = args.rounds if args.rounds is not None else int(config["simulation"]["max_rounds"])

    sensors = deploy_sensors(config)
    sink = create_sink(config)
    network = WirelessSensorNetwork(sensors=sensors, sink=sink)
    network.build_topology()

    simulator = WSNSimulator(network=network, config=config)
    log_interval = 100 if max_rounds >= 100 else max(1, max_rounds)

    print(
        f"Starting WSN simulation | algorithm={simulator.routing_algorithm} | "
        f"seed={config['network']['random_seed']} | max_rounds={max_rounds} | "
        f"crypto={'ON' if simulator.crypto_enabled else 'OFF'}"
    )

    for _ in range(max_rounds):
        simulator.run_round()
        if simulator.current_round % log_interval == 0 or simulator.lnd_round is not None:
            m = simulator.get_metrics()
            print(
                f"Round {m['round']:5d} | Alive {m['alive_nodes']:3d} | "
                f"PDR {m['pdr'] * 100:6.2f}% | Remaining {m['total_remaining_energy_j']:.2f} J"
            )
        if simulator.lnd_round is not None:
            break

    simulator.print_summary()

    if args.export_csv:
        sim_paths = export_simulation_results(simulator, output_dir="outputs/results")
        env_paths = export_environment_results(simulator, output_dir="outputs/results")
        print(f"Exported {len(sim_paths) + len(env_paths)} CSV files to outputs/results/")


if __name__ == "__main__":
    main()
