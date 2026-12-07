#!/usr/bin/env python3
"""Dimensionless static k-essence test field on a fixed Schwarzschild exterior.

NOT a self-consistent black-hole-plus-halo solution or an observational fit.
The Gaussian A-minus-B matter-trace source is prescribed and externally supported.
Requires numpy and scipy. Writes a CSV and numerical summary.
"""
from __future__ import annotations
import argparse, csv
from dataclasses import dataclass, asdict
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp

@dataclass(frozen=True)
class Model:
    source_amplitude: float = 2.0e-4
    source_radius: float = 8.0
    source_width: float = 2.0
    mu: float = 0.12
    epsilon: float = 0.025
    outer_radius: float = 80.0
    horizon_offset: float = 1.0e-4
    mesh_points: int = 900
    tolerance: float = 1.0e-8

def source(x, m, amplitude=None):
    a = m.source_amplitude if amplitude is None else amplitude
    return a*np.exp(-0.5*((x-m.source_radius)/m.source_width)**2)

def solve_schwarzschild(m, amplitude=None):
    xh=1+m.horizon_offset
    x=np.linspace(xh,m.outer_radius,m.mesh_points)
    def rhs(z,y):
        psi,u=y; f=1-1/z; fp=1/z**2; area=z*z*f
        principal=1-3*m.epsilon*f*u*u
        if np.any(principal<=0): raise RuntimeError("Radial hyperbolicity coefficient became non-positive.")
        numerator=z*z*(m.mu*m.mu*psi+source(z,m,amplitude))-(2*z*f+z*z*fp)*(u-m.epsilon*f*u**3)+area*m.epsilon*fp*u**3
        return np.vstack((u,numerator/(area*principal)))
    def boundary(ya,yb):
        f=1-1/xh
        q=xh*xh*f*(ya[1]-m.epsilon*f*ya[1]**3)
        qreg=(xh-1)*(m.mu*m.mu*ya[0]+source(np.array([1.0]),m,amplitude)[0])
        return np.array([q-qreg,yb[0]])
    seed=-source(x,m,amplitude)*m.source_width**2/(1+m.mu**2*m.source_width**2)
    sol=solve_bvp(rhs,boundary,x,np.vstack((seed,np.gradient(seed,x))),tol=m.tolerance,max_nodes=50000)
    if not sol.success: raise RuntimeError(sol.message)
    xx=np.linspace(xh,m.outer_radius,1500); psi,u=sol.sol(xx); du=sol.sol(xx,1)[1]
    f=1-1/xx; X=-.5*f*u*u; PX=1+2*m.epsilon*X; principal=1+6*m.epsilon*X
    P=X+m.epsilon*X*X-.5*m.mu*m.mu*psi*psi
    pr=P-2*X*PX; pt=P
    flux=xx*xx*f*PX*u
    flux_prime=(2*xx*f+1)*(u-m.epsilon*f*u**3)+xx*xx*f*(principal*du-m.epsilon*u**3/xx**2)
    residual=flux_prime-xx*xx*(m.mu*m.mu*psi+source(xx,m,amplitude))
    ratio=2*xx*xx*f*np.abs(u)
    out={"x":xx,"source":source(xx,m,amplitude),"psi":psi,"psi_prime":u,"P_X":PX,"radial_principal":principal,
         "rho_chi":-P,"p_r":pr,"p_t":pt,"pressure_anisotropy":pr-pt,
         "dp_r_dx":np.gradient(pr,xx),"dp_t_dx":np.gradient(pt,xx),
         "force_to_hover_ratio":ratio,"flux":flux,"ode_residual":residual}
    return sol,out

def solve_flat(m):
    x=np.linspace(.01,m.outer_radius,m.mesh_points)
    def rhs(z,y):
        psi,u=y; principal=1-3*m.epsilon*u*u
        if np.any(principal<=0): raise RuntimeError("Flat reference left the hyperbolic branch.")
        return np.vstack((u,(z*z*(m.mu*m.mu*psi+source(z,m))-2*z*(u-m.epsilon*u**3))/(z*z*principal)))
    def boundary(ya,yb): return np.array([ya[1],yb[0]])
    seed=-source(x,m)*m.source_width**2/(1+m.mu**2*m.source_width**2)
    sol=solve_bvp(rhs,boundary,x,np.vstack((seed,np.gradient(seed,x))),tol=m.tolerance,max_nodes=50000)
    if not sol.success: raise RuntimeError(sol.message)
    xx=np.linspace(1+m.horizon_offset,m.outer_radius,1500); psi,u=sol.sol(xx)
    return sol,{"x":xx,"psi":psi,"psi_prime":u}

