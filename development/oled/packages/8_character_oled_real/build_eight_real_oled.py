"""Build 8 actual 32x128 one-bit OLED sprites from previous illustration previews.
This uses the same Yoko pipeline: crop -> Lanczos 32x128 -> hard 1-bit threshold
-> nearest neighbor enlargement -> mathematically-generated 1-pixel grid/rulers.
Unlike the original mockups, all delivered native images are 4096 pixels.
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

SOURCES = [
    ('01_zero_two', 'ZERO TWO', 'zero_two_oled_pixel_blueprint.png', (281, 160, 702, 1580)),
    ('02_yoko', 'YOKO', 'yoko_littner_oled_pixel_portrait.png', (296, 156, 683, 1571)),
    ('03_lucy', 'LUCY', 'lucy_1_bit_wink_pixel_grid.png', (283, 172, 699, 1565)),
    ('04_motoko', 'MOTOKO', 'motoko_kusanagi_pixel_grid_poster.png', (288, 138, 694, 1571)),
    ('05_marin', 'MARIN', 'marin_s_1_bit_pixel_portrait.png', (275, 175, 711, 1554)),
    ('06_rei', 'REI', 'rei_battery_medium_pixel_display.png', (292, 162, 687, 1571)),
    ('07_asuka', 'ASUKA', 'asuka_battery_low_pixel_display.png', (287, 162, 693, 1567)),
    ('08_makima', 'MAKIMA', 'makima_sleep_pixel_grid_portrait.png', (285, 167, 699, 1575)),
]
P = Path('/mnt/data/8_character_oled_real')
P.mkdir(parents=True,exist_ok=True)
fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
fontbig=ImageFont.truetype(fontpath,18)
fontmed=ImageFont.truetype(fontpath,13)
fontsmall=ImageFont.truetype(fontpath,11)
scale=8
W,H=32*scale,128*scale
MARGINS=(72,65,18,48)
columns=4
panelw=W+MARGINS[0]+MARGINS[2]
panelh=H+MARGINS[1]+MARGINS[3]
sprites=[]

for basename,label,sourcefile,box in SOURCES:
    src=Image.open(Path('/mnt/data')/sourcefile).convert('RGB')
    # Step 1: isolate previous character illustration from mockup, excluding fake rulers.
    crop=src.crop(box).convert('L')
    # Step 2: resize to native physical OLED dimensions with Lanczos.
    # Step 3: threshold to exactly 1-bit (this is irreversible, no remaining grays).
    native=crop.resize((32,128),Image.Resampling.LANCZOS).point(lambda v: 255 if v>=128 else 0).convert('1')
    output=P/(basename+'_32x128.png')
    native.save(output)
    assert native.size == (32,128) and native.mode=='1'
    assert set(native.convert('L').getdata())<= {0,255}
    # Step 4: grid-free enlargement using nearest-neighbour.
    en=native.convert('RGB').resize((W,H),Image.Resampling.NEAREST)
    en.save(P/(basename+'_8x_nearest.png'))
    # Step 5: mathematically correct pixel grid + X/Y axes.
    bg=Image.new('RGB',(panelw,panelh),'#10131a')
    dx,dy=MARGINS[0],MARGINS[1]
    bg.paste(en,(dx,dy))
    d=ImageDraw.Draw(bg)
    for x in range(33):
        off=dx+x*scale
        major=x%4==0
        d.line([(off,dy),(off,dy+H)],fill='#4e6473' if major else '#2b3643',width=1)
        d.line([(off,dy-8 if major else dy-4),(off,dy-1)],fill='#c7e8e9' if major else '#617780',width=1)
    for y in range(129):
        off=dy+y*scale
        major=y%8==0
        d.line([(dx,off),(dx+W,off)],fill='#4e6473' if major else '#2b3643',width=1)
        d.line([(dx-8 if major else dx-4,off),(dx-1,off)],fill='#c7e8e9' if major else '#617780',width=1)
    d.rectangle((dx,dy,dx+W,dy+H),outline='#d9f2f0',width=2)
    for x in range(0,33,4):
        px=dx+x*scale
        t=str(x);tb=d.textbbox((0,0),t,font=fontmed)
        d.text((px-(tb[2]-tb[0])/2,dy-27),t,font=fontmed,fill='white')
    for y in range(0,129,8):
        py=dy+y*scale
        t=str(y);tb=d.textbbox((0,0),t,font=fontmed)
        d.text((dx-15-(tb[2]-tb[0]),py-7),t,font=fontmed,fill='white')
    d.text((dx,8),label,font=fontbig,fill='white')
    d.text((dx,dy+H+15),'32 × 128  •  1-bit',font=fontsmall,fill='#b4c5ca')
    bg.save(P/(basename+'_pixel_ruler.png'))
    sprites.append((basename,label,native,bg))

# Same grid and panel sizes; contact sheet showing all 8 to compare.
sheet=Image.new('RGB',(4*panelw+3*12,2*panelh+12),'#090b10')
for idx,(_,label,native,panel) in enumerate(sprites):
    sheet.paste(panel,((idx%4)*(panelw+12), (idx//4)*(panelh+12)))
sheet.save(P/'all_8_pixel_rulers.png')

# Additional no-grid preview with true nearest-neighbor tiles and clear names.
tw,th=32*7,128*7
sz=(4*(tw+34)+24,2*(th+46)+24)
plain=Image.new('RGB',sz,'#080a0e')
d=ImageDraw.Draw(plain)
for i,(bn,label,img,panel) in enumerate(sprites):
    xx=12+(i%4)*(tw+34)
    yy=12+(i//4)*(th+46)
    d.text((xx+3,yy),label,font=fontbig,fill='white')
    plain.paste(img.convert('RGB').resize((tw,th),Image.Resampling.NEAREST),(xx,yy+28))
plain.save(P/'all_8_no_grid_7x.png')

# Ready-to-use generic row-major C bitmaps in the same package.
with open(P/'all_8_rowmajor_msb.h','w') as f:
    f.write('// Verified native 32x128 1-bit bitmaps, 512 bytes each.\n')
    f.write('// Format: 4 bytes per row, MSB first; adapt byte order to your ZMK display driver if needed.\n#pragma once\n#include <stdint.h>\n')
    for basename,label,img,panel in sprites:
        symbol=basename.replace('-','_')
        f.write(f'\nstatic const uint8_t {symbol}[512] = {{\n')
        for y in range(128):
            vals=[]
            for x in range(0,32,8):
                v=0
                for b in range(8):
                    if img.getpixel((x+b,y)):v |= 1<<(7-b)
                vals.append(v)
            f.write('  '+', '.join('0x%02X'%v for v in vals)+',\n')
        f.write('};\n')
with open(P/'README.txt','w') as f:
    f.write('Eight verifiable 32x128 monochrome portraits\n')
    f.write('Pipeline: crop from earlier illustration mockups -> Lanczos 32x128 -> threshold black/white at 128 -> nearest-neighbor enlarge -> draw rulers numerically.\n')
    f.write('The previous source posters only illustrated pixel art and were NOT true 32x128 sprites. These delivered files ARE exactly 32x128 mode 1 images.\n')
    f.write('Inspect *_32x128.png (true 1-bit), *_pixel_ruler.png (8x proof), and all_8_no_grid_7x.png.\n')
    f.write('C arrays are row-major MSB and might need rearrangement for your ZMK OLED driver memory layout.\n')
    for basename,label,src,box in SOURCES:
        f.write(f'{label}: cropped from {src}, {box}\n')
with ZipFile('/mnt/data/8_character_oled_real.zip','w',ZIP_DEFLATED) as z:
    for fp in sorted(P.iterdir()):
        z.write(fp,fp.name)
    z.write('/mnt/data/build_eight_real_oled.py','build_eight_real_oled.py')
print('DONE 8 verified images')
for n,l,im,_ in sprites:
    print(l, im.size, im.mode, 'unique',set(im.convert('L').getdata()))
