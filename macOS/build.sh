#!/bin/bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
app="${1:-$src/../build/硬件实验室.app}"
if [[ -e "$app" || -L "$app" || "$app" != *.app ]]; then
    printf '请选择尚不存在的 .app 输出路径：%s\n' "$app" >&2
    exit 1
fi
plutil -lint "$src/Info.plist"
mkdir -p "$app/Contents/MacOS" "$app/Contents/Resources"
cp "$src/Info.plist" "$app/Contents/Info.plist"
cp "$src/HardwareLab.icns" "$app/Contents/Resources/HardwareLab.icns"
cp "$src/../硬件实验室.html" "$app/Contents/Resources/Lab.html"
xcrun swiftc -O -target arm64-apple-macosx13.0 "$src/main.swift" -o "$app/Contents/MacOS/HardwareLab"
codesign --sign - --timestamp=none "$app"
codesign --verify --deep --strict --verbose=2 "$app"
