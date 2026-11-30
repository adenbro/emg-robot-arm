# analysis

Python for EMG data. Setup once:

```
python3 -m venv .venv && source .venv/bin/activate
pip install -r analysis/requirements.txt
```

- `emg_starter.py`: downloads the UCI "sEMG for Basic Hand Movements" dataset (CC BY 4.0, ~27 MB) into `analysis/data/` (git-ignored) and plots raw, band-passed, rectified and envelope signals plus a power spectrum. Figures go to `analysis/figures/` (git-ignored). Read the docstring for the dataset's limitations.

Tested by Claude on synthetic data with the same file layout; the real download has not been run yet (the cloud sandbox couldn't reach UCI). First real run is yours: note anything that breaks in the lab notebook.
