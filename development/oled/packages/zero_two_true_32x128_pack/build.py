from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
P=Path('/mnt/data/zero_two_oled')
W,H=32,128
im=Image.new('1',(W,H),0); d=ImageDraw.Draw(im)
B=0;F=1
# Back of hair: two thick symmetrical-ish flowing locks
d.polygon([(7,21),(3,30),(2,47),(1,60),(3,75),(1,94),(0,112),(3,124),(7,120),(9,103),(11,79),(12,55),(15,30)],fill=F)
d.polygon([(21,22),(25,27),(29,40),(30,52),(29,68),(31,91),(31,115),(28,127),(24,120),(23,99),(23,77),(20,55)],fill=F)
# Dark separation of hair locks (less noise)
d.line([(5,35),(4,58),(6,74),(4,94),(2,113)],fill=B,width=1)
d.line([(8,65),(6,88),(6,108),(4,120)],fill=B,width=1)
d.line([(27,43),(27,69),(29,91),(28,110)],fill=B,width=1)
d.line([(25,76),(26,98),(26,120)],fill=B,width=1)
# Jacket/body black mass with white border on outer sleeve
d.polygon([(10,64),(14,68),(20,68),(24,64),(26,70),(29,80),(30,108),(26,122),(7,122),(3,108),(4,81),(7,70)],fill=B)
# shouldered outfit in white silhouette
d.polygon([(10,68),(7,72),(4,84),(4,104),(7,113),(9,94),(10,78)],fill=F)
d.polygon([(23,68),(26,72),(29,83),(29,105),(25,114),(23,95),(22,77)],fill=F)
# neckline white blouse
d.polygon([(11,64),(14,68),(19,68),(22,64),(24,71),(20,80),(16,89),(12,80),(9,71)],fill=F)
# black jacket lapel outline / collar shapes
d.line([(10,70),(13,78),(16,82)],fill=B,width=1)
d.line([(23,70),(20,79),(17,83)],fill=B,width=1)
d.polygon([(10,71),(12,76),(15,81),(13,85),(9,78)],fill=B)
d.polygon([(23,71),(21,76),(17,81),(19,85),(24,78)],fill=B)
# ribbon tie and small diamond insignia
# y=82 white thin thin white throat piece
d.polygon([(16,80),(13,84),(16,89),(19,84)],fill=F)
d.line([(16,88),(17,100)],fill=F,width=1)
d.line([(13,98),(17,96),(21,99)],fill=F,width=1)
# white borders / suit flair bottom
d.line([(8,94),(10,108),(13,119)],fill=F,width=1)
d.line([(24,93),(22,108),(20,120)],fill=F,width=1)
d.line([(11,113),(21,113)],fill=F,width=1)
d.line([(11,121),(21,121)],fill=F,width=1)
# Head silhouette white hair crown, wider than face
d.polygon([(5,37),(4,32),(5,24),(8,18),(12,15),(20,14),(24,16),(28,21),(29,27),(27,42),(26,52),(23,62),(20,69),(12,69),(8,61),(6,52)],fill=F)
# hairline to bound face / side curls
d.line([(6,38),(6,50),(9,61),(12,67)],fill=B,width=1)
d.line([(26,37),(26,52),(23,61),(20,67)],fill=B,width=1)
# dark shadow by jaw / neck separating torso
d.line([(11,61),(13,64),(20,64),(23,60)],fill=B,width=1)
d.rectangle((14,65,19,67),fill=F)
# back behind shoulder strands lines dark
d.line([(5,43),(4,58),(6,67)],fill=B,width=1)
d.line([(27,42),(28,56),(26,69)],fill=B,width=1)
# bangs: angular, coherent broad locks, dark border outlines
# top central parting
d.line([(5,31),(10,24),(16,23),(23,25),(28,32)],fill=B,width=1)
d.polygon([(6,30),(10,25),(13,25),(11,35),(9,40),(9,32)],fill=F)
d.line([(6,31),(9,34),(10,40)],fill=B,width=1)
d.polygon([(11,25),(18,23),(21,27),(17,37),(15,42),(15,31)],fill=F)
d.line([(13,28),(15,34),(15,41),(19,34)],fill=B,width=1)
d.polygon([(20,25),(25,27),(27,31),(23,40),(22,34)],fill=F)
d.line([(22,29),(22,34),(23,41)],fill=B,width=1)
# eyeliner + eyes: manga style but restrained and natural at small resolution
# brows
d.line([(9,42),(13,41)],fill=B,width=1)
d.line([(19,41),(23,42)],fill=B,width=1)
# lashes and upper eyelids
d.line([(9,45),(10,44),(12,44),(13,45)],fill=B,width=1)
d.line([(19,45),(20,44),(22,44),(23,45)],fill=B,width=1)
# eyes are 2x4 but not monstrous
d.rectangle((10,46,11,49),fill=B)
d.rectangle((20,46,21,49),fill=B)
d.point((10,46),fill=F); d.point((20,46),fill=F)
# bottom lashes
d.point((12,50),fill=B); d.point((19,50),fill=B)
# nose tiny shadow
d.point((16,51),fill=B)
# little smile
d.line([(14,56),(16,57),(19,55)],fill=B,width=1)
# ear left and right
d.line([(6,47),(5,49),(7,54)],fill=B,width=1)
d.line([(26,47),(27,49),(25,54)],fill=B,width=1)
# outline of skull boundary on inner side
# separated head band arc black
d.line([(8,22),(12,19),(20,18),(25,22)],fill=B,width=1)
# signature horns, pure white, edged: pointed outward, short but visible
d.polygon([(8,18),(5,9),(5,6),(7,10),(10,17)],fill=F)
d.line([(5,6),(5,11),(8,19)],fill=B,width=1)
d.polygon([(23,17),(24,9),(26,5),(27,11),(26,20)],fill=F)
d.line([(26,5),(27,11),(26,20)],fill=B,width=1)
# black crowns around horns, no detailed hair noise
d.line([(9,18),(11,20)],fill=B,width=1)
d.line([(22,18),(24,21)],fill=B,width=1)
# ear earring white star/dot
# Right-side hair stripe below head
d.line([(27,58),(28,70),(29,84)],fill=B,width=1)
# black top and bottom margin
im.save(P/'zero_two_32x128.png')
# grid ruled composite
scale=9
from PIL import ImageFont
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',14)
except: font=ImageFont.load_default()
try: fontsm=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',11)
except: fontsm=ImageFont.load_default()
large=im.convert('RGB').resize((W*scale,H*scale),Image.Resampling.NEAREST)
# black/white pixel grid over proof image - place lines only at exact cell boundaries
ld=ImageDraw.Draw(large)
for x in range(W+1):
    X=x*scale
    if X < W*scale: ld.line((X,0,X,H*scale-1), fill=(65,65,65), width=1)
