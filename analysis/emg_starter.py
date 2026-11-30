"""
EMG starter: download a public surface-EMG dataset and plot raw, rectified and envelope.

Starting point drafted by Claude on 30 Nov 2026. Aden edits and owns it.

Dataset
-------
"sEMG for Basic Hand Movements" (Sapsanis, Tzes & Georgoulas, 2013), UCI ML Repository.
https://archive.ics.uci.edu/dataset/313/semg+for+basic+hand+movements
DOI 10.24432/C5TK53, licence CC BY 4.0. About 27 MB.

Why this one: it is 2 forearm channels (a flexor and an extensor), which is close to
the v1.0 sensor layout, it needs no registration, and the files are small.

Limitations, so you are not surprised:
- Sampled at 500 Hz, so nothing above 250 Hz (Nyquist) survives. Real sEMG has content
  up to about 450 Hz, which is why you will sample your own MyoWare raw output at 1 kHz+.
- The authors already band-pass filtered (15 Hz high-pass) and applied a 50 Hz notch,
  so you won't see much mains hum or drift here. Your own recordings will be messier.
- Each trial is one grasp held for 5 to 6 s; there is not a long rest period. The script
  stitches several trials together so you can see on/off structure.

Each .mat file holds 12 arrays named <grasp>_ch<1|2>, shape (trials, samples):
grasps = spher, tip, palm, lat, cyl, hook.

Usage
-----
    pip install numpy scipy matplotlib
    python analysis/emg_starter.py                     # downloads, plots cyl grasp
    python analysis/emg_starter.py --grasp hook --trials 4
    python analysis/emg_starter.py --file "Database 1/female_2.mat"

The `# %%` markers let you run it cell by cell in VS Code or Spyder like a notebook.
"""

# %% Imports and settings
import argparse
import sys
import urllib.request
import zipfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy import io, signal

DATA_URL = "https://archive.ics.uci.edu/static/public/313/semg+for+basic+hand+movements.zip"
FS = 500.0  # Hz, sampling rate stated by the dataset authors

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE / "data" / "uci_semg_basic_hand"
FIG_DIR = HERE / "figures"


# %% Download and unpack
def download_dataset(data_dir: Path = DATA_DIR) -> Path:
    """Download and unzip the dataset once. Handles the zip-inside-a-zip layout UCI sometimes uses."""
    data_dir.mkdir(parents=True, exist_ok=True)
    if list(data_dir.rglob("*.mat")):
        return data_dir

    zip_path = data_dir / "dataset.zip"
    if not zip_path.exists():
        print(f"Downloading {DATA_URL} ...")
        try:
            urllib.request.urlretrieve(DATA_URL, zip_path)
        except Exception as exc:  # network blocked, URL moved, etc.
            sys.exit(
                f"Download failed ({exc}).\n"
                f"Download it by hand from {DATA_URL}\n"
                f"and save it as {zip_path}, then run this again."
            )

    def extract(zp: Path, dest: Path) -> None:
        with zipfile.ZipFile(zp) as z:
            for name in z.namelist():
                # Guard against paths escaping the folder (zip slip)
                target = (dest / name).resolve()
                if not str(target).startswith(str(dest.resolve())):
                    raise RuntimeError(f"Unsafe path in zip: {name}")
            z.extractall(dest)
        for inner in list(dest.rglob("*.zip")):
            if inner != zp and inner != zip_path:
                extract(inner, inner.parent)
                inner.unlink()

    extract(zip_path, data_dir)
    mats = sorted(data_dir.rglob("*.mat"))
    print(f"Found {len(mats)} .mat files:")
    for m in mats:
        print("  ", m.relative_to(data_dir))
    return data_dir


# %% Signal processing (this is the chain your firmware will copy later)
def bandpass(x: np.ndarray, fs: float, lo: float = 20.0, hi: float = 240.0, order: int = 4) -> np.ndarray:
    """Remove drift / movement artefact (<20 Hz) and high-frequency noise.
    hi is capped below Nyquist (fs/2 = 250 Hz for this dataset); use 450 Hz at 1 kHz+."""
    hi = min(hi, 0.95 * fs / 2)
    sos = signal.butter(order, [lo, hi], btype="bandpass", fs=fs, output="sos")
    return signal.sosfiltfilt(sos, x)


def rectify(x: np.ndarray) -> np.ndarray:
    """Full-wave rectification: flip the negative half up."""
    return np.abs(x)


def envelope_lowpass(x_rect: np.ndarray, fs: float, fc: float = 5.0, order: int = 2) -> np.ndarray:
    """Linear envelope: low-pass the rectified signal at a few Hz.
    Uses zero-phase filtfilt here for a clean offline plot. NOTE: firmware must use a
    causal filter (sosfilt / a one-pole IIR), which adds lag; that lag counts toward R-02."""
    sos = signal.butter(order, fc, btype="lowpass", fs=fs, output="sos")
    return signal.sosfiltfilt(sos, x_rect)


def envelope_causal(x_rect: np.ndarray, fs: float, fc: float = 5.0, order: int = 2) -> np.ndarray:
    """Same filter run causally, i.e. what a microcontroller would actually produce."""
    sos = signal.butter(order, fc, btype="lowpass", fs=fs, output="sos")
    return signal.sosfilt(sos, x_rect)


