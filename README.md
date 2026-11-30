# Topological Selection and Forceless Causality: Čech Cohomology and the MDL Variational Principle in Substrateless Onto-Information Theory

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24665496.svg)](https://doi.org/10.5281/zenodo.24665496)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![Paper License: CC BY 4.0](https://img.shields.io/badge/Paper%20License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![LaTeX](https://img.shields.io/badge/Paper-LaTeX-008080.svg)](paper/substrateless_oi_cech_mdl.tex)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)

Official repository accompanying the paper **"Topological Selection and Forceless Causality: Čech Cohomology and the Minimum Description Length Variational Principle in Substrateless Onto-Information Theory"** by **Anatoly Pankratov** (ORCID: [0009-0001-2072-1599](https://orcid.org/0009-0001-2072-1599)).

* **Permanent Archival Record (Zenodo):** [https://doi.org/10.5281/zenodo.24665496](https://doi.org/10.5281/zenodo.24665496)

---

## Overview

This repository contains the universal LaTeX manuscript and computational benchmarks verifying the **Topological Decay Theorem for Emergent Onto-Complexes (EOCs)** within the paradigm of **Substrateless Onto-Information (OI)**.

By combining **Čech sheaf cohomology** on gauge $\mathcal{A}$-torsors with algorithmic information theory (**Minimum Description Length**, MDL), the model demonstrates how complex physical, cognitive, and institutional systems undergo **forceless phase decay** when internal contextual contradictions generate a non-trivial cohomological obstruction ($[g] \neq 0$).

### Core Mathematical Formulation

For a family of local sections $\{s_i \in \mathcal{F}(U_i)\}_{i \in I}$ over an open context cover $\mathcal{U} = \{U_i\}_{i \in I}$, the **onto-action functional** of the Action Framework (AF) is defined as:

$$\mathcal{S}_{\mathrm{AF}}[\{s_i\}, \mathcal{U}] = L_{\mathrm{MDL}}^{\mathrm{eff}}\big(\{s_i\}, \mathcal{U}\big) + \lambda \sum_{i < j} \mathcal{D}\big(\rho_{ij}(s_i), \rho_{ji}(s_j)\big)$$

where:
* $L_{\mathrm{MDL}}^{\mathrm{eff}}$ is the effective joint Minimum Description Length (in bits) accounting for subadditive compression across compatible overlaps;
* $\mathcal{D}(\cdot, \cdot)$ is an $\mathcal{A}(U_{ij})$-invariant informational divergence metric;
* $\lambda > 0$ is the topological rigidity constant.

**Main Stability & Decay Criterion (Theorem 1):**
1. A coherent macroscopic **Emergent Onto-Complex (EOC)** $S \in \mathcal{F}(X)$ exists as a stable global section if and only if the first Čech cohomology obstruction class vanishes:
   $$[g] = 0 \in \check{H}^1(\mathcal{U}, \mathcal{A})$$
2. When $[g] \neq 0$ and the mismatch penalty exceeds the critical compression threshold $\mathcal{E}_{\mathrm{crit}}(\mathcal{U}, \mathcal{U}')$, variational minimization $\delta \mathcal{S}_{\mathrm{AF}} = 0$ induces a **forceless topological refinement** $\mathcal{U} \to \mathcal{U}' = \{V_\alpha\}_{\alpha \in \Lambda}$ into locally consistent **Synchronous Onto-Initiation (SOI)** events with $[g]\vert_{V_\alpha} = 0$.

---

## Repository Structure

```text
substrateless-oi-cohomology/
├── paper/
│   ├── substrateless-oi-cohomology.tex    # Complete universal LaTeX source (article class)
│   ├── substrateless-oi-cohomology.pdf    # Compiled PDF manuscript
│   └── LICENSE-CC-BY-4.0.txt            # CC BY 4.0 license for the paper and theoretical text
├── src/
│   ├── z2_triangle_benchmark.py         # Exact analytical benchmark over Z_2 (Section 4.1)
│   └── random_graph_phase_decay.py      # Erdős–Rényi G(N, p) Monte Carlo simulation (Section 5)
├── results/
│   └── sim_results_N12_p035.csv         # Reference simulation data (Table 3 & Figure 1)
├── requirements.txt                     # Python dependencies
├── .gitignore                           # Git ignore rules for Python and LaTeX
├── CITATION.cff                         # Machine-readable citation metadata (with DOI)
├── LICENSE                              # Dual license notice (MIT for code + CC BY 4.0 for text)
└── README.md                            # Project documentation
```

---

## Quick Start & Reproducing Simulations

### 1. Clone the Repository
```bash
git clone https://github.com/a-pankratov/substrateless-oi-cohomology.git
cd substrateless-oi-cohomology
```

### 2. Install Dependencies
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
*(Core dependencies: `numpy`, `networkx`, `scipy`, `pandas`)*

### 3. Run Benchmarks & Phase Transition Simulation
```bash
# Run the analytical 3-cycle Z_2 contextuality benchmark (Table 2)
python src/z2_triangle_benchmark.py

# Reproduce the Erdős–Rényi random context graph phase decay experiment (Table 3, Figure 1)
python src/random_graph_phase_decay.py --nodes 12 --prob 0.35 --lambda-rigidity 10.0 --trials 50
```

### 4. Compile the LaTeX Manuscript
```bash
cd paper
pdflatex substrateless-oi-cohomology.tex
pdflatex substrateless-oi-cohomology.tex
```

---

## Key Simulation Results ($N = 12, p = 0.35, \lambda = 10.0\text{ bits}$)

| Contradiction Density $\eta$ | Obstructed Share $\check{H}^1 \neq 0$ (%) | $\langle \mathcal{S}_{\mathrm{AF}}(\mathrm{glob}) \rangle$ (bits) | $\langle \mathcal{S}_{\mathrm{AF}}(\mathrm{frag}) \rangle$ (bits) | $\langle \max \vert V_\alpha \vert / N \rangle$ |
| :---: | :---: | :---: | :---: | :---: |
| 0.00 | 0.0% | 13.00 | 13.10 | 0.992 |
| 0.10 | 84.0% | 32.40 | 13.06 | 0.995 |
| 0.20 | 98.0% | 49.60 | 13.06 | 0.995 |
| 0.40 | 100.0% | 53.20 | 13.22 | 0.982 |
| 0.60 | 100.0% | 55.20 | 13.16 | 0.987 |
| 1.00 | 100.0% | 63.20 | 13.06 | 0.995 |

---

## Citation & Attribution

If you use, adapt, or build upon the theoretical framework, terminology, or software in this repository, please attribute the author (**Anatoly Pankratov**) and cite:

```bibtex
@misc{Pankratov2026SubstratelessOI,
  author    = {Pankratov, Anatoly},
  title     = {Topological Selection and Forceless Causality: {\v{C}}ech Cohomology and the Minimum Description Length Variational Principle in Substrateless Onto-Information Theory},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24665496},
  url       = {https://doi.org/10.5281/zenodo.24665496}
}
```

---

## License & Attribution Terms

This repository is distributed under a **dual-licensing model** to ensure both open code reuse and explicit academic attribution:

* **Source Code (`src/`):** Licensed under the **MIT License** — free to use, modify, and distribute with copyright notice preserved (`Copyright (c) 2026 Anatoly Pankratov`).
* **Manuscript, Theoretical Framework & Data (`paper/`, `results/`, `README.md`):** Licensed under the **Creative Commons Attribution 4.0 International License ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/))** — free to share and adapt for any purpose, **provided appropriate credit is given to Anatoly Pankratov**.

See the root [LICENSE](LICENSE) file and [paper/LICENSE-CC-BY-4.0.txt](paper/LICENSE-CC-BY-4.0.txt) for full terms.
