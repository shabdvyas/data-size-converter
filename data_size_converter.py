"""Data Size Converter - convert between bits, bytes, KB, MB, GB, TB and PB.
Usage:
    python3 data_size_converter.py --demo
    python3 data_size_converter.py 1024 B KB
    python3 data_size_converter.py 1.5 GB MB
    python3 data_size_converter.py          # interactive mode
"""
import sys

UNITS = ["B", "KB", "MB", "GB", "TB", "PB"]
BITS = {"bit": 1, "bits": 1, "b": 8, "byte": 8, "bytes": 8}

def to_bytes(value, unit):
    unit = unit.strip()
    if unit.lower() in BITS:
        return value * BITS[unit.lower()] / 8 if unit.lower() in ("bit", "bits") else value
    unit = unit.upper()
    if unit not in UNITS:
        raise ValueError(f"Unknown unit: {unit} (use B, KB, MB, GB, TB, PB, or bits)")
    return value * (1024 ** UNITS.index(unit))

def from_bytes(value_bytes, unit):
    unit = unit.strip()
    if unit.lower() in ("bit", "bits"):
        return value_bytes * 8
    unit = unit.upper()
    if unit not in UNITS:
        raise ValueError(f"Unknown unit: {unit} (use B, KB, MB, GB, TB, PB, or bits)")
    return value_bytes / (1024 ** UNITS.index(unit))

def convert(value, from_unit, to_unit):
    return from_bytes(to_bytes(value, from_unit), to_unit)

def human_readable(value_bytes):
    value = float(value_bytes)
    for unit in UNITS:
        if abs(value) < 1024 or unit == "PB":
            return f"{value:.2f} {unit}"
        value /= 1024
    return f"{value:.2f} PB"

def demo():
    print("Data Size Converter - demo")
    for v, f, t in [(1024, "B", "KB"), (1.5, "GB", "MB"), (8, "bits", "B"), (1048576, "B", "MB")]:
        print(f"  {v} {f} = {convert(v, f, t):.2f} {t}")
    print(f"  1536 bytes = {human_readable(1536)}")

def interactive():
    print("Data Size Converter (B / KB / MB / GB / TB / PB / bits). Type 'q' to quit.")
    while True:
        try:
            raw = input("\nEnter value and unit, e.g. '1024 B' (or q): ").strip()
            if raw.lower() in ("q", "quit", "exit"):
                break
            value_str, unit = raw.split()
            target = input("Convert to: ").strip()
            print(f"{value_str} {unit} = {convert(float(value_str), unit, target):.2f} {target}")
        except Exception as e:
            print(f"Error: {e}. Try e.g. '1024 B' then 'KB'.")
        except KeyboardInterrupt:
            break

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--demo" in argv:
        demo(); return 0
    if len(argv) == 3:
        try:
            print(f"{float(argv[0])} {argv[1]} = {convert(float(argv[0]), argv[1], argv[2]):.2f} {argv[2]}"); return 0
        except Exception as e:
            print(f"Error: {e}"); return 1
    if len(argv) == 1 and argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    interactive(); return 0

if __name__ == "__main__":
    raise SystemExit(main())
