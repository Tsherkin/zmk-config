#!/usr/bin/env bash
set -euo pipefail
SRC_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ZMK_APP="$HOME/zmk/app"
CONF="$HOME/myboard/config/corne.conf"
CMK="$ZMK_APP/CMakeLists.txt"
DEST="$HOME/myboard/animations"

[[ -f "$CMK" && -f "$CONF" ]] || { echo "Missing ~/zmk/app/CMakeLists.txt or ~/myboard/config/corne.conf"; exit 1; }
mkdir -p "$DEST"
cp "$SRC_DIR/corne_oled.c" "$DEST/corne_oled.c"
[[ -e "$CONF.pre-corne-oled-v1" ]] || cp "$CONF" "$CONF.pre-corne-oled-v1"
[[ -e "$CMK.pre-corne-oled-v1" ]] || cp "$CMK" "$CMK.pre-corne-oled-v1"

python3 - "$CONF" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1]); s=path.read_text()
settings = {
    'CONFIG_ZMK_DISPLAY': 'y',
    'CONFIG_ZMK_DISPLAY_STATUS_SCREEN_CUSTOM': 'y',
    'CONFIG_LV_USE_LABEL': 'y',
    'CONFIG_LV_FONT_UNSCII_8': 'y',
    'CONFIG_LV_Z_MEM_POOL_SIZE': '8192',
    'CONFIG_LV_Z_VDB_SIZE': '32',
}
# Remove existing active definitions that could conflict with the custom display.
remove = set(settings) | {'CONFIG_ZMK_DISPLAY_STATUS_SCREEN_BUILT_IN'}
lines = [line for line in s.splitlines() if line != '# Corne OLED animations - v1 (local ZMK build)' and not any(line.lstrip().startswith(key+'=') for key in remove)]
lines.extend(['', '# Corne OLED animations - v1 (local ZMK build)'])
lines.extend(f'{k}={v}' for k,v in settings.items())
path.write_text('\n'.join(lines) + '\n')
PY

if ! grep -Fq '# BEGIN CORNE OLED V1' "$CMK"; then
  cat >> "$CMK" <<EOC

# BEGIN CORNE OLED V1
target_sources_ifdef(CONFIG_ZMK_DISPLAY_STATUS_SCREEN_CUSTOM app PRIVATE "$DEST/corne_oled.c")
# END CORNE OLED V1
EOC
fi

echo "Installed. Saved one-time backups:"
echo "  $CONF.pre-corne-oled-v1"
echo "  $CMK.pre-corne-oled-v1"
echo "See README.md for build command. Existing keymap/RGB config untouched."
