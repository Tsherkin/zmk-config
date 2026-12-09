RETROFUTURISTIC ZMK KEYBOARD OLED — OSD PROTOTYPE
===================================================
Display: 32x128, 1-bit monochrome. Rotation is portrait.

PREVIEW
- retrofuture_osd_demo.gif: real frame sequence enlarged exactly 7x nearest-neighbor.
- osd_states_grid.png: five states in one gallery (7x nearest-neighbor).
- layer_pixel_ruler_proof.png: grid and coordinate rulers for the native 'layer' frame.

REAL OLED ASSETS
- *_native_32x128.png: 32x128 true binary images, 1-bit (PIL mode '1').
- osd_frames.h: static framebuffer arrays (512 bytes per frame).
  Page-major layout: 16 vertical pages, each 8 pixels tall; 32 bytes per page.
  In each byte, bit n corresponds to pixel y = page*8 + n at that x coordinate.

DEMO LOGIC
IDLE: persistent BT1 and BASE mini-labels over retrofuturistic background.
LAYER: when keymap layer changes, pop up 'RAISE 03' temporarily.
BLUETOOTH: when BLE profile changes, pop up '2 LINK'.
BATTERY: on battery check, show '72%' temporarily.
LOW: low-battery warning pop-up '12% LOW'.

NOTE: The percentages / profile number are placeholder values, not live readings.
These are proof-of-concept renderer frames, not an installed ZMK firmware patch.
To make them live, connect ZMK layer/profile/battery events to your custom screen
source and draw the OSD dynamically or select precomputed frames. The demo
font and background drawing source is included as make_oled_osd.py.
No bilinear/bicubic resampling or antialiasing was used on the pixel bitmaps.
