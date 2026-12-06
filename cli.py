import argparse
from pathlib import Path
from .checker import analyze

def main(argv=None):
    parser = argparse.ArgumentParser(description="Find a few explainable Python source patterns.")
    parser.add_argument("file", type=Path)
    args = parser.parse_args(argv)
    try:
        source = args.file.read_text(encoding="utf-8")
    except OSError as exc:
        parser.error(str(exc))
    findings = analyze(source)
    if not findings:
        print("PyTrace: no findings.")
        return 0
    for item in findings:
        print(f"{args.file}:{item.line}: {item.code} {item.message}")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
