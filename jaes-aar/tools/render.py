"""Rebuild the listening examples from public, pinned inputs. Run with Python 3.11+."""
import argparse
import ctypes as ct
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import tempfile
from urllib.request import urlopen

import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve
import torch

FS = 44100
FINAL = '13d69a9a3edaaa780c4b19492ac83d8820fe8e76'
RTX_B = 'c7ba7c632599c06057c0fc8c6b1ce5b73d7afd6e'
MODELS = {
    'NET-RAW': (FINAL, '7a3fa4567a4b6b42cd2755e79def6a687b777115'),
    'SMALL-RAW-L16': (FINAL, 'f3b5aceff57881d535aefcaeb68ec5c5a482d438'),
    'SMALL-REF-L16': (FINAL, 'aeb2b6d08978723afe829f7a5622c2c2beff89c0'),
    'SMALL-REF-JIT4-L16': (FINAL, 'b11475715416aa3a4d02f245e98e65b43a49d8ec'),
    'SMALL-RAW': (RTX_B, '44f9e9679a1b893a66776d69ad56ff7f9e7db705'),
    'SMALL-RAW-JIT4': (RTX_B, '26c4c248af2d4ecc62b67a731659d74f6fd86379'),
}
# World azimuths with the head at 0 degrees; keep in step with the fixed scenes in app.js.
PRESETS = {'front': (0, 60), 'offset': (-10, 50), 'left': (0, -60)}
VOICES = [
    ('target', 'slt', 'Follow the blue river past the old stone bridge. The water is calm today.'),
    ('interferer', 'rms', 'The evening train leaves the station at seven. Bring your coat for the journey.'),
]


def fetch(rev, path, blob, dest):
    base = 'https://raw.githubusercontent.com/BrianLahr/jaes-special-issue-nov26/'
    with urlopen(base + rev + '/' + path, timeout=60) as response:
        data = response.read()
    actual = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    if actual != blob:
        raise ValueError(f'Unexpected Git object for {path}: {actual}')
    dest.write_bytes(data)


def horizontal_responses(path):
    import netCDF4
    with netCDF4.Dataset(path) as f:
        def array(name):
            return np.asarray(f.variables[name][:])
        positions = array('SourcePosition')
        if array('Data.SamplingRate').item() != FS or array('Data.Delay').any():
            raise ValueError('Expected 44.1 kHz responses with no external delay')
        ir = array('Data.IR')
    angles = np.arange(0, 360, 5)
    # SOFA azimuth increases left. The interface increases to the right.
    rows = [np.flatnonzero((abs((positions[:, 0]+angle+180)%360-180)<.001)
                           & (abs(positions[:, 1])<.001)).item() for angle in angles]
    table = ir[rows].astype('<f4')
    if table.shape != (72, 2, 512):
        raise ValueError('Expected horizontal MIT KEMAR normal-pinna responses')
    return table


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *map(str, args)], check=True)


def save_audio(out, work, name, x):
    pcm = np.rint(x * 32768)
    if not np.isfinite(pcm).all() or abs(pcm).max() >= 32768:
        raise ValueError(f'Invalid amplitude in {name}')
    pcm = pcm.astype(np.int16)
    wav = work / (name + '.wav')
    wavfile.write(wav, FS, pcm.T)
    ffmpeg('-i', wav, out / (name + '.flac'))
    return pcm.astype(np.float32) / 32768


def dry_speech(out, work):
    voices = []
    for name, voice, sentence in VOICES:
        wav = work / (name + '.wav')
        ffmpeg('-f', 'lavfi', '-i', f'flite=text={sentence}:voice={voice}', '-ar', FS, wav)
        _, pcm = wavfile.read(wav)
        x = pcm.astype(np.float32)/32768
        voices.append(x*.035/np.sqrt(np.mean(x*x)))
    length = ((max(map(len, voices)) + FS//2 + 31)//32)*32
    for i, (name, _, _) in enumerate(VOICES):
        x = np.zeros(length, dtype=np.float32)
        x[4096:4096+len(voices[i])] = voices[i]
        voices[i] = save_audio(out, work, name, x)
    return voices


def render(out, sofa, work):
    out.mkdir(parents=True, exist_ok=True)
    table = horizontal_responses(sofa)
    table.tofile(out / 'horizontal.f32')
    voices = dry_speech(out, work)
    module_path = work / 'tasnet.py'
    fetch(FINAL, 'aar_pilot/tasnet.py', '3e15024fb9227d636a81c872b101e20531a2da6e', module_path)
    spec = importlib.util.spec_from_file_location('aar_tasnet', module_path)
    architecture = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(architecture)
    torch.set_num_threads(2)
    for name, (rev, blob) in MODELS.items():
        pt = work / 'best.pt'
        fetch(rev, f'runs/diagnostic-013/trained/{name}/best.pt', blob, pt)
        with torch.serialization.safe_globals([torch.torch_version.TorchVersion]):
            pack = torch.load(pt, map_location='cpu', weights_only=True)
        conf, state = pack['config'], pack['model']
        net = architecture.build_model(conf['variant'], conf['size'], state.get('reference'),
                                       win=conf['win'], stride=conf['stride'])
        net.load_state_dict(state, strict=True)
        net.eval()
        for scene, angles in PRESETS.items():
            mix = sum(np.stack([fftconvolve(v, h)[:len(v)] for h in table[(az % 360)//5]])
                      for v, az in zip(voices, angles))
            with torch.inference_mode():
                # The browser adds total D once, so export the clock-aligned decoder output.
                estimate = net(torch.from_numpy(mix[None]))[0].numpy()
            if mix.shape != estimate.shape:
                raise ValueError('Decoder length mismatch')
            save_audio(out, work, scene+'-'+name, estimate)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path(__file__).resolve().parents[1] / 'assets')
    parser.add_argument('--sofa', type=Path, default=Path('/usr/share/libmysofa/MIT_KEMAR_normal_pinna.sofa'))
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        render(args.out, args.sofa, Path(directory))
