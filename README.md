# PandaKB Choc V2 Corne

Development files for a 42-key Corne with nice!nano-compatible controllers. The build workflow and `config/` at the repository root are the October 9 ZMK baseline. The December handoff describes later firmware and the outstanding hardware checks. [Firmware handoff](AGENTS.md)

| Folder | Contents |
| --- | --- |
| [OLED packages](development/oled/packages/) | Editable C sources, headers, shell installers, Python generators, original frames, SVGs and previews. Each ZIP has its own folder so files with the same name stay with their package. |
| [Original ZIPs](development/oled/archives/) | The exact OLED packages as originally saved. |
| [OLED development](development/oled/) | Additional wallpapers, animations, concept sheets and reference artwork. |
| [Hardware](development/hardware/) | PCB photographs, annotated pad maps, assembly and keycap references. |
| [Testing](development/testing/) | Keyboard demonstration footage. |
| [Build logs](development/logs/) | October 9 build targets and October 10 local build output. Home-directory paths use `~/`. |
| [October firmware](development/firmware/2026-10-10/) | Three original UF2 filenames with identical contents. Their target half is unverified. |

The historical UF2 has SHA-256 `de3fe9ef508974e2b90b096007196b91b6811d7864ea45051325117a646d5d81`. The two working directories identified on the development PC were `~/myboard` and `~/zmk`. Their complete local contents, the later keymap patch and the separate left/right rollback images still need to be recovered.

The Windak artwork generator retains the absolute output path from the machine that created it. To regenerate the artwork on another computer, first set `p` in [draw.py](development/oled/packages/Windak_OLED/draw.py) to the desired output directory.
