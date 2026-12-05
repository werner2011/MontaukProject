# Local validation record

Tested with Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, NetworkX 3.6.1 and Plotly 6.5.2.

- Default run: completed, all finite state-vector norm checks passed (largest error ~1.15e-13).
- `python -m pytest -q`: 9 passed, including analytic perfect-pulse checks, exact dense-matrix comparison, paired null, deterministic repeatability, neural step-size convergence, classical control and quick pipeline.
- `python -m pip install --no-build-isolation --no-deps -e .`: completed against already installed dependencies; `arcana --help` verified.
- Chromium/Playwright smoke test: all 16 chart objects rendered, update/restyle exercised and no page-level JavaScript errors. WebGL was unavailable in the test environment, so 2D fallback was exercised. Native 3D rendering and actual GitHub Actions/Pages deployment have not been verified here.

The default benchmark, tests, browser check and install were local. This is not peer review or empirical validation. The proposed CI workflow targets additional Python versions but has not run on GitHub yet.
