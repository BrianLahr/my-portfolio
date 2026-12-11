# Directional listening

A static Web Audio listening companion for the JAES augmented-auditory-reality study. The public build contains the two dry CMU Flite utterances, 72 pairs of MIT KEMAR horizontal responses, and 18 clock-aligned binaural decoder outputs (20 FLAC files including the two dry voices). Only the audio assets are delivered to the listener. Listen with stereo headphones.

The page is a prediction companion, not a listening test. Public examples use synthetic speech and MIT KEMAR normal-pinna HRIRs. The article evaluates the EARS corpus and MMHR HRIRs under its own conditions. A/B is intentionally not loudness-matched: at nominal `G = 20 dB`, the reinforced path is louder.

## What the page implements

- **Top-down scene.** Listener heading, Source A (target), Source B (interferer), the angular separation and the Gaussian attention lobe are drawn in the horizontal plane.
- **Direct path on its own clock.** The direct binaural mixture never passes through the delay. The selected delay is applied only to the reinforcement.
- **Six fixed network scenes.** Each preset is a different diagnostic-013 causal checkpoint, pre-rendered with a fixed look direction. The 64/32 models deliver after 96 samples (2.18 ms); the L16 models after 24 samples (0.54 ms).
- **Oracle-only free placement.** Rotating the head and moving either source is enabled only for the oracle. The six trained networks are never evaluated at arbitrary head orientations.
- **Exact attention width.** The gain law uses `g_j = 10^(G a_j/20)` with `a_j = exp(-α_j² / 2σ²)`. Through 120° the analytical width is `σ = 0.39982 Δ`; above 120° the page uses the exact wrapped-angle optimum from `sigma_experiment.py` (59.41° at 180°), not a hard-coded 0.4Δ.
- **Click-free transitions.** Scene, model, pose, delay and seek changes crossfade the whole audio graph over 45 ms; A/B and gain changes ramp the wet gains. The old graph is stopped only after it has faded to silence. A fixed −2 dBFS safety limiter after the bus prevents hard clipping in extreme free placements; the fixed network scenes at 20 dB stay below its threshold. It does not equalize A/B.
- **Selected research figures.** Four full-resolution figures are copied unchanged from João Colombari's `results/jaes-2026-12-10/paper_figures/` at commit `4be6c28`: `fig02_sigma_policy_delay.png`, `fig03_separator_sdr.png`, `fig05_estimate_delay.png`, and `fig08_networks.png`. Captions link each PNG and its supporting CSV. They report MBSTOI predictions, not listening-test outcomes.

## Signal model

For a fixed network scene, the browser plays

```text
y[n] = d[n] + (g - 1) z[n - D],   g = 10^(G/20),
```

where `d` is the direct binaural mixture, `z` the clock-aligned target estimate, and `D` the selected total reinforcement delay. The direct term is not delayed. In free placement the oracle uses isolated images:

```text
y[n] = d[n] + Σ_j (g_j - 1) j[n - D],
g_j = 10^(G a_j/20),  a_j = exp(-α_j² / 2σ²).
```

`z` is exported from `net(...)` in `tools/render.py`, aligned with the input clock; the browser adds `D` once. Fixed network scenes use the nominal ceiling `g = 10^(G/20)`; the free oracle uses the attention-weighted `g_j`. The delay menu starts at each model's native delivery time so the reinforcement is causal, and includes the article's delay grid from that first causal value.

## Build locally

Use FFmpeg with the flite filter, the normal-pinna MIT KEMAR SOFA supplied by libmysofa, and Python with NumPy, SciPy, netCDF4, and PyTorch 2.6 or later. From the portfolio root, run:

```sh
python jaes-aar/tools/render.py
python -m http.server 8000
```

Open http://localhost:8000/jaes-aar/. The GitHub Actions workflow builds the same static directory and publishes it through GitHub Pages. No GPU or microphone is required. The renderer verifies the Git blob of every remote model and the architecture before loading them, and the workflow checks that exactly 20 FLAC files were produced.

## Provenance and image assets

- Joint decisions (9 Dec 2026), including nominal `G = 20 dB`, head-on-target delay analyses, the delay grid and the MBSTOI reference clock: `joaocolombari/tiresias_aar_benchmark`, `docs/jaes/DECISOES_2026-12-09.md`, commit `c838d98`.
- Figures and sigma policy: `results/jaes-2026-12-10`, commit `4be6c28`, run `383ae15`, config `4884f9ea`. The displayed PNGs and supporting CSV paths are linked directly from their page captions. Width values: `metrics/sigma_policy_by_separation.csv`; implementation: `src/aar_benchmark/sigma_experiment.py`.
- Network architecture and page checkpoints: `BrianLahr/jaes-special-issue-nov26`, pinned in `tools/render.py`. The article network run uses model commit `8a3dfd5`.
- Tiresias logo: the official project asset [`/tiresias-icon-full.png`](https://tiresias-web-gamma.vercel.app/tiresias-icon-full.png), downloaded unchanged on 11 December 2026 (SHA-256 `78c9fbde395a658e8f9982601930350bfbebda6e5458944c20cf1bc1331e0f5`).
- Tiresias REV-0 board photograph: the official project asset [`/board-size.jpeg`](https://tiresias-web-gamma.vercel.app/board-size.jpeg), proportionally resized to 1600 × 1147 px for the page; no crop or content alteration.

HRIR credit: Bill Gardner and Keith Martin, MIT Media Lab Machine Listening Group (1994), MIT KEMAR normal pinna. Speech synthesis: CMU Flite, SLT and RMS voices.
