#!/usr/bin/env bash
# Download the title fonts (SIL Open Font License) into fonts/: Marcellus for Latin, Noto Serif Myanmar for Burmese.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fonts
curl -fsSL -o fonts/Marcellus-Regular.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/marcellus/Marcellus-Regular.ttf
curl -fsSL -o fonts/NotoSerifMyanmar-Bold.ttf https://raw.githubusercontent.com/notofonts/notofonts.github.io/main/fonts/NotoSerifMyanmar/hinted/ttf/NotoSerifMyanmar-Bold.ttf
echo "fonts/ ready"
