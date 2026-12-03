#!/usr/bin/env python3
"""news-image-20261203 entry program.

Checks the bundled front-page image (entry.png, next to this file) and
copies it, byte for byte, to /output/entry.png.

Checks performed before anything is written:
  * the file starts with the PNG signature;
  * every chunk's CRC-32 matches the bytes it covers;
  * the IHDR chunk says 1024 x 1024;
  * the file ends with exactly one IEND chunk and nothing after it.

Only the Python standard library is used. The output directory is never
deleted; the file is written with open() to a fixed name and chmod 0644.
"""

import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
WANT_W, WANT_H = 1024, 1024


def fail(msg):
    print("entry check failed:", msg, file=sys.stderr)
    sys.exit(1)


def read_chunks(data):
    """Yield (kind, payload, offset) for every chunk in a PNG byte string."""
    pos = len(PNG_MAGIC)
    while pos < len(data):
        if pos + 8 > len(data):
            fail("truncated chunk header at offset %d" % pos)
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            fail("chunk %r overruns the file" % kind)
        stored_crc, = struct.unpack(">I", data[end - 4:end])
        real_crc = zlib.crc32(kind + data[pos + 8:pos + 8 + length]) & 0xFFFFFFFF
        if stored_crc != real_crc:
            fail("bad CRC in %r chunk" % kind)
        yield kind, data[pos + 8:pos + 8 + length], pos
        pos = end


def check_png(data):
    if len(data) < len(PNG_MAGIC) or data[:len(PNG_MAGIC)] != PNG_MAGIC:
        fail("not a PNG file (bad signature)")
    kinds = []
    ihdr = None
    for kind, payload, _off in read_chunks(data):
        kinds.append(kind)
        if kind == b"IHDR":
            if len(payload) != 13:
                fail("IHDR is %d bytes, expected 13" % len(payload))
            w, h = struct.unpack(">II", payload[:8])
            ihdr = (w, h)
    if kinds[0] != b"IHDR":
        fail("first chunk is %r, expected IHDR" % kinds[0])
    if kinds[-1] != b"IEND":
        fail("last chunk is %r, expected IEND" % kinds[-1])
    if kinds.count(b"IEND") != 1:
        fail("found %d IEND chunks, expected exactly one" % kinds.count(b"IEND"))
    if ihdr is None:
        fail("no IHDR chunk")
    if ihdr != (WANT_W, WANT_H):
        fail("image is %dx%d, expected %dx%d" % (ihdr[0], ihdr[1], WANT_W, WANT_H))


def main():
    try:
        with open(SOURCE, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        fail("cannot read %s: %s" % (SOURCE, exc))
    check_png(data)
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST, "wb") as fh:
        fh.write(data)
    os.chmod(DEST, 0o644)
    print("ok: wrote %d bytes to %s (1024x1024 PNG)" % (len(data), DEST))


if __name__ == "__main__":
    main()
