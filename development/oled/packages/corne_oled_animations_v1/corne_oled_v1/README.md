# Corne OLED Animation v1 — ZMK 0.3 / 128×32 4-pin SSD1306

A **first experimental build** for the existing local Arch Linux ZMK project. Displays:

1. Animated Arch-inspired boot splash for ~1.8 seconds.
2. Idle cat face that occasionally blinks.
3. Reaction face when a physical key is pressed, plus a keypress counter.

Designed for the existing `nice_nano_v2` + `corne_right` **standalone** firmware. In normal wireless split mode, event handling and screen behaviors may need adjustment. ASCII art is for a monochrome 128×32 OLED; not full-color. Tested against ZMK v0.3 source/API definitions, **not compiled or tested on your hardware**.

## Prerequisites

- Existing local ZMK directory `~/zmk`, build environment `~/zmk/.venv`.
- Existing custom configuration `~/myboard/config/corne.conf`, `corne.keymap`.
- Properly connected **4-pin I²C 128×32 SSD1306** screen (verify PCB pin order VCC/GND/SDA/SCL before powering; no pin order assumed).

## Install

Extract the supplied ZIP wherever convenient and run, from the extracted directory:

```bash
./install.sh
```

This copies the C source to `~/myboard/animations`, adds a compile hook to `~/zmk/app/CMakeLists.txt`, and adds ZMK/LVGL display options to your existing `corne.conf`. Backups are created once and the RGB settings/keymap are preserved.

## Build

```bash
cd ~/zmk/app
source ~/zmk/.venv/bin/activate
export ZEPHYR_TOOLCHAIN_VARIANT=cross-compile
export CROSS_COMPILE=/usr/bin/arm-none-eabi-

west build -p always -d build/right-oled -b nice_nano_v2 -- \
  -DSHIELD=corne_right \
  -DZMK_CONFIG="$HOME/myboard/config" \
  -DZMK_EXTRA_MODULES="$HOME/myboard" \
  -DCONFIG_ZMK_SPLIT=n
```

**Important:** Build into `build/right-oled` first, to keep your existing known-working `build/right-test` UF2 untouched. Flash only after build succeeds.

UF2 output: `~/zmk/app/build/right-oled/zephyr/zmk.uf2`.

## Inspect result before flashing

```bash
grep -E '^CONFIG_(ZMK_DISPLAY|ZMK_DISPLAY_STATUS_SCREEN_CUSTOM|LV_FONT_UNSCII_8)=' \
  build/right-oled/zephyr/.config
```

Expected three `=y` settings. If `Kconfig warnings` appear, copy the *first* warning, not just the final CMake error. If OLED is blank, first check the physical OLED connection and I²C address; ZMK's standard Corne shield assumes SSD1306 at `0x3c`.

## Revert

Run `./uninstall.sh` from extracted folder. This restores both original configuration and CMakeLists backups. Edits made to either file after installation will be lost, so back them up again if you've subsequently edited them. Rebuild your original `right-test` firmware to remove the custom screen from the flash image.

## Notes

- Keeps the keyboard's current keymap, RGB LED setup and standalone right-half behavior unchanged.
- OLED animations are purely monochrome. ZMK may blank the OLED after inactivity to prevent burn-in and save power.
- A 4-pin OLED powered from USB is fine, but the PCB OLED pins must be correctly connected; do not guess orientation.
- If you later run wireless split firmware, each half gets a separate build and the screen's event logic can be adapted then.
