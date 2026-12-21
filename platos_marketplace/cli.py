"""Zero-dependency CLI & localhost demo server for Atlas3DSS/platos-marketplace."""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import pathlib
import sys
from typing import Any

from .primitives import GUARDRAILS, TLPQ_DIALS, compare_flat_vs_quotient_tokens, fuzz_horizon_depth


def repo_root() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parent.parent


def cmd_serve(args: argparse.Namespace) -> int:
    docs_dir = repo_root() / "docs"
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(docs_dir))
    srv = http.server.ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Plato's Marketplace LIVE at http://{args.host}:{args.port}/ (serving {docs_dir})", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0


def cmd_audit(args: argparse.Namespace) -> int:
    root = repo_root()
    data_p = root / "docs" / "marketplace_data.json"
    data = json.loads(data_p.read_text(encoding="utf-8"))
    missing_audio = []
    for clip in data.get("audio_clips", []):
        ap = root / "docs" / clip["audio_relpath"]
        if not ap.exists() or ap.stat().st_size == 0:
            missing_audio.append(clip["audio_relpath"])
    out: dict[str, Any] = {
        "contract": data.get("contract"),
        "n_stories": len(data.get("stories", [])),
        "n_voices": len(data.get("voices", [])),
        "n_blends": len(data.get("blends", [])),
        "n_audio_clips": len(data.get("audio_clips", [])),
        "missing_audio": missing_audio,
        "guardrails": len(GUARDRAILS),
        "certifies_zero_unknowns": False,
        "ok": len(missing_audio) == 0 and len(data.get("voices", [])) >= 8,
    }
    print(json.dumps(out, indent=2))
    return 0 if out["ok"] else 2


def cmd_fuzz(args: argparse.Namespace) -> int:
    print(json.dumps(fuzz_horizon_depth(args.samples, args.leaf_floor), indent=2))
    return 0


def cmd_tokenize(args: argparse.Namespace) -> int:
    print(json.dumps(compare_flat_vs_quotient_tokens(args.text), indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="platos-marketplace", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_srv = sub.add_parser("serve", help="Serve the interactive UI/UX Marketplace on localhost")
    p_srv.add_argument("--host", default="127.0.0.1")
    p_srv.add_argument("--port", type=int, default=8798)
    p_srv.set_defaults(func=cmd_serve)

    p_aud = sub.add_parser("audit", help="Verify marketplace_data.json and all real MP3 audio clips")
    p_aud.set_defaults(func=cmd_audit)

    p_fz = sub.add_parser("fuzz", help="Compute dataset fuzz horizon d <= log2(N / leaf_floor)")
    p_fz.add_argument("--samples", type=int, required=True)
    p_fz.add_argument("--leaf-floor", type=float, default=12.5)
    p_fz.set_defaults(func=cmd_fuzz)

    p_tk = sub.add_parser("tokenize", help="Compare Flat vs Quotient tokenization on any text")
    p_tk.add_argument("--text", type=str, required=True)
    p_tk.set_defaults(func=cmd_tokenize)

    p_d = sub.add_parser("dials", help="Print measured TLPQ quality dials and product guardrails")
    p_d.set_defaults(func=lambda _a: (print(json.dumps({"tlpq_dials": TLPQ_DIALS, "guardrails": GUARDRAILS}, indent=2)), 0)[1])

    ns = ap.parse_args(argv)
    return int(ns.func(ns))


if __name__ == "__main__":
    raise SystemExit(main())
