KITTEN KNIGHT — ZMK / MONOCHROME OLED

Original artwork intentionally painted onto an exact 32 x 128 pixel grid.
Each stored pixel is either fully black or fully white (1-bit).
No grayscale, dithering or antialiasing.

Files:
- kitten_knight_32x128.png : native portrait pixel bitmap
- kitten_knight_128x32_clockwise.png : 90-degree clockwise rotated bitmap
- kitten_knight_128x32_counterclockwise.png : 90-degree counterclockwise rotated bitmap
- kitten_knight_preview_10x.png : nearest-neighbor preview (320 x 1280)
- kitten_knight_pixel_rulers.png : display proof with 0..32 / 0..128 axes
- kitten_knight_1bit.h : optional raw row-major 1-bit data, MSB-first

The correct image orientation inside custom ZMK firmware depends on the
actual screen orientation and its drawing code. Select the needed PNG.
