"""Run an explicitly supplied local experiment without a shell."""
import argparse
import json
import subprocess
import shlex
import re
import sys
from pathlib import Path


def run(config):
    command = config["command"]
    if not isinstance(command, list) or not command or not all(
        isinstance(arg, str) and arg for arg in command
    ):
        raise ValueError("command must be a nonempty list of strings")
    host = config.get("host")
    cwd = config.get("cwd")
    if host is not None:
        if not isinstance(host, str) or not re.fullmatch(
            r"[A-Za-z0-9_][A-Za-z0-9_.@-]*", host
        ):
            raise ValueError("Invalid SSH destination")
        remote = shlex.join(command)
        if cwd is not None:
            remote = "cd -- " + shlex.quote(cwd) + " && " + remote
        command = ["ssh", "-o", "BatchMode=yes", "--", host, remote]
        cwd = None
    return subprocess.run(command, cwd=cwd, check=False).returncode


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
