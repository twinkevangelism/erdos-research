"""Run finite score/rank tests, centre check and optional C++ replay."""
import argparse
import hashlib
import lzma
import os
from pathlib import Path
import subprocess
import tempfile

import residual
import star15


HERE = Path(__file__).resolve().parent
DIGEST = "a10aabbbfeaecf3687bd5ca73afb8163d6c63fd3988135fd931a7df1f06c22c3"


def build(name, directory):
    target = directory / (name + (".exe" if os.name == "nt" else ""))
    subprocess.run([os.environ.get("CXX", "g++"), "-std=c++20", "-O3",
                    "-march=native", str(HERE / (name + ".cpp")), "-o", str(target)],
                   check=True)
    return str(target)


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--quick", action="store_true", help="skip C++ replay")
    group.add_argument("--regenerate", action="store_true", help="also repeat search")
    args = parser.parse_args()
    residual.check_diagonal()
    residual.check_rank()
    star15.check()
    raw = lzma.decompress((HERE / "ap9.bin.xz").read_bytes())
    if len(raw) != 4086160 or hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError("unexpected proof data")
    print("Proof size and SHA-256 verified.", flush=True)
    if args.quick:
        return
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        trace = directory / "proof.bin"
        trace.write_bytes(raw)
        subprocess.run([build("ap9-replay", directory), "--nonstar", "--order15",
                        str(trace)], check=True)
        if args.regenerate:
            new = directory / "new.bin"
            subprocess.run([build("ap9", directory), "0", "6", "0", str(new),
                            "reverse"], check=True)
            if new.read_bytes() != raw:
                raise ValueError("regenerated certificate differs")
            print("Regeneration reproduced every byte.")


if __name__ == "__main__":
    main()
