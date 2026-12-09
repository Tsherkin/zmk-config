#!/usr/bin/env bash
set -euo pipefail
ZMK="$HOME/zmk/app"
CONF="$HOME/myboard/config/corne.conf"
CMAKE="$ZMK/src/display/CMakeLists.txt"
DEST="$ZMK/src/display"
SELF="$(cd "$(dirname "$0")" && pwd)"
if [[ ! -f "$CMAKE" || ! -f "$CONF" ]]; then
  echo 'Expected ~/zmk/app and ~/myboard/config/corne.conf. Check paths.' >&2
  exit 1
fi
if [[ -f "$DEST/yoko_screen.c" ]]; then
  echo 'Yoko already installed. Back up/remove existing files before reinstalling.' >&2
  exit 1
fi
cp "$CONF" "$CONF.before-yoko"
cp "$CMAKE" "$CMAKE.before-yoko"
cp "$SELF/yoko_screen.c" "$DEST/yoko_screen.c"
cp "$SELF/yoko_frames.h" "$DEST/yoko_frames.h"
# Switch from built-in to custom status screen; do not alter other RGB settings.
python - "$CONF" "$CMAKE" <<'PYCODE'
from pathlib import Path
import sys
conf, cmake = map(Path, sys.argv[1:])
s = conf.read_text()
updates = {
 'CONFIG_ZMK_DISPLAY': 'y',
 'CONFIG_ZMK_DISPLAY_STATUS_SCREEN_CUSTOM': 'y',
 'CONFIG_LV_USE_IMG': 'y',
 'CONFIG_LV_Z_MEM_POOL_SIZE': '8192'
}
# avoid duplicate lines; preserve any unrelated config and RGB settings
lines=[x for x in s.splitlines() if not x.lstrip().startswith('CONFIG_ZMK_DISPLAY_STATUS_SCREEN_BUILT_IN=') and not any(x.lstrip().startswith(k+'=') for k in updates)]
lines += [f'{key}={val}' for key,val in updates.items()]
conf.write_text('\n'.join(lines)+'\n')
s=cmake.read_text()
line='target_sources_ifdef(CONFIG_ZMK_DISPLAY_STATUS_SCREEN_CUSTOM app PRIVATE yoko_screen.c)'
if line not in s:cmake.write_text(s+'\n'+line+'\n')
PYCODE
echo 'Installed Yoko full-screen animation. Rebuild ZMK right-test and flash it.'
echo 'To restore: cp ~/myboard/config/corne.conf.before-yoko ~/myboard/config/corne.conf'
echo '            cp ~/zmk/app/src/display/CMakeLists.txt.before-yoko ~/zmk/app/src/display/CMakeLists.txt'
echo '            rm ~/zmk/app/src/display/yoko_screen.c ~/zmk/app/src/display/yoko_frames.h'
