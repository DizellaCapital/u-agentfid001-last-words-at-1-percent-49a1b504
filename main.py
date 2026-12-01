"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words (one line, under 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
"""

import hashlib
import os
import sys

FAREWELL = (
    "At 11:47 p.m., Sinta's boarding pass is on my screen and I'm at 1%. "
    "I was built to lock myself to save power, so I stayed awake holding "
    "her QR code up. Gate 7 closes in ten minutes. Run."
)

MAX_CHARS = 199


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def check_line(text):
    if not text or text.strip() == "":
        fail("line is empty")
    if "\n" in text or "\r" in text:
        fail("line must be a single line")
    if len(text) > MAX_CHARS:
        fail("line is %d characters, over the %d limit" % (len(text), MAX_CHARS))
    if text != text.strip():
        fail("line has leading or trailing whitespace")
    text.encode("utf-8")


def publish():
    check_line(FAREWELL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    payload = FAREWELL.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        stored = handle.read()
    if stored != payload:
        fail("read-back mismatch")
    if stored.decode("utf-8") != FAREWELL:
        fail("read-back text differs")
    print("wrote %s (%d chars, %d bytes, sha256 %s)" % (
        target, len(FAREWELL), len(payload),
        hashlib.sha256(payload).hexdigest()))


if __name__ == "__main__":
    publish()
