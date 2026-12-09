from PIL import Image,ImageDraw,ImageFont
import os,math,random,zipfile
OUT='/mnt/data/retrofuture_osd'
os.makedirs(OUT,exist_ok=True)
W,H=32,128
# 1-bit fonts; each 5x7 except narrower space
FONT={
'A':['01110','10001','10001','11111','10001','10001','10001'],
'B':['11110','10001','10001','11110','10001','10001','11110'],
'C':['01111','10000','10000','10000','10000','10000','01111'],
'D':['11110','10001','10001','10001','10001','10001','11110'],
'E':['11111','10000','10000','11110','10000','10000','11111'],
'F':['11111','10000','10000','11110','10000','10000','10000'],
'G':['01111','10000','10000','10111','10001','10001','01111'],
'H':['10001','10001','10001','11111','10001','10001','10001'],
'I':['11111','00100','00100','00100','00100','00100','11111'],
'K':['10001','10010','10100','11000','10100','10010','10001'],
'L':['10000','10000','10000','10000','10000','10000','11111'],
'M':['10001','11011','10101','10101','10001','10001','10001'],
'N':['10001','11001','10101','10011','10001','10001','10001'],
'O':['01110','10001','10001','10001','10001','10001','01110'],
'P':['11110','10001','10001','11110','10000','10000','10000'],
'R':['11110','10001','10001','11110','10100','10010','10001'],
'S':['01111','10000','10000','01110','00001','00001','11110'],
'T':['11111','00100','00100','00100','00100','00100','00100'],
'U':['10001','10001','10001','10001','10001','10001','01110'],
'V':['10001','10001','10001','10001','10001','01010','00100'],
'W':['10001','10001','10001','10101','10101','10101','01010'],
'Y':['10001','10001','01010','00100','00100','00100','00100'],
'0':['01110','10011','10101','10101','11001','10001','01110'],
'1':['00100','01100','00100','00100','00100','00100','01110'],
'2':['01110','10001','00001','00010','00100','01000','11111'],
'3':['11110','00001','00001','01110','00001','00001','11110'],
'4':['00010','00110','01010','10010','11111','00010','00010'],
'5':['11111','10000','10000','11110','00001','00001','11110'],
'6':['01110','10000','10000','11110','10001','10001','01110'],
'7':['11111','00001','00010','00100','00100','00100','00100'],
'8':['01110','10001','10001','01110','10001','10001','01110'],
'9':['01110','10001','10001','01111','00001','00001','01110'],
'%':['10001','00010','00100','00100','01000','10001','00000'],
'-':['00000','00000','00000','11111','00000','00000','00000'],
':':['00000','00100','00100','00000','00100','00100','00000'],
' ':['00000']*7,
}
# smaller 3x5 font
SMALL={
'A':['010','101','111','101','101'],
'B':['110','101','110','101','110'],
'C':['011','100','100','100','011'],
'D':['110','101','101','101','110'],
'E':['111','100','110','100','111'],
'F':['111','100','110','100','100'],
'H':['101','101','111','101','101'],
'I':['111','010','010','010','111'],
'K':['101','110','100','110','101'],
'L':['100','100','100','100','111'],
'N':['101','111','111','111','101'],
'O':['010','101','101','101','010'],
'P':['110','101','110','100','100'],
'R':['110','101','110','110','101'],
'S':['011','100','010','001','110'],
'T':['111','010','010','010','010'],
'U':['101','101','101','101','111'],
'V':['101','101','101','101','010'],
'W':['101','101','111','111','101'],
'Y':['101','101','010','010','010'],
'0':['111','101','101','101','111'],
'1':['010','110','010','010','111'],
'2':['110','001','010','100','111'],
'3':['110','001','010','001','110'],
'4':['101','101','111','001','001'],
'5':['111','100','110','001','110'],
'6':['011','100','110','101','010'],
'7':['111','001','010','010','010'],
'8':['010','101','010','101','010'],
'9':['010','101','011','001','110'],
'%':['101','001','010','100','101'],
'-':['000','000','111','000','000'],
' ':['000']*5,
}

