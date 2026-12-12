"""Verify C++-emitted families using checker.py's all-pairs set implementation."""
import sys
from pathlib import Path
from checker import verify_witness

def main(path):
    lines = Path(path).read_text(encoding="ascii").splitlines()
    witnesses = [list(map(int, x.split()[1:])) for x in lines if x.startswith("witness ")]
    if len(witnesses) != 5:
        raise ValueError(f"expected five witnesses, got {len(witnesses)}")
    for n, (k, masks) in enumerate(zip((39,48,58,69,82), witnesses), 9):
        obj = {"n": n, "size": k, "masks": masks}
        print(verify_witness(obj, n, k))

if __name__ == "__main__":
    main(sys.argv[1])
