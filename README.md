# The Cosmic Lung Hypothesis

**An exploratory covariant two-sector scalar-fluid model, with mathematical development and an interactive browser laboratory.**

**Author:** Angelo Daniele Mugnos  
**Development:** Created by Angelo Daniele Mugnos with assistance from AI tools.  
**Research status:** Independent exploratory work; not peer reviewed and not an established theory of gravity.

## Project website

This repository is prepared for GitHub Pages. After the first successful deployment, the project page will normally be available at:

`https://destino931.github.io/cosmic-lung-hypothesis/`

The repository name used in the URL is `cosmic-lung-hypothesis`. The GitHub Pages URL for this repository is `https://destino931.github.io/cosmic-lung-hypothesis/`.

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
- `archive/` — earlier versions 2.0–2.2, retained as a version history.
- `research/` — Python integration source, numerical CSV output and simulation summary.
- `assets/figures/` — numerical figure and simulation previews.
- `.github/workflows/pages.yml` — automated GitHub Pages deployment.

## Scientific scope and limitations

The current v2.3 manuscript derives a covariant effective model with one spacetime metric, one k-essence scalar field, and two pressureless matter sectors with opposite conformal couplings. It derives the sector continuity equations and the invariant

\[
\rho_A\rho_Ba^6=\mathrm{constant}.
\]

The sectors exchange energy with the common scalar field; the action does **not** contain a direct A-to-B transfer channel. The model does not yet derive a black-hole-to-white-hole transition, a second spacetime, or an eternal cosmic cycle. In classical spatially flat GR, the selected stable scalar and ordinary matter do not produce a nonsingular bounce. The optional LQC-inspired bounce in the browser lab is a separate effective module, not a consequence of the baseline action.

The simulation is a dimensionless exploratory numerical model. Its small numerical conservation residuals test the implementation of the stated equations; they do not validate the assumptions or the physical hypothesis.

## AI assistance and authorship

The project concept is presented by **Angelo Daniele Mugnos**. AI tools assisted with research structuring, mathematical exposition, code generation, simulation development, editing and website preparation. AI assistance is acknowledged transparently; the named author is responsible for the project's interpretation and for reviewing its content.

## Use and licensing

No open-source licence is granted by this repository. Unless a file states otherwise, all project content is reserved by the author. Public availability on GitHub does not by itself grant permission to reuse or redistribute the papers, figures, simulation or data. Please contact the author for permission.

## Citation

Mugnos, A. D. (2026). *The Cosmic Lung Hypothesis: A Minimal Covariant Two-Sector Scalar-Fluid Model, Stability Analysis, and Structural No-Go Results* (Version 2.3). Independent research manuscript.
