"""Folders of the results. OUT: the version of 30 December 2026 (brief B-007: true average in the protection, main short circuit at bus 26).
OLD: the first version of 29 December (brief B-006). It is closed; nothing is written there any more."""
from pathlib import Path
HERE = Path(__file__).resolve().parent; OUT, OLD = HERE / 'results_B007', HERE / 'results'; OUT.mkdir(exist_ok=True)
