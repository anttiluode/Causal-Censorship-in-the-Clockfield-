"""
plot_causal_structure.py

Generate Penrose-style diagrams and causal structure plots for the
Clockfield censorship paper.

Produces:
1. Characteristic speed profile c_eff(r)
2. Null geodesic trajectories (ingoing vs outgoing)
3. Penrose-Clockfield dictionary visualization
4. Deep freeze limit convergence
5. Principal symbol (characteristic cone) collapse

Antti Luode — PerceptionLab, Helsinki, Finland
Claude Opus (Anthropic) — Implementation
April 2026
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import matplotlib.patches as mpatches

# Import core functions
from clockfield_causal_censorship import (
    TAU, XI, BETA_0, SIGMA, C_0,
    gamma, beta_bps, u_field,
    compute_null_geodesics, characteristic_profile,
    principal_symbol_analysis, escape_rate_scaling,
    deep_freeze_limit
)


def plot_characteristic_profile(ax):
    """Plot c_eff(r), Γ(r), and u(r) with three regions marked."""
    prof = characteristic_profile(r_max=4.0, n_points=2000)
    r = prof['r']
    
    ax.plot(r, prof['gamma'], 'b-', linewidth=2, label='Γ(r)')
    ax.plot(r, prof['c_eff'], 'r-', linewidth=2, label='c_eff(r)/c₀')
    
    # Mark shell
    r_s = prof['r_shell']
    g_f = prof['gamma_freeze']
    ax.axvline(r_s, color='green', linestyle='--', alpha=0.7, label=f'Γ-shell (r={r_s:.2f}σ)')
    ax.axhline(g_f, color='green', linestyle=':', alpha=0.5)
    
    # Shade regions
    ax.axvspan(0, r_s * 0.7, alpha=0.1, color='red', label='Region III (Frozen)')
    ax.axvspan(r_s * 0.7, r_s * 1.3, alpha=0.1, color='green', label='Region II (Shell)')
    ax.axvspan(r_s * 1.3, 4.0, alpha=0.1, color='blue', label='Region I (Thawed)')
    
    ax.set_xlabel('r / σ', fontsize=12)
    ax.set_ylabel('Dimensionless', fontsize=12)
    ax.set_title('Characteristic Speed & Metric Profile', fontsize=13)
    ax.legend(fontsize=8, loc='right')
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1.1)
    ax.grid(True, alpha=0.3)


def plot_null_geodesics(ax):
    """Plot ingoing and outgoing null geodesics."""
    # Ingoing
    ing = compute_null_geodesics(r_start=3.0, r_end=0.01, direction=-1, n_steps=200000, dt=0.0005)
    ax.plot(ing['t'], ing['r'], 'b-', linewidth=2, label='Ingoing null geodesic')
    
    # Outgoing from various starting points
    for r0, color, alpha in [(0.01, 'r', 1.0), (0.3, 'orange', 0.8), (0.5, 'gold', 0.6)]:
        out = compute_null_geodesics(r_start=r0, r_end=5.0, direction=+1, n_steps=200000, dt=0.0005)
        label = f'Outgoing (r₀={r0})' if alpha == 1.0 else f'Outgoing (r₀={r0})'
        ax.plot(out['t'], out['r'], color=color, linewidth=2, alpha=alpha, label=label)
    
    # Mark shell
    prof = characteristic_profile()
    ax.axhline(prof['r_shell'], color='green', linestyle='--', alpha=0.7, label='Γ-shell')
    
    ax.set_xlabel('Coordinate time t', fontsize=12)
    ax.set_ylabel('Radius r / σ', fontsize=12)
    ax.set_title('Null Geodesics: Signals Enter Easily, Escape Slowly', fontsize=13)
    ax.legend(fontsize=8)
    ax.set_ylim(0, 4)
    ax.grid(True, alpha=0.3)


def plot_cone_collapse(ax):
    """Plot the characteristic cone collapse at the shell."""
    r = np.linspace(0, 4, 500)
    beta = beta_bps(r)
    g = gamma(beta)
    
    # Draw light cones at several radial positions
    positions = [0.2, 0.5, 0.8, 1.0, 1.5, 2.0, 3.0]
    prof = characteristic_profile()
    
    for r_pos in positions:
        idx = np.argmin(np.abs(r - r_pos))
        cone_width = g[idx] * 0.3  # Scale for visibility
        
        # Draw cone
        color = 'red' if r_pos < prof['r_shell'] else ('green' if abs(r_pos - prof['r_shell']) < 0.3 else 'blue')
        ax.plot([r_pos, r_pos + cone_width], [0, 0.3], color=color, linewidth=1.5)
        ax.plot([r_pos, r_pos - cone_width], [0, 0.3], color=color, linewidth=1.5)
        ax.plot([r_pos, r_pos + cone_width], [0, -0.3], color=color, linewidth=1.5)
        ax.plot([r_pos, r_pos - cone_width], [0, -0.3], color=color, linewidth=1.5)
    
    # Shell
    ax.axvline(prof['r_shell'], color='green', linestyle='--', alpha=0.7)
    
    # Cone width profile on top
    ax2 = ax.twinx()
    ax2.plot(r, g, 'k-', linewidth=1, alpha=0.3)
    ax2.set_ylabel('Γ(r)', fontsize=10, color='gray')
    ax2.tick_params(axis='y', labelcolor='gray')
    
    ax.set_xlabel('r / σ', fontsize=12)
    ax.set_ylabel('Light cone extent', fontsize=12)
    ax.set_title('Characteristic Cone Collapse at the Γ-Shell', fontsize=13)
    ax.set_xlim(0, 4)
    ax.set_ylim(-0.5, 0.5)
    ax.grid(True, alpha=0.3)
    
    # Legend
    red_patch = mpatches.Patch(color='red', alpha=0.5, label='Frozen core')
    green_patch = mpatches.Patch(color='green', alpha=0.5, label='Γ-shell')
    blue_patch = mpatches.Patch(color='blue', alpha=0.5, label='Thawed vacuum')
    ax.legend(handles=[red_patch, green_patch, blue_patch], fontsize=8, loc='upper left')


def plot_deep_freeze(ax):
    """Plot the deep freeze limit: lifetime and Γ_core vs β₀."""
    betas = np.logspace(0, 4, 200)
    
    gamma_core = 1.0 / (1.0 + TAU * betas)**2
    lifetime = (1.0 + TAU * betas)**5
    
    ax.semilogy(betas, lifetime, 'r-', linewidth=2, label='Lifetime ∝ (1+τβ₀)⁵')
    
    ax2 = ax.twinx()
    ax2.loglog(betas, gamma_core, 'b-', linewidth=2, label='Γ_core')
    ax2.set_ylabel('Γ at core', fontsize=10, color='blue')
    ax2.tick_params(axis='y', labelcolor='blue')
    
    ax.set_xlabel('β₀ (peak amplitude)', fontsize=12)
    ax.set_ylabel('Lifetime (dynamical times)', fontsize=10, color='red')
    ax.tick_params(axis='y', labelcolor='red')
    ax.set_title('Deep Freeze Limit: τβ₀ → ∞ ⟹ Event Horizon', fontsize=13)
    ax.set_xscale('log')
    ax.grid(True, alpha=0.3)
    
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, fontsize=8, loc='center left')


def plot_penrose_diagram(ax):
    """
    Draw a schematic Penrose-style diagram for the Clockfield,
    showing the three regions and the causal structure.
    """
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_aspect('equal')
    
    # Diamond boundary (conformal infinity)
    diamond = plt.Polygon([
        (0, 1.3),   # i⁺ (future timelike infinity)
        (1.3, 0),   # i⁰ (spatial infinity, right)
        (0, -1.3),  # i⁻ (past timelike infinity)
        (-1.3, 0),  # i⁰ (spatial infinity, left)
    ], fill=False, edgecolor='black', linewidth=2)
    ax.add_patch(diamond)
    
    # Region I (thawed) - outer
    region_I = plt.Polygon([
        (0, 1.3), (1.3, 0), (0, -1.3), (-0.3, 0)
    ], alpha=0.15, color='blue')
    ax.add_patch(region_I)
    
    # Γ-shell (green line)
    shell_x = [-0.3, -0.3]
    shell_y = [-0.9, 0.9]
    ax.plot(shell_x, shell_y, 'g-', linewidth=3, label='Γ-shell (Cauchy horizon)')
    
    # Region III (frozen core) - inner
    region_III = plt.Polygon([
        (-0.3, 0.9), (-1.3, 0), (-0.3, -0.9)
    ], alpha=0.2, color='red')
    ax.add_patch(region_III)
    
    # Frozen core singularity (Γ = 0)
    ax.plot([-1.3], [0], 'r*', markersize=15)
    
    # Null geodesics (45° lines in conformal coords)
    # Ingoing: crosses shell easily
    ax.annotate('', xy=(-0.7, 0.3), xytext=(0.5, 0.9),
                arrowprops=dict(arrowstyle='->', color='blue', lw=1.5))
    ax.text(0.1, 0.75, 'ingoing\nnull', fontsize=7, color='blue', ha='center')
    
    # Outgoing: trapped inside
    ax.annotate('', xy=(-0.5, 0.7), xytext=(-0.8, 0.1),
                arrowprops=dict(arrowstyle='->', color='red', lw=1.5, linestyle='dashed'))
    ax.text(-0.85, 0.45, 'trapped\nnull', fontsize=7, color='red', ha='center')
    
    # Labels
    ax.text(0.5, 0, 'Region I\n(Thawed)\nGlobally\nHyperbolic', fontsize=8, ha='center', va='center', color='blue')
    ax.text(-0.8, 0, 'Region III\n(Frozen)\nΓ → 0', fontsize=8, ha='center', va='center', color='red')
    ax.text(0, 1.4, 'i⁺', fontsize=10, ha='center')
    ax.text(0, -1.4, 'i⁻', fontsize=10, ha='center')
    ax.text(1.4, 0, 'i⁰', fontsize=10, ha='center')
    ax.text(-1.4, 0, 'Γ=0', fontsize=10, ha='center', color='red')
    ax.text(0.7, 0.7, 'I⁺', fontsize=10, ha='center', style='italic')
    ax.text(0.7, -0.7, 'I⁻', fontsize=10, ha='center', style='italic')
    
    ax.set_title('Clockfield Penrose Diagram (Schematic)', fontsize=13)
    ax.axis('off')
    ax.legend(fontsize=8, loc='lower right')


def plot_regularity_comparison(ax):
    """
    Show the regularity-dependent outcome of strong cosmic censorship:
    C⁰ (fails) vs Hyperbolic (holds).
    """
    categories = ['C⁰ extension\n(frozen region\nas trivial limit)', 
                   'Hyperbolic\nsolutions only\n(PDE must propagate)']
    cc_holds = [False, True]
    colors = ['#ff6b6b', '#51cf66']
    labels = ['Strong CC FAILS\n(extendible)', 'Strong CC HOLDS\n(inextendible)']
    
    bars = ax.bar(categories, [1, 1], color=colors, alpha=0.7, edgecolor='black')
    
    for bar, label in zip(bars, labels):
        ax.text(bar.get_x() + bar.get_width()/2, 0.5, label,
                ha='center', va='center', fontsize=10, fontweight='bold')
    
    ax.set_ylim(0, 1.2)
    ax.set_yticks([])
    ax.set_title('Strong Cosmic Censorship: Regularity Dependence\n(Same in GR and Clockfield)', fontsize=12)
    
    # Add GR comparison
    ax.text(0, 1.1, 'GR (R-N):\nDafermos & Luk 2017', fontsize=7, ha='center', color='gray')
    ax.text(1, 1.1, 'GR (R-N):\nLuk & Oh 2019', fontsize=7, ha='center', color='gray')


def main():
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Causal Censorship in the Clockfield\nNumerical Verification of Theorem 4.1', 
                 fontsize=16, fontweight='bold')
    
    plot_characteristic_profile(axes[0, 0])
    plot_null_geodesics(axes[0, 1])
    plot_penrose_diagram(axes[0, 2])
    plot_cone_collapse(axes[1, 0])
    plot_deep_freeze(axes[1, 1])
    plot_regularity_comparison(axes[1, 2])
    
    plt.tight_layout()
    
    output_path = 'clockfield_censorship.png'
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"Figure saved to {output_path}")
    plt.close()


if __name__ == '__main__':
    main()
