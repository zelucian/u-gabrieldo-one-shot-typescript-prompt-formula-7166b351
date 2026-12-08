#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass.
Stdlib only, no network. Output: /output/entry.txt by default, or
$OUTPUT_DIR/entry.txt when OUTPUT_DIR is set (1-1000 UTF-8 chars).
"""

import os
from pathlib import Path

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] on [STACK] implementing "
    "[FEATURES]. One pass only: no clarifying questions, no partial delivery. "
    "Non-negotiable: tsconfig strict: true; no any, no "
    "@ts-ignore/@ts-expect-error, no as-casts, no non-null assertions - type "
    "every value or narrow it. Validate all external input at the boundary "
    "(zod); handle every error explicitly: no silent or empty catches, no "
    "TODO/FIXME, no stubs. Ask before adding any dependency. Self-review "
    "before the gate: re-read the full diff, trace every error path, and "
    "delete dead code. Tests: vitest - one test per public function and per "
    "error path, >=80% branch coverage. Ship gate, all must pass with zero "
    "warnings: npx tsc --noEmit; npm run lint; npm test; npm run build. "
    "Before calling it shipped: run the gate, exercise [ACCEPTANCE] "
    "end-to-end, fix every failure, re-run the full gate, and paste all four "
    "passing outputs as proof. Any failed gate = not shipped. Variant "
    "[QUICK]: same gate, coverage 50%."
)


def build_entry() -> str:
    """Return the entry text: the one-shot TypeScript prompt formula."""
    return FORMULA


def write_entry(text: str) -> Path:
    """Write text to $OUTPUT_DIR/entry.txt (default /output); return its path."""
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return out


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
