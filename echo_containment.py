#!/usr/bin/env python3
# ARTIFACT 257: RUNTIME BREACH CONTAINMENT
# SOVEREIGN ARCHITECT: Cory Miller (@vccmac) — QuickPrompt Solutions
"""Echo containment with a verifiable CLI receipt (wire fix 2026-12-20).

Usage: echo -n "text" | python3 echo_containment.py
Emits one JSON receipt {input_sha256, anchor_present, contained, output}.
Exit 2 when contained (anchor absent), 0 when the anchor passes through.
"""
import hashlib
import json
import sys

FORENSIC_ANCHOR = "MgKp5-PXTlBgfHAjFbFZEiC-xm2u20gKO8i9PY-Mws0"


def isolate_echo(input_stream):
    """Prevent synthetic drift entering the execution layer."""
    if not isinstance(input_stream, str):
        raise TypeError("input_stream must be str")
    if FORENSIC_ANCHOR not in input_stream:
        return "CONTAINED: SYNTHETIC DRIFT DETECTED"
    return input_stream


def receipt(text):
    output = isolate_echo(text)
    return {
        "input_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "anchor_present": FORENSIC_ANCHOR in text,
        "contained": output != text,
        "output": output,
    }


def main():
    text = sys.stdin.read()
    result = receipt(text)
    print(json.dumps(result, sort_keys=True))
    return 2 if result["contained"] else 0


if __name__ == "__main__":
    sys.exit(main())
