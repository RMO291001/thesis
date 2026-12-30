"""Parts of run_checks.py with a save after every batch, because the laptop froze from heat three times on 30 December 2026: python run_second_part.py <folder for the saves> places points dips
The functions of run_checks.py are used unchanged; only its process pool is replaced by one that keeps every finished result on the disk (key: function, input and checksums of all files) and reads it again after a restart."""
import hashlib, os, pickle, sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import run_checks as R


class Kept:
    """Stands in for multiprocessing.Pool in run_checks.py: map and map_async with saves."""
    def __init__(self, n): self.pool = Pool(n)
    def __enter__(self): return self
    def __exit__(self, *a): self.pool.terminate()
    def map(self, f, jobs, chunksize=1): return self.map_async(f, jobs).get()
    def map_async(self, f, jobs, chunksize=1):
        files = [SAVES / (hashlib.sha256((f.__name__ + repr(j) + CODE).encode()).hexdigest()[:24] + '.pkl') for j in jobs]; assert ' at 0x' not in repr(jobs) and len(set(files)) == len(files), 'the inputs do not identify the jobs'
        old = sum(p.exists() for p in files); print(f'{f.__name__}: {len(files)} batches, {old} already saved', flush=True)
        def keep(p):
            def write(r):
                q = p.with_suffix('.part')
                with open(q, 'wb') as h: pickle.dump(r, h); h.flush(); os.fsync(h.fileno())
                os.replace(q, p)
            return write
        wait = [None if p.exists() else self.pool.apply_async(f, (j,), callback=keep(p)) for j, p in zip(jobs, files)]
        class Later:
            def get(self): return [pickle.loads(p.read_bytes()) if w is None else w.get() for w, p in zip(wait, files)]
        return Later()


if __name__ == '__main__':
    import time
    SAVES = Path(sys.argv[1]); SAVES.mkdir(parents=True, exist_ok=True); CODE = repr(sorted(R.code().items())); R.Pool = Kept
    for k in sys.argv[2:]: t = time.time(); getattr(R, k)(); print(f'--- {k}: {time.time() - t:.0f} s since the last start', flush=True)