for y in range(H+1):
    Y=y*scale
    if Y < H*scale: ld.line((0,Y,W*scale-1,Y), fill=(65,65,65), width=1)
canvas=Image.new('RGB',(800,1360),(13,15,19)); c=ImageDraw.Draw(canvas)
c.text((26,15),'ZERO TWO  /  NATIVE 32 x 128',fill='white',font=font)
c.text((26,38),'1-bit bitmap  |  grid = 1 actual pixel',fill=(170,186,199),font=fontsm)
OX,OY=78,127
canvas.paste(large,(OX,OY))
c.rectangle((OX-1,OY-1,OX+W*scale,OY+H*scale),outline=(120,171,209),width=1)
for x in range(W+1):
    if (x % 4==0 and x<=28) or x==31:
        X=OX+x*scale
        c.text((X-5,OY-22),str(x),font=fontsm,fill=(203,215,226))
        c.line((X,OY-3,X,OY),fill=(202,202,202))
for y in range(0,H,8):
    Y=OY+y*scale
    c.text((OX-33,Y-7),str(y),font=fontsm,fill=(203,215,226))
    c.line((OX-4,Y,OX,Y),fill=(202,202,202))
c.text((OX+110,OY-48),'X : COLUMN',font=fontsm,fill=(203,215,226))
c.text((OX-26,OY+H*scale+15),'32 columns x 128 rows = 4096 addressable pixels',font=fontsm,fill=(203,215,226))
# Large mini native silhouette repeated on right alongside zoom nearest
c.text((466,116),'OLED at 1:1',fill='white',font=font)
canvas.paste(im.convert('RGB').resize((32,128),Image.Resampling.NEAREST),(489,152))
c.rectangle((488,151,522,281),outline=(113,113,113))
c.text((460,306),'CLEAN 8x ZOOM',fill='white',font=font)
canvas.paste(im.convert('RGB').resize((32*8,128*8),Image.Resampling.NEAREST),(460,330))
canvas.save(P/'zero_two_pixel_ruler_preview.png')
# C raw horizontal row-major byte bitpacked (MSB first). Standard generic bitmap.
pixels=im.convert('1')
arr=[]
for y in range(H):
    for x in range(0,W,8):
        v=0
        for bit in range(8):
            if pixels.getpixel((x+bit,y)):v|=128>>bit
        arr.append(v)
with open(P/'zero_two_32x128_msb_rowmajor.h','w') as f:
    f.write('// TRUE 32x128 1-bit Zero Two portrait\n// 512 bytes: row-major, MSB leftmost, 4 bytes per row.\n// May require repacking for display driver framebuffer format.\n#pragma once\n#include <stdint.h>\n#define ZERO_TWO_WIDTH 32\n#define ZERO_TWO_HEIGHT 128\nstatic const uint8_t zero_two_bitmap[512] = {\n')
    for row in range(H):
        f.write('    '+ ', '.join('0x%02X'%v for v in arr[4*row:4*row+4])+',\n')
    f.write('};\n')
print('white',sum(bool(im.getpixel((x,y))) for y in range(H) for x in range(W)))
