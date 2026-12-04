#!/usr/bin/env bash

set -euo pipefail

VERSION="${1#v}"            # accept "v1.0" or "1.0"
BINARY="$2"
OUT_DIR="${3:-.}"
PKG="chatbot"
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(mktemp -d)"
trap 'rm -rf "$ROOT"' EXIT
chmod 755 "$ROOT"


install -Dm755 "$BINARY" "$ROOT/usr/bin/$PKG"


install -Dm644 "$HERE/$PKG.desktop" "$ROOT/usr/share/applications/$PKG.desktop"


mkdir -p "$ROOT/DEBIAN"
cat > "$ROOT/DEBIAN/control" <<EOF
Package: $PKG
Version: $VERSION
Section: utils
Priority: optional
Architecture: amd64
Maintainer: Gemmiee <https://github.com/Gemmiee>
Homepage: https://github.com/Gemmiee/claude-chatbot
Description: A chatbot UI that uses your Claude API key to chat with Claude.
EOF

mkdir -p "$OUT_DIR"
dpkg-deb --build --root-owner-group "$ROOT" "$OUT_DIR/${PKG}_${VERSION}_amd64.deb"
