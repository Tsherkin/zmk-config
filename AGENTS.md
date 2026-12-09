# Corne firmware handoff

## Confirmed requirements

- The keyboard is a 42-key PandaKB Choc V2 Corne. The left half is central and the right half is peripheral. Both controllers report a nice!nano-compatible nRF52840 UF2 bootloader with S140 6.1.1.
- The next release must combine the wallpaper fix with a wired TRRS link between the halves. Send key events and display commands over TRRS. Disable the Bluetooth split transport on both halves. Bluetooth pairing between the keyboard and the computer is a separate setting. Confirm whether the host pairing shortcuts should be removed.
- Preserve the new US and Estonian keymap, OLEDs and RGB. A tap on the middle left thumb (Lower) toggles Navigation. Hold Lower for Fn, with F1–F12 across the top row. Hold the middle right thumb (Raise) for symbols. Lower + physical `,` selects US symbols and Lower + physical `.` selects Estonian symbols. The host input layout is selected separately.
- Lower + physical `N` switches the right OLED between the cat animation and the supplied Windak / Knill Gruppe wallpaper. The left OLED shows status. Lower + physical `G` toggles RGB.

## Where work stopped

- The published GitHub baseline at `d80d840` uses ZMK v0.3, `nice_nano_v2` and the `corne_left` / `corne_right` shields. It uses Bluetooth between halves. The recently flashed images also use Bluetooth between halves and add OLED, RGB and the new keymap.
- The flashed build registers the wallpaper behavior as `oled_wallpaper`. The ZMK v0.3 Bluetooth split payload has room for eight characters plus the terminator, so the right side receives `oled_wal` and cannot find that behavior. The local source changes the device name to `oled_wp` and retains the `oled_wallpaper` binding label. The combined fix is awaiting a build and hardware test.
- Backups from both halves before the first reflash contain the same 113 distinct 128×32 OLED frames. Several are frames of the same animation. The contact sheet, original firmware backups, firmware patch and full layout guide are outputs in the Codex chat called **Implement and reflash Corne keymap**. Keep the original backups for rollback.

## Required input for the wired build

- The owner reports that an earlier configuration built on Arch Linux used the TRRS cable for data. The working Arch config was unavailable in the chats and GitHub branches checked. The firmware backups did not establish the TRRS data pins.
- Locate the working Arch config and its firmware revision. The useful files are the manifest, board and shield overlays, and the build matrix. If only the build folder is available, start with `zephyr.dts` and `.config` for both halves. Otherwise identify the exact PCB revision and verify the TRRS data contacts and corresponding controller pins on both halves.
- Determine the UART instance, pin assignments and duplex mode from the working config or verified wiring before changing transport. The stock ZMK v0.3 wired transport documents a two-data-line UART. A headphone-style TRRS connector identifies the plug and does not establish how the PCB routes those contacts. [ZMK v0.3 wired split documentation](https://v0-3-branch.zmk.dev/docs/features/split-keyboards#full-duplex-wired-uart)

## Acceptance checks

1. Build separate left and right UF2s. Verify board and shield, central and peripheral roles, wired split enabled, and Bluetooth split disabled in both builds.
2. With the verified TRRS connection in place and the left plugged into the host by USB, confirm that both halves type.
3. Check both directions of the right OLED wallpaper switch with Lower + `N`. Check the left status display, Lower + `G` on both halves, and one Fn-row key on each half.
