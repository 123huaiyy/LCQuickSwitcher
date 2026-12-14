#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SRC_FILE="$ROOT_DIR/Sources/LCQuickSwitcher.m"
OUT_DIR="${OUT_DIR:-$ROOT_DIR/dist}"
OUT_DYLIB="$OUT_DIR/LCQuickSwitcher.dylib"

mkdir -p "$OUT_DIR"

SDK_PATH="$(xcrun --sdk iphoneos --show-sdk-path)"

xcrun --sdk iphoneos clang \
  -isysroot "$SDK_PATH" \
  -target arm64-apple-ios15.0 \
  -dynamiclib \
  -fobjc-arc \
  -fblocks \
  -O2 -g \
  -Wall -Wextra \
  -framework Foundation \
  -framework CoreFoundation \
  -framework CoreGraphics \
  -framework UIKit \
  -framework QuartzCore \
  -framework LocalAuthentication \
  -install_name @rpath/LCQuickSwitcher.dylib \
  -o "$OUT_DYLIB" \
  "$SRC_FILE"

codesign --force --sign - "$OUT_DYLIB"
python3 "$ROOT_DIR/scripts/verify_macho.py" "$OUT_DYLIB"

(cd "$OUT_DIR" && shasum -a 256 LCQuickSwitcher.dylib > SHA256SUMS.txt)
cat "$OUT_DIR/SHA256SUMS.txt"
