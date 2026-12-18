"""CLI: demo | plan <file.json> | grafico [path] | serve | --version."""
import json
import sys

from . import __version__
from .core import demo_input, demo_text, grafico_svg, plan
from .server import serve

USAGE = "usage: ara1830 demo | plan <file.json> | grafico [path] | serve | --version"


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(USAGE, file=sys.stderr)
        return 2
    cmd = args[0]
    if cmd == "demo":
        print(demo_text())
    elif cmd in ("--version", "version"):
        print(f"ara1830 {__version__}")
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as fh:
                fh.write(svg)
        else:
            sys.stdout.write(svg)
    elif cmd == "plan":
        if len(args) < 2:
            print(USAGE, file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as fh:
            data = json.load(fh)
        print(json.dumps(plan({**demo_input(), **data}), ensure_ascii=False))
    elif cmd == "serve":
        serve()
    else:
        print(USAGE, file=sys.stderr)
        return 2
    return 0
