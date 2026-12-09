# Yoko — full-screen 128×32 OLED animation for Corne / ZMK 0.3

This is a small original monochrome sprite animation inspired by Yoko Littner. It uses the entire display, with no status widgets. 12 frames of solid shapes, subtle swaying hair, blinking/wink and a rifle silhouette. It is deliberately pixel-accurate at 128×32, not scaled anime art.

## Installation

1. Unzip the package on your Arch Linux PC, then `cd yoko_oled_128x32` and run `bash install.sh`. This backs up your `corne.conf` and `app/src/display/CMakeLists.txt`. The installer replaces the built-in status screen configuration if present.
2. Activate the tools and build your **standalone right half**:

```bash
cd ~/zmk/app
source ~/zmk/.venv/bin/activate
export ZEPHYR_TOOLCHAIN_VARIANT=cross-compile
export CROSS_COMPILE=/usr/bin/arm-none-eabi-
west build -p always -d build/right-test -b nice_nano_v2 -- \
  -DSHIELD=corne_right \
  -DZMK_CONFIG="$HOME/myboard/config" \
  -DZMK_EXTRA_MODULES="$HOME/myboard" \
  -DCONFIG_ZMK_SPLIT=n
```

3. Flash `~/zmk/app/build/right-test/zephyr/zmk.uf2` to the `NICENANO` UF2 drive.

Your 27-LED RGB settings and keyboard bindings remain unchanged. This changes only the **OLED status screen**.

## Rollback

```bash
cp ~/myboard/config/corne.conf.before-yoko ~/myboard/config/corne.conf
cp ~/zmk/app/src/display/CMakeLists.txt.before-yoko ~/zmk/app/src/display/CMakeLists.txt
rm ~/zmk/app/src/display/yoko_screen.c ~/zmk/app/src/display/yoko_frames.h
```

Rebuild/reflash afterward to restore the original OLED status screen.

## Important

This is written against the ZMK `v0.3` structure, with the `zmk_display_status_screen()` custom screen hook from the official source, and LVGL 8 image APIs. Actual compile/flash on your local hardware has not been verified. If your OLED requires inverted colors, adjust panel inversion in its driver/settings, not the RGB strip configuration.

The animation timer updates at ~2.9 FPS, appropriate for basic SSD1306 OLEDs. Long-running animations use some CPU and power; ZMK's idle display blanking setting remains available.
