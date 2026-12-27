#!/usr/bin/env bash
# Download the handwriting fonts (SIL Open Font License) into fonts/: Kalam Bold for Latin, Padauk Bold for Burmese.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fonts
G=https://raw.githubusercontent.com/google/fonts/main/ofl
curl -fsSL -o fonts/Kalam-Bold.ttf  "$G/kalam/Kalam-Bold.ttf"
curl -fsSL -o fonts/Padauk-Bold.ttf "$G/padauk/Padauk-Bold.ttf"
echo "fonts/ ready"
