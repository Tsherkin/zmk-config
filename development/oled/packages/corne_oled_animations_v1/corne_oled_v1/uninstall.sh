#!/usr/bin/env bash
set -euo pipefail
CMK="$HOME/zmk/app/CMakeLists.txt"
CONF="$HOME/myboard/config/corne.conf"
[[ -e "$CMK.pre-corne-oled-v1" && -e "$CONF.pre-corne-oled-v1" ]] || {
  echo "Backup files missing. Remove BEGIN/END CORNE OLED V1 from CMakeLists.txt,"
  echo "and revert the display CONFIG_ lines in corne.conf manually."
  exit 1
}
cp "$CMK.pre-corne-oled-v1" "$CMK"
cp "$CONF.pre-corne-oled-v1" "$CONF"
echo "Restored CMakeLists.txt and corne.conf from pre-install backups."
echo "Any edits to those two files made AFTER installation have also been reverted."
