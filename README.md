# The Cosmic Lung Hypothesis

**An exploratory covariant two-sector scalar-fluid model, with mathematical development and an interactive browser laboratory.**

**Author:** Angelo Daniele Mugnos  
**Development:** Created by Angelo Daniele Mugnos with assistance from AI tools.  
**Research status:** Independent exploratory work; not peer reviewed and not an established theory of gravity.

## Project website

The live project page is available at:

`https://destino931.github.io/cosmic-lung-hypothesis/`

The repository name used in the URL is `cosmic-lung-hypothesis`. The GitHub Pages URL for this repository is `https://destino931.github.io/cosmic-lung-hypothesis/`. Only the current v2.3 manuscript is published; superseded drafts are not included in the live project.

## Publish on GitHub Pages

1. Create a **public** GitHub repository named `cosmic-lung-hypothesis` (or use another name and update the URL accordingly).
2. Upload the contents of this folder to the repository root. The `.github/workflows/pages.yml` file must be included.
3. Set the repository's default branch to `main` if it is not already.
4. Open **Settings → Pages** and set **Build and deployment → Source** to **GitHub Actions**.
5. Push/commit the files to `main`. The included workflow uploads this static site and deploys it to GitHub Pages. Check the **Actions** tab for the deployment result and the final Pages URL.

The deployment workflow is based on GitHub's documented Pages Actions flow: checkout, configure Pages, upload the Pages artifact, and deploy it. See [GitHub's Pages publishing documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

### Publish using Git from your computer

After creating the empty repository on GitHub, extract this package and run these commands from the extracted folder (replace the remote URL with the one GitHub shows for your repository):

```bash
git init
git add .
git commit -m "Publish Cosmic Lung Hypothesis website"
git branch -M main
git remote add origin https://github.com/<YOUR-GITHUB-USERNAME>/cosmic-lung-hypothesis.git
git push -u origin main
```

Then select **GitHub Actions** as the Pages source as described above.

## What's included

- `index.html` — project landing page, model summary, equations, scientific status, references and downloads.
- `simulation/index.html` — standalone interactive Cosmic Lung Lab (v2), embedded in the project site and also accessible directly.
- `assets/papers/` — current v2.3 manuscript in PDF and editable DOCX form.
- `research/` — Python integration source, numerical CSV output and simulation summary.
- `research/black-hole-pressure-gradient.html` — separate radial Schwarzschild test-field supplement.
- `research/black_hole_pressure_gradient.py` — reproducible nonlinear boundary-value solver for Schwarzschild and flat-space controls.
- `research/black_hole_pressure_gradient_summary.txt` — numerical parameters, diagnostics and control results.
- `assets/figures/` — numerical figure and simulation previews.
- `.github/workflows/pages.yml` — automated GitHub Pages deployment.

## Scientific scope and limitations

The current v2.3 manuscript derives a covariant effective model with one spacetime metric, one k-essence scalar field, and two pressureless matter sectors with opposite conformal couplings. It derives the sector continuity equations and the invariant

\[
\rho_A\rho_Ba^6=\mathrm{constant}.
\]

The sectors exchange energy with the common scalar field; the action does **not** contain a direct A-to-B transfer channel. The model does not yet derive a black-hole-to-white-hole transition, a second spacetime, or an eternal cosmic cycle. In classical spatially flat GR, the selected stable scalar and ordinary matter do not produce a nonsingular bounce. The optional LQC-inspired bounce in the browser lab is a separate effective module, not a consequence of the baseline action.

The simulation is a dimensionless exploratory numerical model. Its small numerical conservation residuals test the implementation of the stated equations; they do not validate the assumptions or the physical hypothesis.

### Black-hole radial test-field supplement

A separate supplement tests whether a prescribed imbalance between the A and B matter-sector traces can source a radial k-essence profile around a fixed Schwarzschild black hole. It solves the static radial boundary-value problem, evaluates scalar stress anisotropy and opposite conformal fifth forces, and compares with a matched flat-space control.

The test is deliberately limited: the matter source is externally prescribed, the metric is fixed, and there is no backreaction or observational fit. In the baseline v2.3 action, an isolated static black hole does not source a nonzero scalar profile by its mass alone. A curvature-sourced mechanism would require a new action term such as a specified scalar–Gauss–Bonnet coupling and a separate backreacting analysis.

Reproduce it with Python 3, NumPy and SciPy. Install the dependencies with the package manager, then run:
python -m pip install numpy scipy
python research/black_hole_pressure_gradient.py --output black-hole-test-output

## AI assistance and authorship

The project concept is presented by **Angelo Daniele Mugnos**. AI tools assisted with research structuring, mathematical exposition, code generation, simulation development, editing and website preparation. AI assistance is acknowledged transparently; the named author is responsible for the project's interpretation and for reviewing its content.

## Use and licensing

No open-source licence is granted by this repository. Unless a file states otherwise, all project content is reserved by the author. Public availability on GitHub does not by itself grant permission to reuse or redistribute the papers, figures, simulation or data. Please contact the author for permission.

## Citation

Mugnos, A. D. (2026). *The Cosmic Lung Hypothesis: A Minimal Covariant Two-Sector Scalar-Fluid Model, Stability Analysis, and Structural No-Go Results* (Version 2.3). Independent research manuscript.
