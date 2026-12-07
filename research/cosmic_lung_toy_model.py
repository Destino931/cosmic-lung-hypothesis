#!/usr/bin/env python3
"""Reproducible homogeneous toy model for the Cosmic Lung scalar-sector exchange.

This is a dimensionless pedagogical integration, not a fit to cosmological data.
Requires: numpy, scipy, matplotlib.

Equations (M_pl = 1):
  P(X,chi) = X + eta X^2/M^4 - V(chi)
  V(chi) = V0 + m^2 chi^2/2 + lambda chi^4/4
  A_A = exp(+beta chi), A_B = exp(-beta chi)

  rho_A' + 3 H rho_A = + beta chi' rho_A
  rho_B' + 3 H rho_B = - beta chi' rho_B
  (1 + 6 eta X/M^4) chi'' + 3 H (1 + 2 eta X/M^4) chi'
      + V_chi = - beta (rho_A - rho_B)
  3 H^2 = rho_A + rho_B + rho_chi

The model is classical GR with a stable k-essence field. It does NOT contain
an LQC correction, a black-hole conversion operator, or a second spacetime.
"""
from __future__ import annotations
import argparse
import csv
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp


def run(output_dir: Path, t_end: float = 100.0) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)

    # Dimensionless illustrative parameters; not observational best fits.
    Mpl = 1.0
    beta = 0.5
    m = 2.0
    lam = 0.1
    eta = 0.1
    M = 2.0
    V0 = 2.0e-4

    # State y = [a, chi, chi_dot, rho_A, rho_B].
    y0 = np.array([1.0, 0.15, 0.0, 0.020, 0.015], dtype=float)

    def potential(chi: float) -> tuple[float, float]:
        V = V0 + 0.5 * m**2 * chi**2 + 0.25 * lam * chi**4
        dV = m**2 * chi + lam * chi**3
        return V, dV

    def diagnostics(y: np.ndarray) -> tuple[float, float, float, float, float]:
        a, chi, u, rA, rB = y
        X = 0.5 * u**2
        PX = 1.0 + 2.0 * eta * X / M**4
        D = 1.0 + 6.0 * eta * X / M**4
        V, dV = potential(chi)
        rho_chi = X + 3.0 * eta * X**2 / M**4 + V
        p_chi = X + eta * X**2 / M**4 - V
        rho_tot = rA + rB + rho_chi
        H = np.sqrt(max(rho_tot / (3.0 * Mpl**2), 0.0))
        cs2 = PX / D
        return H, rho_chi, p_chi, cs2, dV

    def rhs(t: float, y: np.ndarray) -> list[float]:
        a, chi, u, rA, rB = y
        H, rho_chi, p_chi, cs2, dV = diagnostics(y)
        X = 0.5 * u**2
        PX = 1.0 + 2.0 * eta * X / M**4
        D = 1.0 + 6.0 * eta * X / M**4
        u_dot = (-3.0 * H * PX * u - dV - beta * (rA - rB) / Mpl) / D
        rA_dot = -3.0 * H * rA + beta * u * rA / Mpl
        rB_dot = -3.0 * H * rB - beta * u * rB / Mpl
        return [a * H, u, u_dot, rA_dot, rB_dot]

    sol = solve_ivp(
        rhs, (0.0, t_end), y0, method="DOP853", dense_output=True,
        rtol=1e-10, atol=1e-12, max_step=0.05,
    )
    if not sol.success:
        raise RuntimeError(f"ODE solver failed: {sol.message}")

    t = np.linspace(0.0, t_end, 5000)
    arr = sol.sol(t)
    a, chi, u, rA, rB = arr

    H_values = np.empty_like(t)
    rho_chi_values = np.empty_like(t)
    p_chi_values = np.empty_like(t)
    cs2_values = np.empty_like(t)
    rho_tot_values = np.empty_like(t)
    p_tot_values = np.empty_like(t)
    for i, y in enumerate(arr.T):
        H_values[i], rho_chi_values[i], p_chi_values[i], cs2_values[i], _ = diagnostics(y)
        rho_tot_values[i] = rA[i] + rB[i] + rho_chi_values[i]
        p_tot_values[i] = p_chi_values[i]

    # Exact first integrals for pressureless A/B matter.
    com_A = rA * a**3
    com_B = rB * a**3
    invariant = rA * rB * a**6
    invariant_rel_error = float(np.max(np.abs(invariant / invariant[0] - 1.0)))

    # Check total energy continuity numerically: d rho_tot/dt + 3H(rho+p)=0.
    # The derivative is evaluated from the RHS to avoid noisy finite differences.
    continuity_residual = []
    for yi, Hi, rhoi, pi in zip(arr.T, H_values, rho_tot_values, p_tot_values):
        dyi = np.asarray(rhs(0.0, yi))
        a_i, chi_i, u_i, rAi, rBi = yi
        # rho_chi = X + 3 eta X^2/M^4 + V; differentiate analytically.
        X_i = 0.5 * u_i**2
        PX_i = 1.0 + 2.0 * eta * X_i / M**4
        D_i = 1.0 + 6.0 * eta * X_i / M**4
        V_i, dV_i = potential(chi_i)
        u_dot_i = dyi[2]
        rho_chi_dot = D_i * u_i * u_dot_i + dV_i * u_i
        rho_tot_dot = dyi[3] + dyi[4] + rho_chi_dot
        continuity_residual.append(rho_tot_dot + 3.0 * Hi * (rhoi + pi))
    continuity_scale = max(float(np.max(np.abs(H_values * rho_tot_values))), 1e-30)
    continuity_rel_error = float(np.max(np.abs(continuity_residual)) / continuity_scale)

    # Plot: scalar oscillation and anti-correlated comoving sector densities.
    fig, axes = plt.subplots(2, 1, figsize=(10.5, 7.2), sharex=True, constrained_layout=True)
    axes[0].plot(t, chi, label=r"$\chi/M_{\rm Pl}$")
    axes[0].set_ylabel(r"$\chi/M_{\rm Pl}$")
    axes[0].set_title("Damped scalar oscillations drive reversible sector exchange")
    axes[0].grid(True, alpha=0.25)
    axes[0].legend(loc="upper right")

    axes[1].plot(t, com_A / com_A[0], label=r"$\rho_A a^3/(\rho_A a^3)_0$")
    axes[1].plot(t, com_B / com_B[0], label=r"$\rho_B a^3/(\rho_B a^3)_0$")
    axes[1].plot(t, invariant / invariant[0], "--", label=r"$\rho_A\rho_B a^6/(\rho_A\rho_B a^6)_0$")
    axes[1].set_xlabel("Dimensionless time  t")
    axes[1].set_ylabel("Normalized comoving quantity")
    axes[1].grid(True, alpha=0.25)
    axes[1].legend(loc="best")
    fig.savefig(output_dir / "cosmic_lung_toy_simulation.png", dpi=200)
    plt.close(fig)

    # Machine-readable time series.
    with (output_dir / "cosmic_lung_toy_simulation.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["t", "a", "chi", "chi_dot", "rho_A", "rho_B", "rho_chi", "H", "cs2", "rho_A_a3", "rho_B_a3", "invariant_ratio"])
        for vals in zip(t, a, chi, u, rA, rB, rho_chi_values, H_values, cs2_values, com_A, com_B, invariant / invariant[0]):
            writer.writerow([f"{v:.12e}" for v in vals])

    summary = {
        "t_end": t_end,
        "a_final": float(a[-1]),
        "chi_final": float(chi[-1]),
        "H_final": float(H_values[-1]),
        "cs2_min": float(np.min(cs2_values)),
        "cs2_max": float(np.max(cs2_values)),
        "max_relative_invariant_error": invariant_rel_error,
        "max_relative_total_continuity_residual": continuity_rel_error,
        "chi_zero_crossings": int(np.count_nonzero(np.diff(np.signbit(chi)))),
        "rho_A_final": float(rA[-1]),
        "rho_B_final": float(rB[-1]),
    }
    with (output_dir / "cosmic_lung_toy_simulation_summary.txt").open("w", encoding="utf-8") as f:
        for key, value in summary.items():
            f.write(f"{key}: {value}\n")
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("cosmic_lung_output"))
    parser.add_argument("--t-end", type=float, default=100.0)
    args = parser.parse_args()
    result = run(args.output, args.t_end)
    for key, value in result.items():
        print(f"{key}: {value}")