def txt(im,x,y,s,mini=False,color=1):
    font=SMALL if mini else FONT
    cw=4 if mini else 6
    for j,c in enumerate(s.upper()):
        mat=font.get(c,font[' '])
        for iy,line in enumerate(mat):
            for ix,v in enumerate(line):
                if v=='1' and 0<=x+j*cw+ix<W and 0<=y+iy<H:
                    im.putpixel((x+j*cw+ix,y+iy),color)

def center(im,y,s,mini=False,color=1):
    cw=4 if mini else 6
    x=(W - (len(s)*cw - 1 if s else 0))//2
    txt(im,x,y,s,mini,color)

def bg():
    im=Image.new('1',(W,H),0)
    d=ImageDraw.Draw(im)
    for p in [(2,4),(27,9),(9,8),(3,36),(29,41),(18,13),(2,72),(28,69),(3,100)]:
        d.point(p,fill=1)
    # retro striped sun, upper quarter
    cx,cy,r=16,30,11
    for y in range(cy-r,cy+r+1):
        for x in range(cx-r,cx+r+1):
            if ((x-cx)**2+(y-cy)**2 <= r*r):
                if y<29 or ((y-29)%4 < 2):
                    d.point((x,y),fill=1)
    # Flying hovercar drawn in angular pixel style
    d.line([(3,58),(6,56),(11,56),(14,52),(21,52),(24,56),(29,57)],fill=1,width=1)
    d.line([(1,60),(28,60)],fill=1,width=1)
    d.line([(3,61),(5,62),(11,62),(13,63),(22,63),(26,61)],fill=1,width=1)
    d.rectangle([7,63,9,64],fill=1)
    d.rectangle([23,63,25,64],fill=1)
    d.point((2,57),fill=1)
    # trail from left edge
    d.line([(0,60),(3,60)],fill=1)
    d.point((1,56),fill=1)
    # Skyline
    blocks=[(0,86,5),(5,91,4),(9,80,5),(14,89,4),(18,77,5),(23,88,4),(27,83,5)]
    for left,top,width in blocks:
        right=min(31,left+width-1)
        d.rectangle((left,top,right,104),outline=1)
        if left in [9,18]:
            d.line((left+width//2,top-5,left+width//2,top),fill=1)
        for x in range(left+2,right,3):
            for y in range(top+4,102,5):
                if (x+y)%4!=0:
                    d.point((x,y),fill=1)
    # Lower road grid
    d.line((0,106,31,106),fill=1)
    for x in [0,5,12,20,27,31]:
        d.line((x,127,16,107),fill=1)
    for y in [112,119,127]:
        d.line((0,y,31,y),fill=1)
    return im

BASE=bg()

def frame(kind='idle', phase=0):
    im=BASE.copy();d=ImageDraw.Draw(im)
    if kind=='idle':
        # small persistent info without distracting from artwork
        d.rectangle((0,0,31,9),fill=0)
        txt(im,0,2,'BT1',mini=True)
        d.rectangle((0,116,31,127),fill=0)
        center(im,119,'BASE',mini=True)
        d.line((0,115,31,115),fill=1)
        return im
    # animated scan-in frame / full overlay
    if kind=='intro':
        d.rectangle((0,45,31,93),fill=0)
        for y in [49,53,57,61,65,69,73,77]:
            d.line((0,y,phase*7+2,y),fill=1)
        return im
    # OSD protected black region, opaque: no ghosting, labels legible
    d.rectangle((0,42,31,91),fill=0)
    d.rectangle((0,42,31,91),outline=1)
    # decor double corner ticks
    d.point((2,44),fill=1);d.point((29,44),fill=1)
    d.line((3,51,28,51),fill=1)
    d.line((3,84,28,84),fill=1)
    if kind=='layer':
        center(im,46,'LAYER',mini=True)
        center(im,56,'RAISE',mini=False)
        center(im,69,'03',mini=False)
        # three bars/pips
        for k in range(5):
            d.rectangle((6+k*4,79,8+k*4,81),fill=1 if k<3 else 0,outline=1)
    if kind=='bluetooth':
        center(im,46,'RADIO',mini=True)
        # minimalist Bluetooth bolt mark left
        d.line((7,57,12,62),fill=1)
        d.line((12,62,7,67),fill=1)
        d.line((12,57,12,67),fill=1)
        d.line((8,55,13,60),fill=1)
        d.line((8,69,13,64),fill=1)
        txt(im,16,58,'2',mini=False)
        center(im,73,'LINK',mini=True)
    if kind=='battery':
        center(im,46,'POWER',mini=True)
        center(im,57,'72%',mini=False)
        d.rectangle((5,71,25,80),outline=1)
        d.rectangle((26,74,28,77),fill=1)
        d.rectangle((7,73,19,78),fill=1)
    if kind=='low':
        center(im,46,'POWER',mini=True)
        center(im,57,'12%',mini=False)
        d.rectangle((5,71,25,80),outline=1)
        d.rectangle((26,74,28,77),fill=1)
        d.rectangle((7,73,8,78),fill=1)
        center(im,86,'LOW',mini=True)
    # very small side ticks below overlay for OS theme
    return im

names=['idle','layer','bluetooth','battery','low']
for name in names:
    f=frame(name)
    f.save(f'{OUT}/{name}_native_32x128.png')
    assert f.size==(32,128) and f.mode=='1'

# Create preview with rulers in 5 categories, native frames nearest-neighbor enlargement
SCALE=7
cellw=W*SCALE+24
cellh=H*SCALE+54
from PIL import ImageFont
font=ImageFont.load_default()
board=Image.new('RGB',(cellw*5+20,cellh+18),(17,20,27))
d=ImageDraw.Draw(board)
for j,name in enumerate(names):
    x=15+j*cellw
    y=36
    im=frame(name).resize((W*SCALE,H*SCALE),Image.Resampling.NEAREST).convert('RGB')
    board.paste(im,(x,y))
    d.text((x,10),name.upper(),fill='white',font=font)
    # tiny axis ruler top and left
    for col in range(0,32,4):
        xx=x+col*SCALE
        d.line((xx,y-5,xx,y-1),fill=(128,150,175))
    for row in range(0,128,16):
        yy=y+row*SCALE
        d.line((x-6,yy,x-2,yy),fill=(128,150,175))
board.save(f'{OUT}/osd_states_grid.png')
# animation preview, 7x screen native pixel nearest mode, no interpolated frames
seq = [(frame('idle'),500),(frame('intro',0),90),(frame('intro',1),90),(frame('intro',2),90),(frame('intro',3),90),
       (frame('layer'),1100),(frame('idle'),550),(frame('bluetooth'),1300),(frame('idle'),600),
       (frame('battery'),1300),(frame('idle'),900)]
scaled=[f.resize((W*7,H*7),Image.Resampling.NEAREST).convert('L').convert('P',palette=Image.Palette.ADAPTIVE,colors=2) for f,t in seq]
scaled[0].save(f'{OUT}/retrofuture_osd_demo.gif', save_all=True,append_images=scaled[1:],duration=[t for f,t in seq],loop=0,optimize=False,disposal=2)
# header bitpacked paging like SSD1306 (page order, LSB pixel top):
with open(f'{OUT}/osd_frames.h','w') as hdr:
    hdr.write('/* Pixel-perfect 32x128 1-bit OSD frames, 512 bytes each.\n   Format: pages y=0..15, then x=0..31, bit 0 = top pixel of each 8px page.\n   Generated from the same bitmaps as the PNG previews. */\n#pragma once\n#include <stdint.h>\n')
    for name in names:
        im=frame(name)
        raw=[]
        for page in range(16):
            for x in range(W):
                b=0
                for bit in range(8):
                    if im.getpixel((x,page*8+bit)):
                        b |= 1<<bit
                raw.append(b)
        assert len(raw)==512
        hdr.write(f'\nstatic const uint8_t osd_{name}[512] = {{\n')
        for k in range(0,512,16):
            hdr.write('    '+', '.join(f'0x{v:02x}' for v in raw[k:k+16])+',\n')
        hdr.write('};\n')
# one zip
with zipfile.ZipFile(f'{OUT}/retrofuture_osd_assets.zip','w',compression=zipfile.ZIP_DEFLATED) as zz:
    for name in os.listdir(OUT):
        if name.endswith(('.png','.gif','.h')):
            zz.write(os.path.join(OUT,name),arcname=name)
print('generated',os.listdir(OUT))
