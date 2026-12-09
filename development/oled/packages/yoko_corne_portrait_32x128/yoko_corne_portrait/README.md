# Yoko Littner — full-body portrait OLED animation

**Hardware:** 128×32 monochrome OLED mounted vertically; artwork drawn at 32×128 and stored rotated. This is a genuine 1-bit 6-frame animation, with blinking and gentle hair motion. The default C assets use **CW rotation**; if the image appears upside down, install with `ccw` instead.

## Preview and image formats

- `frames-portrait/yoko_00.png` etc.: exact 32×128 upright monochrome source PNGs.
- `frames-oled/yoko_00_cw.png` etc.: exact 128×32 files for the physical display, rotated 90° clockwise.
- `frames-oled/yoko_00_ccw.png`: counterclockwise alternatives.
- `yoko_frames_cw.h` / `yoko_frames_ccw.h`: LVGL 8 indexed 1-bit data with a black/white palette; 520 bytes per frame.
- `yoko_screen.c`: full-screen LVGL animation, no status text.

## Install for local ZMK v0.3 build

In the extracted directory:

```bash
bash install.sh cw
```

Or run `bash install.sh ccw` for the other physical OLED orientation. Existing `corne.conf`, display CMake, and any old Yoko screen files are backed up with timestamped filenames. Your keymap and RGB settings are preserved.

Rebuild the already configured standalone right half:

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

Flash the output `~/zmk/app/build/right-test/zephyr/zmk.uf2` onto the UF2 drive for the **right half only**.

### Notes

- OLED must be physically rotated 90° for an upright 32×128 sprite. A firmware frame rotated to 128×32 cannot change the physical proportions of an unrotated display.
- If your existing custom display widget has another implementation of `zmk_display_status_screen()`, only one such implementation can be compiled. The installer replaces the built-in status-screen choice, but cannot detect arbitrary third-party modules.
- Generated and packaged based on ZMK v0.3 APIs. Compilation on your exact firmware tree has not been verified; if there are compiler errors, use the first error line.
- `README` preview is enlarged by nearest-neighbor scaling. Actual OLED pixels are monochrome and much smaller.
