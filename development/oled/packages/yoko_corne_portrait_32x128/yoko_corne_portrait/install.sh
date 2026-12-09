#!/usr/bin/env bash
set -euo pipefail
ROTATION="${1:-cw}"
if [[ "$ROTATION" != "cw" && "$ROTATION" != "ccw" ]]; then
  echo 'Usage: bash install.sh [cw|ccw]'; exit 2
fi
ZMK="$HOME/zmk/app"
CONF="$HOME/myboard/config/corne.conf"
CMAKE="$ZMK/src/display/CMakeLists.txt"
DEST="$ZMK/src/display"
SELF="$(cd "$(dirname "$0")" && pwd)"
if [[ ! -f "$CMAKE" || ! -f "$CONF" ]]; then
  echo 'Missing expected ~/zmk/app or ~/myboard/config/corne.conf' >&2; exit 1
fi
# Back up existing custom screen and ZMK settings, including an earlier Yoko install.
STAMP="$(date +%Y%m%d-%H%M%S)"
for f in "$CONF" "$CMAKE" "$DEST/yoko_screen.c" "$DEST/yoko_frames.h"; do
  [[ -f "$f" ]] && cp "$f" "$f.before-yoko-portrait-$STAMP"
done
cp "$SELF/yoko_screen.c" "$DEST/yoko_screen.c"
cp "$SELF/yoko_frames_${ROTATION}.h" "$DEST/yoko_frames.h"
python - "$CONF" "$CMAKE" <<'PYCFG'
from pathlib import Path
import sys
conf,cmake=map(Path,sys.argv[1:])
s=conf.read_text()
settings={'CONFIG_ZMK_DISPLAY':'y','CONFIG_ZMK_DISPLAY_STATUS_SCREEN_CUSTOM':'y','CONFIG_LV_USE_IMG':'y'}
# Strip active (but not commented) conflicting status-screen settings.
lines=[l for l in s.splitlines() if not any(l.lstrip().startswith(k+'=') for k in [*settings,'CONFIG_ZMK_DISPLAY_STATUS_SCREEN_BUILT_IN'])]
lines += [f'{k}={v}' for k,v in settings.items()]
conf.write_text('\n'.join(lines)+'\n')
s=cmake.read_text()
line='target_sources_ifdef(CONFIG_ZMK_DISPLAY_STATUS_SCREEN_CUSTOM app PRIVATE yoko_screen.c)'
if line not in s: cmake.write_text(s+'\n'+line+'\n')
PYCFG
echo "Installed full-body portrait Yoko ($ROTATION), with backups saved beside replaced files."
echo 'Rebuild standalone right half, then flash build/right-test/zephyr/zmk.uf2.'
