"""Run an explicitly supplied local experiment without a shell."""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def run(config):
    command = config["command"]
    if not isinstance(command, list) or not command or not all(
        isinstance(arg, str) and arg for arg in command
    ):
        raise ValueError("command must be a nonempty list of strings")
    return subprocess.run(command, cwd=config.get("cwd"), check=False).returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("--execute", action="store_true",
                        help="Execute only a trusted configuration")
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    if not args.execute:
        print(json.dumps(config, indent=2))
        return 0
    return run(config)


if __name__ == "__main__":
    sys.exit(main())
