"""
Computational Experiment: Phase Decay Simulation on Random Context Graphs (Section 5)
Reproduces Table 3 and Figure 1 from:
"Topological Selection and Forceless Causality: Cech Cohomology and the
Minimum Description Length Variational Principle in Substrateless Onto-Information Theory"
"""

import argparse
import os
from typing import Dict, List, Tuple

import networkx as nx
import numpy as np
import pandas as pd


def exact_min_frustrated_edges(n_nodes: int, edges: List[Tuple[int, int, int]]) -> Tuple[int, List[Tuple[int, int]]]:
    """
    Finds the exact global assignment x in {0, 1}^N minimizing the number of frustrated edges
    where x_u ^ x_v != c_e (mod 2). Returns (min_frust, frustrated_edge_list).
    Uses vectorized Gray/binary enumeration over 2^(N-1) states (fixing x_0 = 0 by Z_2 symmetry).
    """
    if not edges:
        return 0, []

    num_states = 1 << (n_nodes - 1)
    states = np.arange(num_states, dtype=np.uint32)

    u_arr = np.array([e[0] for e in edges], dtype=np.int32)
    v_arr = np.array([e[1] for e in edges], dtype=np.int32)
    c_arr = np.array([e[2] for e in edges], dtype=np.uint32)

    # Extract bits for u and v across all 2^(N-1) configurations
    x_u = (states[:, None] >> u_arr[None, :]) & 1
    x_v = (states[:, None] >> v_arr[None, :]) & 1
    mismatches = (x_u ^ x_v) ^ c_arr[None, :]
    frust_counts = mismatches.sum(axis=1)

    best_idx = int(np.argmin(frust_counts))
    min_frust = int(frust_counts[best_idx])
    best_mismatches = mismatches[best_idx]

    frustrated_edges = [(edges[i][0], edges[i][1]) for i in range(len(edges)) if best_mismatches[i] == 1]
    return min_frust, frustrated_edges


def simulate_phase_transition(
    n_nodes: int = 12,
    edge_prob: float = 0.35,
    lambda_rigidity: float = 10.0,
    trials: int = 50,
    seed: int = 42,
) -> pd.DataFrame:
    """
    Runs Monte Carlo simulations over Erdos-Renyi random context graphs G(N, p)
    across contradiction densities eta in {0.0, 0.1, ..., 1.0}.
    """
    rng = np.random.default_rng(seed)
    eta_grid = np.round(np.linspace(0.0, 1.0, 11), 2)
    records = []

    for eta in eta_grid:
        obstructed_count = 0
        s_glob_list = []
        s_frag_list = []
        max_comp_ratio_list = []

        for _ in range(trials):
            g = nx.erdos_renyi_graph(n_nodes, edge_prob, seed=int(rng.integers(0, 1_000_000_000)))
            # Generate baseline consistent configuration x* in Z_2^N
            x_star = rng.integers(0, 2, size=n_nodes)

            edges_with_parity: List[Tuple[int, int, int]] = []
            for u, v in g.edges():
                c_e = int(x_star[u] ^ x_star[v])
                # Inject local contradiction with probability eta
                if rng.random() < eta:
                    c_e = 1 - c_e
                edges_with_parity.append((u, v, c_e))

            n_frust, frustrated_edges = exact_min_frustrated_edges(n_nodes, edges_with_parity)

            # Non-trivial Cech cohomology obstruction H^1 != 0 iff n_frust > 0
            if n_frust > 0:
                obstructed_count += 1

            # Unrefined global cover onto-action cost: S_AF(glob) = (N + 1) + lambda * n_frust
            s_glob = (n_nodes + 1) + lambda_rigidity * n_frust
            s_glob_list.append(s_glob)

            # Optimal cover refinement: sever frustrated couplings to obtain U' = {V_alpha}
            g_refined = g.copy()
            g_refined.remove_edges_from(frustrated_edges)
            components = list(nx.connected_components(g_refined))

            # Fragmented cover cost: S_AF(frag) = sum_alpha (|V_alpha| + 1)
            s_frag = sum(len(comp) + 1 for comp in components)
            s_frag_list.append(s_frag)

            max_comp_size = max(len(comp) for comp in components) if components else 0
            max_comp_ratio_list.append(max_comp_size / n_nodes)

        records.append(
            {
                "eta": float(eta),
                "obstructed_share_pct": 100.0 * obstructed_count / trials,
                "S_AF_glob_mean": float(np.mean(s_glob_list)),
                "S_AF_frag_mean": float(np.mean(s_frag_list)),
                "max_component_ratio_mean": float(np.mean(max_comp_ratio_list)),
            }
        )

    return pd.DataFrame(records)


def main() -> None:
    parser = argparse.ArgumentParser(description="EOC Phase Decay Simulation on Random Context Graphs")
    parser.add_argument("--nodes", type=int, default=12, help="Number of Onto-Monads N (default: 12)")
    parser.add_argument("--prob", type=float, default=0.35, help="Erdos-Renyi edge probability p (default: 0.35)")
    parser.add_argument("--lambda-rigidity", type=float, default=10.0, help="Topological rigidity constant lambda in bits (default: 10.0)")
    parser.add_argument("--trials", type=int, default=50, help="Number of independent trials per eta (default: 50)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed (default: 42)")
    parser.add_argument("--output", type=str, default="results/sim_results_N12_p035.csv", help="Output CSV path")
    args = parser.parse_args()

    df = simulate_phase_transition(
        n_nodes=args.nodes,
        edge_prob=args.prob,
        lambda_rigidity=args.lambda_rigidity,
        trials=args.trials,
        seed=args.seed,
    )

    print("\nSimulation Results (Erdos-Renyi Random Context Graphs):")
    print(df.to_string(index=False, float_format=lambda x: f"{x:.3f}"))

    out_dir = os.path.dirname(args.output)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    df.to_csv(args.output, index=False)
    print(f"\nSaved results to: {args.output}")


if __name__ == "__main__":
    main()
