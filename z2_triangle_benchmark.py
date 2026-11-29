"""
Analytical Benchmark: Context Triangle over Z_2 (Section 4.1)
Reproduces Table 2 from:
"Topological Selection and Forceless Causality: Cech Cohomology and the
Minimum Description Length Variational Principle in Substrateless Onto-Information Theory"
"""

import itertools
from typing import Dict, List, Tuple


def evaluate_triangle_scenario(
    parity_rules: Dict[Tuple[str, str], int],
    lambda_rigidity: float = 10.0,
) -> dict:
    """
    Evaluates Cech 1-cocycle, cohomology obstruction class [g] in H^1(U, Z_2),
    and onto-action functional S_AF for a 3-cycle context cover:
    U_1 = {A, B}, U_2 = {B, C}, U_3 = {C, A}.
    """
    nodes = ["A", "B", "C"]
    # Open cover sets and their pairwise overlaps
    # U_1 = {A, B}, U_2 = {B, C}, U_3 = {C, A}
    # Overlaps: U_12 = {B}, U_23 = {C}, U_31 = {A}

    # Find admissible local sections F(U_i) satisfying x_u ^ x_v = c_uv (mod 2)
    f_u1 = [(a, b) for a, b in itertools.product([0, 1], repeat=2) if (a ^ b) == parity_rules[("A", "B")]]
    f_u2 = [(b, c) for b, c in itertools.product([0, 1], repeat=2) if (b ^ c) == parity_rules[("B", "C")]]
    f_u3 = [(c, a) for c, a in itertools.product([0, 1], repeat=2) if (c ^ a) == parity_rules[("C", "A")]]

    # Pick canonical local representatives s_i in F(U_i)
    s1 = f_u1[0]  # (A_1, B_1)
    s2 = f_u2[0]  # (B_2, C_2)
    s3 = f_u3[0]  # (C_3, A_3)

    # Compute Cech 1-cochain g_{ij} on overlaps (rho_{ji}(s_j) = g_{ij} + rho_{ij}(s_i) mod 2)
    g12 = (s2[0] - s1[1]) % 2  # overlap {B}
    g23 = (s3[0] - s2[1]) % 2  # overlap {C}
    g31 = (s1[0] - s3[1]) % 2  # overlap {A}

    cocycle = (g12, g23, g31)
    # Cohomology obstruction class [g] in H^1(S^1, Z_2) ~= Z_2 is the holonomy sum mod 2
    obstruction_class = sum(cocycle) % 2

    # Check existence of a global section S = (x_A, x_B, x_C) in F(X)
    global_sections: List[Tuple[int, int, int]] = []
    for a, b, c in itertools.product([0, 1], repeat=3):
        if (
            (a ^ b) == parity_rules[("A", "B")]
            and (b ^ c) == parity_rules[("B", "C")]
            and (c ^ a) == parity_rules[("C", "A")]
        ):
            global_sections.append((a, b, c))

    # Minimum mismatch count across overlaps over all choices of local sections
    min_mismatches = min(
        ((loc2[0] ^ loc1[1]) + (loc3[0] ^ loc2[1]) + (loc1[0] ^ loc3[1]))
        for loc1, loc2, loc3 in itertools.product(f_u1, f_u2, f_u3)
    )

    # MDL description costs (bits):
    # Each local context U_i has 2 admissible states -> 1 bit for state + 1 bit rule spec = 2 bits
    # Unrefined 3-cover independent specification: 3 * 2 = 6 bits;
    # Coherent global section S compresses to N = 3 bits (subadditive compression: 3 < 6).
    if obstruction_class == 0:
        l_mdl_eff = 3.0
    else:
        l_mdl_eff = 6.0

    s_af_unrefined = l_mdl_eff + lambda_rigidity * min_mismatches
    # Optimal cover refinement severs one frustrated overlap, leaving a single local SOI event (2 bits)
    s_af_refined_local = 2.0

    return {
        "cocycle": cocycle,
        "obstruction_class": obstruction_class,
        "global_sections": global_sections,
        "min_mismatches": min_mismatches,
        "S_AF_unrefined": s_af_unrefined,
        "S_AF_local_SOI": s_af_refined_local,
    }


def main() -> None:
    lambda_val = 10.0

    # Scenario 1: Consistent parity rules (A = B, B = C, C = A -> parity = 0)
    consistent_rules = {("A", "B"): 0, ("B", "C"): 0, ("C", "A"): 0}
    res1 = evaluate_triangle_scenario(consistent_rules, lambda_rigidity=lambda_val)

    # Scenario 2: Cyclic negation (A != B, B != C, C != A -> parity = 1)
    contextual_rules = {("A", "B"): 1, ("B", "C"): 1, ("C", "A"): 1}
    res2 = evaluate_triangle_scenario(contextual_rules, lambda_rigidity=lambda_val)

    print("=" * 72)
    print("Analytical Benchmark: Context Triangle over Z_2 (lambda = 10.0 bits)")
    print("=" * 72)

    for idx, (label, res) in enumerate(
        [("Scenario 1: Consistent (A=B, B=C, C=A)", res1), ("Scenario 2: Cyclic Negation (A!=B, B!=C, C!=A)", res2)],
        start=1,
    ):
        print(f"\n[{label}]")
        print(f"  Cech 1-cocycle (g_12, g_23, g_31) : {res['cocycle']}")
        print(f"  Obstruction class [g] in H^1      : {res['obstruction_class']} ({'trivial' if res['obstruction_class'] == 0 else 'obstructed'})")
        print(f"  Global sections F(X)              : {res['global_sections'] if res['global_sections'] else 'Empty (no global section)'}")
        print(f"  Assembly cost S_AF (unrefined)    : {res['S_AF_unrefined']:.1f} bits")
        if res["obstruction_class"] == 0:
            print("  AF variational outcome            : Retention of the global EOC")
        else:
            print(f"  AF variational outcome            : Forceless decay -> local SOI cost = {res['S_AF_local_SOI']:.1f} bits")


if __name__ == "__main__":
    main()
