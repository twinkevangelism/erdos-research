"""Run with python3 problem963/test_worker_status.py. Use --full for real searches."""

import argparse
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
RESULTS = ("excluded", "reference_mismatch", "interrupted", "witness")

# Inject failures only in temporary test sources. Keep the actual driver,
# thread joins, result checks and output intact. Expired deadlines enter the
# real search. All other worker inputs here are synthetic, including witnesses.
PARITY = {
    "return visit(available, 0);": """
        if ((fault == "odd-timeout" && forbidden_ == 6 && target_ == 14)
            || (fault == "even-timeout" && forbidden_ == 5 && target_ == 15)
            || ((fault == "mixed-timeout" || fault == "both") && target_ == 12)) {
            deadline_ = Clock::time_point::min();
            return visit(available, 0);
        }
        if (accept_) {
            const int i = target_ - 11;
            nodes = std::array{87646, 33404, 14541}[i];
            const int count = std::array{2264, 56, 2}[i];
            for (int j = 0; j < count - (fault == "candidates" && i == 0); ++j) {
                accept_(0);
            }
            if ((fault == "witness" || fault == "both") && i == 2) witness = interval(25);
            if (fault == "mixed-nodes" && i == 1) ++nodes;
        } else if (forbidden_ == 5) {
            nodes = target_ == 15 ? 3395 : 6536;
            if (fault == "bound-nodes") ++nodes;
        } else {
            nodes = std::array{4140, 9305, 21975, 55104, 136037}[18 - target_];
            if (target_ == 14 && fault != "control") {
                witness = (available & interval(23)) | point(27) | point(29);
            }
        }
        return true;
    """,
    "return extend_evens(even_set, 25 - even_count);": "return Mask{0};",
}
AUDIT = {
    "enumerate(~Mask{0}, 0, target);": """
        if (odd_) return fault == "odd-count";
        const int i = 14 - target;
        pairs_allow = std::array{0, 1, 21, 145}[i] + (fault == "pairs" && i == 2);
        witnesses = (fault == "witness" || fault == "both") && i == 1;
        found_ = std::array{0, 2, 56, 2264}[i]
            + ((fault == "even-count" || fault == "both") && i == 0)
            + (fault == "mixed-count" && i == 3);
    """
}


def build(directory, name, replacements=None):
    source = HERE / f"{name}.cpp"
    binary = directory / name
    if replacements:
        text = "#include <string_view>\nstd::string_view fault;\n" + source.read_text()
        main = "int main(int, char** argv) { fault = argv[1];"
        for before, after in {"int main() {": main, **replacements}.items():
            if text.count(before) != 1:
                raise RuntimeError(f"Update test fixture for {name}: {before}")
            text = text.replace(before, after)
        source = directory / source.name
        source.write_text(text)
    subprocess.run(["g++", "-std=c++20", "-O3", "-march=native", "-DNDEBUG",
                    "-pthread", source, "-o", binary], check=True)
    return binary


def check(binary, expected, fault=None):
    args = [binary, fault] if fault else [binary]
    run = subprocess.run(args, text=True, capture_output=True, timeout=30 if fault else 480)
    lines = run.stdout.splitlines()
    final = f"final target=25 result={RESULTS[expected]}"
    if run.returncode != expected or not lines or lines[-1] != final:
        raise RuntimeError(f"{args} expected exit {expected}, saw {run.returncode}\n"
                           f"{run.stdout}{run.stderr}")
    if not fault:
        archive = HERE / ("parity-tight.log" if binary.name == "parity" else "audit.log")
        if sorted(lines[:-1]) != sorted(archive.read_text().splitlines()):
            raise RuntimeError(f"{binary.name} disagrees with {archive.name}\n{run.stdout}")
    print(binary.name, fault or "real search, archive matched", f"exit={run.returncode}", final)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="also reproduce both archived logs")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        parity = build(directory, "parity", PARITY)
        audit = build(directory, "audit", AUDIT)
        for binary in (parity, audit):
            check(binary, 0, "normal")
            check(binary, 3, "witness")
            check(binary, 3, "both")  # Witness takes precedence over another failure.
        for fault in ("bound-nodes", "control", "mixed-nodes", "candidates"):
            check(parity, 1, fault)
        for fault in ("even-timeout", "odd-timeout", "mixed-timeout"):
            check(parity, 2, fault)
        for fault in ("even-count", "odd-count", "pairs", "mixed-count"):
            check(audit, 1, fault)
        if args.full:
            for name in ("parity", "audit"):
                check(build(directory, name), 0)


if __name__ == "__main__":
    main()
