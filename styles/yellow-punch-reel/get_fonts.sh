#!/usr/bin/env bash
# Download the caption fonts (SIL Open Font License) into fonts/ next to this script:
#   Poppins Black / ExtraBold  for the English keywords
#   Noto Sans Myanmar          for Burmese pills and lead-ins
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fonts
G=https://raw.githubusercontent.com/google/fonts/main/ofl/poppins
N=https://raw.githubusercontent.com/notofonts/notofonts.github.io/main/fonts/NotoSansMyanmar/hinted/ttf
curl -fsSL -o fonts/Poppins-Black.ttf     "$G/Poppins-Black.ttf"
curl -fsSL -o fonts/Poppins-ExtraBold.ttf "$G/Poppins-ExtraBold.ttf"
curl -fsSL -o fonts/NotoSansMyanmar-Bold.ttf    "$N/NotoSansMyanmar-Bold.ttf"
curl -fsSL -o fonts/NotoSansMyanmar-Regular.ttf "$N/NotoSansMyanmar-Regular.ttf"
echo "fonts/ ready"
