"""CLI: demo | plan <file.json> | grafico [out.svg] | serve | --version."""
import json, sys
from . import __version__
from .core import plan, demo
from .grafico import grafico_svg
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help"):
        print("usage: ara1950 demo | plan <file.json> | grafico [out.svg] | serve | --version")
        return 0
    cmd = args[0]
    if cmd == "--version":
        print(f"ara1950 {__version__}")
    elif cmd == "demo":
        print(json.dumps(demo(), indent=2, ensure_ascii=False))
    elif cmd == "plan":
        if len(args) < 2:
            print("usage: ara1950 plan <file.json>", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as f:
            data = json.load(f)
        try:
            print(json.dumps(plan(data), indent=2, ensure_ascii=False))
        except ValueError as e:
            print(json.dumps({"error": str(e)}))
            return 1
    elif cmd == "grafico":
        out = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(grafico_svg())
        print(out)
    elif cmd == "serve":
        serve()
    else:
        print(f"unknown command: {cmd}", file=sys.stderr)
        return 2
    return 0
