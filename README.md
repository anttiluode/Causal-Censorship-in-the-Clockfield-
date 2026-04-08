# Causal Censorship in the Clockfield

**A Degenerate Null Surface Theorem Connecting the Clockfield Framework to Penrose's Cosmic Censorship Program**

Antti Luode — PerceptionLab, Helsinki, Finland  
Mathematical analysis: Claude Opus (Anthropic)  
April 2026

> *Do not hype. Do not lie. Just show.*

---

## What This Is

A rigorous mathematical analysis of the causal structure of the Clockfield's effective Lorentzian geometry, establishing a precise dictionary between the Clockfield's freeze/thaw dynamics and Penrose's cosmic censorship conjectures (as reviewed in Landsman, 2021, arXiv:2101.02687).

## The Main Result

**Theorem 4.1:** The Γ-shell of the Clockfield — the surface where Γ(β) = 1/(1+τβ)² crosses the freeze threshold — is a degenerate characteristic surface of the effective Lorentzian metric. The thawed exterior (Region I) is globally hyperbolic. The maximal globally hyperbolic development of initial data in Region I terminates at the shell. In the deep-freeze limit (τβ₀ → ∞), the shell becomes a true event horizon.

## What This Proves

- The "Topological Quarantine" argument is not a metaphor — it is a theorem about causal structure
- The Clockfield inherits the same regularity-dependent cosmic censorship structure as GR
- Strong CC holds in the hyperbolic regularity class, fails in C⁰ — matching Dafermos-Luk / Luk-Oh results
- The BPS soliton is the Clockfield's Kerr (universal attractor = final state conjecture analog)

## What This Does NOT Prove

- Lorentz covariance of the fundamental action (still the central open problem)
- That the effective metric is a solution to Einstein's equations (it is not)
- That the Clockfield describes real physics (internal consistency ≠ physical truth)
- Resolution of the three-constraint tension

## Files

| File | Description |
|------|-------------|
| `paper.md` | The full paper |
| `clockfield_causal_censorship.py` | Numerical verification of Theorem 4.1 |
| `plot_causal_structure.py` | Visualization (Penrose diagram, null geodesics, cone collapse) |
| `censorship_results.json` | Computed numerical results |
| `clockfield_censorship.png` | Output figure |

## How to Run

```bash
pip install numpy matplotlib

# Run the numerical verification
python clockfield_causal_censorship.py

# Generate figures
python plot_causal_structure.py
```

## The Penrose-Clockfield Dictionary

| Penrose / GR | Clockfield |
|---|---|
| Spacetime (M, g) | Effective metric g_eff = diag(−Γ², 1, r², r²sin²θ) |
| Event horizon H⁺_E | Γ-shell (where c_eff → 0) |
| Black hole region B | Frozen core (Γ → 0) |
| Singularity | Complete freeze (PDE identically trivial) |
| Cauchy horizon H⁺_C | Shell as boundary of thawed region |
| Strong CC (MGHD inextendible) | PDE character changes at shell |
| Weak CC (I⁺ complete) | Region I has standard causal structure |
| Hawking radiation | Thaw cascade (rate ∝ (1+τβ)⁻⁵) |
| Final state (Kerr) | BPS soliton (universal attractor) |

## Lineage

This repository is part of the Clockfield program:
- [FrozenTime](https://github.com/anttiluode/FrozenTime) — Mathematical foundations
- [ClockfieldCollapse](https://github.com/anttiluode/ClockfieldCollapse) — Entropy and topology
- [ClockfieldBigBang](https://github.com/anttiluode/ClockfieldBigBang) — Cosmology as thaw cascade
- [SolvingClockfieldLorentzCovariance](https://github.com/anttiluode/SolvingClockfieldLorentzCovariance) — Topological quarantine

## References

- Landsman, K. (2021). Singularities, black holes, and cosmic censorship: A tribute to Roger Penrose. arXiv:2101.02687.
- Penrose, R. (1965). Gravitational collapse and space-time singularities. Phys. Rev. Lett. 14, 57.
- Penrose, R. (1979). Singularities and time-asymmetry. In *General Relativity: An Einstein Centenary Survey*.
- Dafermos, M. & Luk, J. (2017). The interior of dynamical vacuum black holes I. arXiv:1710.01722.
- Luk, J. & Oh, S.-J. (2019). Strong cosmic censorship in spherical symmetry. Ann. Math. 190, 1.

---

*The Clockfield framework and all original physical insights are the work of Antti Luode.*  
*Do not hype. Do not lie. Just show.*
