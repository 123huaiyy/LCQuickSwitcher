#!/usr/bin/env python3
"""Verify LCQuickSwitcher.dylib is a valid thin arm64 iOS-device MH_DYLIB with Apple-only dependencies."""
import json
import pathlib
import struct
import sys

p = pathlib.Path(sys.argv[1])
data = p.read_bytes()
magic, cpu, subtype, kind, ncmd, size, flags, reserved = struct.unpack_from("<8I", data)

assert magic == 0xFEEDFACF, f"Expected thin Mach-O 64-bit, got {hex(magic)}"
assert cpu == 0x0100000C and (subtype & 0xFFFFFF) == 0, f"Expected arm64 (not arm64e), got cpu={hex(cpu)} sub={hex(subtype)}"
assert kind == 6, f"Expected MH_DYLIB (6), got {kind}"

pos = 32
platform = None
has_sig = False
install_id = None
deps = []

for _ in range(ncmd):
    cmd, length = struct.unpack_from("<II", data, pos)
    assert length >= 8 and pos + length <= 32 + size
    if cmd == 0x32:  # LC_BUILD_VERSION
        platform = struct.unpack_from("<I", data, pos + 8)[0]
    elif cmd == 0x1D:  # LC_CODE_SIGNATURE
        off, cnt = struct.unpack_from("<II", data, pos + 8)
        has_sig = cnt > 0 and off + cnt <= len(data)
    elif cmd in (0xC, 0xD, 0x80000018, 0x8000001F, 0x80000023):
        off = struct.unpack_from("<I", data, pos + 8)[0]
        name = data[pos + off : pos + length].split(b"\0")[0].decode("utf-8")
        if cmd == 0xD:
            install_id = name
        else:
            deps.append(name)
    pos += length

assert platform == 2, f"Expected iOS device platform 2, got {platform}"
assert has_sig, "Missing embedded code signature"
assert install_id == "@rpath/LCQuickSwitcher.dylib", f"Unexpected install_name: {install_id}"
assert deps, "Expected dynamic library dependencies"
for d in deps:
    assert d.startswith(("/usr/lib/", "/System/Library/Frameworks/")), f"Non-system dependency found: {d}"
    assert "LiveContainerShared" not in d and "CydiaSubstrate" not in d, f"Forbidden dependency: {d}"

assert b"LCGuestFloatingSwitcherManager" in data, "Missing LCGuestFloatingSwitcherManager symbol"
assert b"LiveContainerShared" not in data, "Unexpected LiveContainerShared reference"

print(json.dumps({
    "status": "PASS",
    "file": p.name,
    "size_bytes": len(data),
    "architecture": "arm64",
    "platform": "iOS device (2)",
    "type": "MH_DYLIB",
    "install_name": install_id,
    "dependency_count": len(deps),
    "dependencies": deps,
}, indent=2))