def run(m,outdir):
    outdir.mkdir(parents=True,exist_ok=True)
    sol,d=solve_schwarzschild(m); flat_sol,flat=solve_flat(m)
    d["psi_flat_reference"]=flat["psi"]
    d["psi_schwarzschild_minus_flat"]=d["psi"]-flat["psi"]
    d["psi_prime_flat_reference"]=flat["psi_prime"]
    _,zero=solve_schwarzschild(m,0.0); _,opposite=solve_schwarzschild(m,-m.source_amplitude)
    canonical=Model(**{**asdict(m),"epsilon":0.0}); _,canon=solve_schwarzschild(canonical)
    wider=Model(**{**asdict(m),"outer_radius":120.0,"mesh_points":1100}); _,wide=solve_schwarzschild(wider)
    outer_delta=np.max(np.abs(d["psi"]-np.interp(d["x"],wide["x"],wide["psi"])))
    if np.max(np.abs(zero["psi"]))>1e-10: raise RuntimeError("Zero-source control failed.")
    symmetry=np.max(np.abs(d["psi"]+opposite["psi"]))
    if symmetry>1e-7: raise RuntimeError("A/B source sign-reversal control failed.")
    if np.min(d["P_X"])<=0 or np.min(d["radial_principal"])<=0: raise RuntimeError("Hyperbolicity check failed.")
    i=int(np.argmax(d["force_to_hover_ratio"]))
    flat_delta=float(np.max(np.abs(d["psi"]-flat["psi"])))
    flat_max=float(np.max(np.abs(flat["psi"])))
    summary={
      "status":"dimensionless static test-field benchmark; not an observational fit",
      "background":"fixed Schwarzschild exterior; no metric backreaction",
      "source":"externally supported Gaussian A-minus-B matter-trace imbalance",
      "parameters":str(asdict(m)),
      "Schwarzschild BVP iterations":sol.niter,"Schwarzschild mesh nodes":sol.x.size,
      "flat-reference BVP iterations":flat_sol.niter,
      "max |psi|, Schwarzschild":float(np.max(np.abs(d["psi"]))),
      "max |psi|, flat reference":flat_max,
      "max profile difference, Schwarzschild minus flat":flat_delta,
      "relative profile difference vs flat maximum":flat_delta/flat_max,
      "psi at source centre":float(np.interp(m.source_radius,d["x"],d["psi"])),
      "max |dpsi/dx|":float(np.max(np.abs(d["psi_prime"]))),
      "max fifth-force / static-hover acceleration":float(d["force_to_hover_ratio"][i]),
      "radius of max force ratio, r/rs":float(d["x"][i]),
      "minimum P_X":float(np.min(d["P_X"])),
      "minimum radial principal coefficient":float(np.min(d["radial_principal"])),
      "max |p_r-p_t|":float(np.max(np.abs(d["pressure_anisotropy"]))),
      "max |dp_r/dx|":float(np.max(np.abs(d["dp_r_dx"]))),
      "max ODE flux residual":float(np.max(np.abs(d["ode_residual"]))),
      "zero-source max |psi|":float(np.max(np.abs(zero["psi"]))),
      "source-reversal symmetry error":float(symmetry),
      "relative profile change at epsilon=0":float(np.max(np.abs(d["psi"]-canon["psi"]))/max(np.max(np.abs(canon["psi"])),1e-30)),
      "outer-boundary delta, r_out 80 vs 120":float(outer_delta)
    }
    with (outdir/"black_hole_pressure_gradient_results.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(d.keys())
        for i in range(len(d["x"])): w.writerow([f"{float(v[i]):.12e}" for v in d.values()])
    (outdir/"black_hole_pressure_gradient_summary.txt").write_text("".join(f"{k}: {v}\n" for k,v in summary.items()),encoding="utf-8")
    return summary

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=Path("black_hole_pressure_gradient_output"))
    p.add_argument("--source-amplitude",type=float,default=2e-4)
    p.add_argument("--epsilon",type=float,default=.025)
    p.add_argument("--mu",type=float,default=.12)
    a=p.parse_args()
    m=Model(source_amplitude=a.source_amplitude,epsilon=a.epsilon,mu=a.mu)
    for k,v in run(m,a.output).items(): print(f"{k}: {v}")
if __name__=="__main__": main()
