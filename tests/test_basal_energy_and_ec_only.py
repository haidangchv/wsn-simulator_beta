import unittest
import yaml

from core.network import WirelessSensorNetwork
from core.sensor import SensorNode
from core.sink import SinkNode
from routing.route_manager import RouteManager
from simulation.checkpoint import create_checkpoint_bytes, restore_checkpoint_bytes
from simulation.simulator import WSNSimulator


def _make_sensor(
    node_id: int,
    x: float,
    y: float,
    initial_energy: float = 0.01,
    remaining_energy: float | None = None,
    transmission_range: float = 200.0,
) -> SensorNode:
    return SensorNode(
        node_id=node_id,
        x=x,
        y=y,
        sensor_type="temperature",
        initial_energy=initial_energy,
        remaining_energy=(
            initial_energy if remaining_energy is None else remaining_energy
        ),
        transmission_range=transmission_range,
    )


class BasalEnergyAndECOnlyTest(unittest.TestCase):
    def test_config_yaml_uses_official_0002_basal_energy(self):
        with open("config.yaml", "r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
        self.assertAlmostEqual(
            float(cfg["energy"]["idle_energy_per_round_j"]),
            0.002,
            places=9,
        )
        self.assertAlmostEqual(
            float(cfg["energy"]["beacon_energy_per_round_j"]),
            0.0,
            places=9,
        )

    def test_basal_energy_applies_to_isolated_low_energy_and_respects_dead_nodes(self):
        """
        Verify:
        - Isolated node (NO_ROUTE) still consumes basal energy once per round and reaches DEAD.
        - LOW_ENERGY connected node still originates + consumes basal energy once per round.
        - DEAD node consumes 0.0 J and never revives.
        - Energy conservation holds exactly across radio + basal + cpu.
        """
        sink = SinkNode(x=0.0, y=0.0)
        s_active = _make_sensor(1, x=50.0, y=0.0, initial_energy=20.0)
        s_low = _make_sensor(2, x=60.0, y=0.0, initial_energy=1.0, remaining_energy=0.10)
        s_isolated = _make_sensor(3, x=1500.0, y=1500.0, initial_energy=0.004)
        s_dead = _make_sensor(4, x=70.0, y=0.0, initial_energy=1.0, remaining_energy=0.0)
        s_dead.update_state(energy_threshold_ratio=0.20)

        net = WirelessSensorNetwork(
            sensors=[s_active, s_low, s_isolated, s_dead],
            sink=sink,
        )
        net.build_topology()

        cfg = {
            "sensor": {"energy_threshold_ratio": 0.20},
            "packet": {"payload_size_bytes": 64, "sampling_interval_seconds": 10},
            "energy": {
                "e_elec_nj_per_bit": 50,
                "eps_fs_pj_per_bit_m2": 10,
                "eps_mp_pj_per_bit_m4": 0.0013,
                "per_hop_delay_ms": 10,
                "idle_energy_per_round_j": 0.002,
                "beacon_energy_per_round_j": 0.0,
            },
            "routing": {
                "algorithm": "lb_ecmhr",
                "energy_threshold_ratio": 0.20,
                "lb_ecmhr": {
                    "load_balancing_enabled": True,
                    "allow_low_energy_fallback": True,
                    "soft_energy_threshold_ratio": 0.02,
                },
            },
            "packet_crypto": {"enabled": False},
        }

        sim = WSNSimulator(network=net, config=cfg)
        start_remaining_total = sum(s.remaining_energy for s in net.sensors)

        # Round 1: isolated sensor drops from 0.004 -> 0.002 J (alive)
        sim.run_round()
        self.assertAlmostEqual(s_isolated.remaining_energy, 0.002, places=9)
        self.assertTrue(s_isolated.is_alive())
        self.assertEqual(s_dead.remaining_energy, 0.0)
        self.assertEqual(s_dead.state, "DEAD")
        self.assertLess(s_low.remaining_energy, 0.10 - 0.002)

        # Round 2: isolated sensor drops from 0.002 -> 0.000 J (DEAD at round 2)
        sim.run_round()
        self.assertAlmostEqual(s_isolated.remaining_energy, 0.0, places=9)
        self.assertEqual(s_isolated.state, "DEAD")
        self.assertEqual(s_isolated.death_round, 2)

        # Round 3: dead sensor stays at 0.0 J (never negative, no double charge)
        basal_before_r3 = sim.basal_energy_consumed_j
        sim.run_round()
        self.assertAlmostEqual(sim.basal_energy_consumed_j - basal_before_r3, 2 * 0.002, places=9)
        for s in net.sensors:
            self.assertGreaterEqual(s.remaining_energy, 0.0)

        # Exact conservation of energy
        total_sensor_drop = start_remaining_total - sum(s.remaining_energy for s in net.sensors)
        self.assertAlmostEqual(total_sensor_drop, sim.total_energy_consumed_j, places=9)
        self.assertAlmostEqual(
            sim.total_energy_consumed_j,
            sim.radio_energy_consumed_j + sim.basal_energy_consumed_j + sim.crypto_cpu_energy_j,
            places=9,
        )

    def test_fnd_hnd_tnd_lnd_reached_under_basal_depletion(self):
        sink = SinkNode(x=0.0, y=0.0)
        # 4 isolated nodes with staggered initial budgets so FND, HND, TND, LND are distinct
        sensors = [
            _make_sensor(1, 1000.0, 1000.0, initial_energy=0.002),  # dies r1 -> FND=1
            _make_sensor(2, 1100.0, 1000.0, initial_energy=0.004),  # dies r2 -> HND=2 (2/4)
            _make_sensor(3, 1200.0, 1000.0, initial_energy=0.006),  # dies r3 -> TND=3 (3/4)
            _make_sensor(4, 1300.0, 1000.0, initial_energy=0.010),  # dies r5 -> LND=5 (4/4)
        ]
        net = WirelessSensorNetwork(sensors=sensors, sink=sink)
        net.build_topology()

        cfg = {
            "sensor": {"energy_threshold_ratio": 0.20},
            "packet": {"payload_size_bytes": 64, "sampling_interval_seconds": 10},
            "energy": {
                "e_elec_nj_per_bit": 50,
                "eps_fs_pj_per_bit_m2": 10,
                "eps_mp_pj_per_bit_m4": 0.0013,
                "per_hop_delay_ms": 10,
                "idle_energy_per_round_j": 0.002,
                "beacon_energy_per_round_j": 0.0,
            },
            "routing": {"algorithm": "minimum_hop"},
            "packet_crypto": {"enabled": False},
        }
        sim = WSNSimulator(network=net, config=cfg)

        for _ in range(5):
            if sim.lnd_round is not None:
                break
            sim.run_round()

        m = sim.get_metrics()
        self.assertEqual(m["fnd_round"], 1)
        self.assertEqual(m["hnd_round"], 2)
        self.assertEqual(m["tnd_round"], 3)
        self.assertEqual(m["lnd_round"], 5)
        self.assertEqual(m["alive_nodes"], 0)
        self.assertAlmostEqual(m["total_remaining_energy_j"], 0.0, places=9)

        # Checkpoint round-trip preserves basal telemetry and tnd_round
        chk = create_checkpoint_bytes(sim, cfg)
        restored = restore_checkpoint_bytes(chk)["simulator"]
        self.assertEqual(restored.tnd_round, 3)
        self.assertAlmostEqual(restored.basal_energy_consumed_j, 0.022, places=9)

    def test_ec_only_ignores_load_but_breaks_ties_by_bottleneck_and_uses_soft_fallback(self):
        """
        Controlled ablation invariant:
        - Source 1 can reach Sink in 2 hops via relay 2 (low energy 0.6 J, zero load)
          or relay 3 (high energy 1.8 J, heavily overloaded load=5.0),
          or in 3 hops via 4->5.
        - EC-only (load_balancing_enabled=False, max_extra_hops=0) must pick relay 3
          (higher bottleneck energy, ignoring load) and never detour 3 hops.
        - When relays 2 and 3 drop into soft-reserve band (e.g., 0.30 J = 15%, above 2%),
          EC-only still uses Stage-2 Soft Fallback and picks the higher-energy relay.
        """
        sink = SinkNode(x=100.0, y=0.0)
        s1 = _make_sensor(1, 0.0, 0.0, initial_energy=2.0, remaining_energy=2.0, transmission_range=200.0)
        s2 = _make_sensor(2, 50.0, 30.0, initial_energy=2.0, remaining_energy=0.6, transmission_range=200.0)
        s3 = _make_sensor(3, 50.0, -30.0, initial_energy=2.0, remaining_energy=1.8, transmission_range=200.0)
        s4 = _make_sensor(4, 30.0, -60.0, initial_energy=2.0, remaining_energy=2.0, transmission_range=200.0)
        s5 = _make_sensor(5, 70.0, -60.0, initial_energy=2.0, remaining_energy=2.0, transmission_range=200.0)
        for s in (s1, s2, s3, s4, s5):
            s.update_state(energy_threshold_ratio=0.20)

        net = WirelessSensorNetwork(sensors=[s1, s2, s3, s4, s5], sink=sink)
        net.graph.add_edge(1, 2, distance=50.0)
        net.graph.add_edge(2, "SINK", distance=50.0)
        net.graph.add_edge(1, 3, distance=50.0)
        net.graph.add_edge(3, "SINK", distance=50.0)
        net.graph.add_edge(1, 4, distance=40.0)
        net.graph.add_edge(4, 5, distance=40.0)
        net.graph.add_edge(5, "SINK", distance=40.0)

        ec_cfg = {
            "sensor": {"energy_threshold_ratio": 0.20},
            "routing": {
                "algorithm": "lb_ecmhr",
                "energy_threshold_ratio": 0.20,
                "lb_ecmhr": {
                    "load_balancing_enabled": False,
                    "hysteresis_enabled": False,
                    "max_extra_hops": 1,  # must be clamped to 0 internally by load_balancing_enabled=False
                    "allow_overload_fallback": True,
                    "allow_low_energy_fallback": True,
                    "soft_energy_threshold_ratio": 0.02,
                    "candidate_routes_per_source": 6,
                },
            },
        }
        rm = RouteManager(network=net, config=ec_cfg, algorithm="lb_ecmhr")
        res = rm.lb_ecmhr_router.route_source(
            1, load_factors={2: 0.0, 3: 5.0}, overloaded_nodes={3}
        )
        self.assertIsNotNone(res)
        self.assertEqual(res.path, [1, 3, "SINK"])
        self.assertEqual(res.detour_hops, 0)

        # Now drop s2 to 0.15 J and s3 to 0.30 J (both <= 0.40 J primary alpha=0.20, > 0.04 J soft alpha=0.02)
        s2.remaining_energy = 0.15
        s3.remaining_energy = 0.30
        s4.remaining_energy = 0.01  # below soft threshold
        for s in (s2, s3, s4):
            s.update_state(energy_threshold_ratio=0.20)

        res_soft = rm.lb_ecmhr_router.route_source(
            1, load_factors={2: 0.0, 3: 5.0}, overloaded_nodes={3}
        )
        self.assertIsNotNone(res_soft)
        self.assertTrue(res_soft.used_low_energy_fallback)
        self.assertEqual(res_soft.path, [1, 3, "SINK"])


if __name__ == "__main__":
    unittest.main()
