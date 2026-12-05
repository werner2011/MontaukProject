# Publish on GitHub

Suggested repository name: `arcana-temporal-lab` (availability not checked). Suggested description: `Reproducible computational experiments in synthetic affective geometry and finite temporal order.` Suggested topics: `computational-neuroscience`, `quantum-dynamics`, `time-crystals`, `network-science`, `scientific-python`, `plotly`.

1. Review the MIT licensing choice and replace `ARCANA contributors` in LICENSE with the author name you want to publish. If you have collaborators or existing code under another license, confirm licensing rights. Edit CITATION.cff with your real public author identity. No personal account data was assumed.
2. Create an empty repository in the GitHub UI. Do not initialize a separate README if pushing the local prepared repository.
3. From the extracted root:

```bash
git init -b main
git add .
git commit -m "Release ARCANA III research prototype"
git remote add origin https://github.com/YOUR-USERNAME/arcana-temporal-lab.git
git push -u origin main
```

`YOUR-USERNAME` is a placeholder, not a verified repository URL. If your repository has a different name, use that URL. If Git asks, configure your own user.name/user.email.

4. GitHub Actions will run the numerical tests on push/PR if Actions is enabled. To publish the atlas, in Settings → Pages select GitHub Actions as source. Run the `Publish dashboard` workflow manually from Actions, then use the environment URL shown by GitHub. No accounts or external services were accessed in preparing this repository.
5. Create a GitHub Release tagged `v3.0.0` and attach the separately supplied raw-data ZIP if desired. Large NPZ files are gitignored to keep the repository smaller; the included dashboard and CSVs remain tracked. Raw data may be regenerated locally.

## Suggested release text

ARCANA III is an exploratory numerical framework that compares affective state-space geometry with temporal-order diagnostics in independent synthetic neural, exact finite Floquet and classical kicked-oscillator models. Version 3.0 adds matched controls, held-out PCA, a gain-zero ablation, local/global response comparisons, independent-seed quantum checks, a self-contained Plotly atlas and reproducibility tests. All reported findings are model-specific. No empirical neuroscience or new time-crystalline phase is claimed.