def moving_rms(x: np.ndarray, fs: float, window_s: float = 0.1) -> np.ndarray:
    """RMS over a sliding window, the other common 'effort' measure."""
    n = max(1, int(window_s * fs))
    return np.sqrt(np.convolve(x**2, np.ones(n) / n, mode="same"))


# %% Load one file
def load_grasp(mat_path: Path, grasp: str, n_trials: int):
    mat = io.loadmat(mat_path)
    keys = [k for k in mat if not k.startswith("__")]
    try:
        ch1 = np.asarray(mat[f"{grasp}_ch1"], dtype=float)
        ch2 = np.asarray(mat[f"{grasp}_ch2"], dtype=float)
    except KeyError:
        sys.exit(f"No '{grasp}_ch1/2' in {mat_path.name}. Variables available: {keys}")
    n = min(n_trials, ch1.shape[0])
    # Stitch trials end-to-end so several contractions appear on one time axis
    return ch1[:n].ravel(), ch2[:n].ravel(), n, ch1.shape[1]


# %% Main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", help="path to a .mat file relative to the dataset folder (default: first Database 1 file)")
    ap.add_argument("--grasp", default="cyl", choices=["spher", "tip", "palm", "lat", "cyl", "hook"])
    ap.add_argument("--trials", type=int, default=3, help="number of trials to stitch together")
    ap.add_argument("--no-show", action="store_true", help="save the figure without opening a window")
    args = ap.parse_args()

    data_dir = download_dataset()
    if args.file:
        mat_path = data_dir / args.file
        if not mat_path.exists():
            matches = list(data_dir.rglob(Path(args.file).name))
            if not matches:
                sys.exit(f"{args.file} not found under {data_dir}")
            mat_path = matches[0]
    else:
        mats = sorted(data_dir.rglob("*.mat"))
        db1 = [m for m in mats if "1" in m.parent.name] or mats
        mat_path = db1[0]

    ch1, ch2, n, samples_per_trial = load_grasp(mat_path, args.grasp, args.trials)
    t = np.arange(ch1.size) / FS
    print(f"{mat_path.name}: grasp={args.grasp}, {n} trials x {samples_per_trial} samples "
          f"({samples_per_trial / FS:.1f} s each) at {FS:.0f} Hz")

    fig, axes = plt.subplots(4, 2, figsize=(13, 10), sharex="col")
    for col, (name, raw) in enumerate([("Channel 1", ch1), ("Channel 2", ch2)]):
        filt = bandpass(raw, FS)
        rect = rectify(filt)
        env = envelope_lowpass(rect, FS)
        env_c = envelope_causal(rect, FS)
        rms = moving_rms(filt, FS)

        axes[0, col].plot(t, raw, lw=0.5)
        axes[0, col].set_title(f"{name}: raw (as supplied)")
        axes[1, col].plot(t, filt, lw=0.5)
        axes[1, col].set_title("Band-pass 20 to 240 Hz")
        axes[2, col].plot(t, rect, lw=0.5)
        axes[2, col].set_title("Rectified")
        axes[3, col].plot(t, env, label="envelope, zero-phase (offline)")
        axes[3, col].plot(t, env_c, label="envelope, causal (what firmware sees)", alpha=0.8)
        axes[3, col].plot(t, rms, label="100 ms moving RMS", alpha=0.6, lw=0.8)
        axes[3, col].set_title("Envelope (5 Hz low-pass)")
        axes[3, col].set_xlabel("time (s)")
        axes[3, col].legend(fontsize=7, loc="upper right")
        for k in range(1, n):  # mark trial boundaries
            for r in range(4):
                axes[r, col].axvline(k * samples_per_trial / FS, color="grey", ls=":", lw=0.8)
        for r in range(4):
            axes[r, col].set_ylabel("V")

    fig.suptitle(f"UCI sEMG basic hand movements: {mat_path.name}, grasp '{args.grasp}', "
                 f"{n} trials stitched (dotted lines = trial boundaries)")
    fig.tight_layout()

    # Power spectrum: practice for T-02 (mains noise). Expect little at 50 Hz here (notched).
    fig2, ax = plt.subplots(figsize=(8, 4))
    for name, raw in [("Channel 1", ch1), ("Channel 2", ch2)]:
        f, pxx = signal.welch(raw, FS, nperseg=1024)
        ax.semilogy(f, pxx, label=name)
    ax.axvline(50, color="r", ls="--", lw=0.8, label="50 Hz mains")
    ax.set_xlabel("frequency (Hz)")
    ax.set_ylabel("PSD (V²/Hz)")
    ax.set_title("Power spectrum of the raw signal")
    ax.legend()
    fig2.tight_layout()

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    stem = f"{mat_path.stem}_{args.grasp}"
    fig.savefig(FIG_DIR / f"{stem}_signal_chain.png", dpi=150)
    fig2.savefig(FIG_DIR / f"{stem}_spectrum.png", dpi=150)
    print(f"Saved figures to {FIG_DIR}")
    if not args.no_show:
        plt.show()


if __name__ == "__main__":
    main()

# %% Things to try next (write what you find in the lab notebook)
# 1. Change the envelope cutoff (2, 5, 10 Hz). Smoother vs. faster: which would you pick for R-02 (<250 ms)?
# 2. Measure the lag between the zero-phase and causal envelopes at contraction onset. That lag is
#    part of your latency budget.
# 3. Compute a max-to-rest ratio like T-01. What would "rest" even mean in this dataset?
# 4. Compare grasps on ch1 vs ch2. Which grasp would make a good co-contraction "mode switch"?
