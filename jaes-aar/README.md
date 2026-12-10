# Directional listening

A static Web Audio listening companion. The public build contains the two dry CMU Flite utterances, 72 pairs of MIT KEMAR horizontal responses, and 18 clock-aligned binaural decoder outputs. Only the audio assets are delivered to the listener. Listen with stereo headphones.

The six checkpoint Git blob IDs and experiment commits are pinned in `tools/render.py`. Each preset keeps the target/interferer world azimuths fixed while applying its listener yaw. The free scene uses clean source images with the angular attention law. Public listening examples use synthetic speech and MIT KEMAR rather than the benchmark's EARS and MMHR assets.

## Build locally

Use FFmpeg with the flite filter, the normal-pinna MIT KEMAR SOFA supplied by libmysofa, and Python with NumPy, SciPy, netCDF4, and PyTorch 2.6 or later. From the portfolio root, run the following commands.

```sh
python jaes-aar/tools/render.py
python -m http.server 8000
```

Open http://localhost:8000/jaes-aar/. The GitHub Actions workflow builds the same static directory and publishes it through GitHub Pages. No GPU or microphone is required. The renderer verifies the Git blob of every remote model and the architecture before loading them.

HRIR credit: Bill Gardner and Keith Martin, MIT Media Lab Machine Listening Group (1994), MIT KEMAR normal pinna. Speech synthesis: CMU Flite, SLT and RMS voices.
