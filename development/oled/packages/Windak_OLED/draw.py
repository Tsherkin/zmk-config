from PIL import Image, ImageDraw
from pathlib import Path
import math, zipfile
p=Path('/workspace/scratch/9a53b6f741b3/windak')
font={'W':['10001','10001','10101','10101','01010'],'I':['111','010','010','010','111'],'N':['1001','1101','1011','1001','1001'],'D':['1110','1001','1001','1001','1110'],'A':['0110','1001','1111','1001','1001'],'K':['1001','1010','1100','1010','1001']}
def word(d):
 x=1
 for c in 'WINDAK':
  for y,row in enumerate(font[c]):
   for xx,v in enumerate(row):
    if v=='1':d.point((x+xx,y+8),fill=1)
  x+=len(font[c][0])+1

def frame(n):
 im=Image.new('1',(32,128));d=ImageDraw.Draw(im);word(d)
 d.line((2,18,29,18),fill=1)
 # cable travels through the guide pulleys into a take-up reel
 d.line([(25,24),(25,37),(8,49),(8,62),(15,69)],fill=1)
 for x,y in [(25,36),(8,49)]:
  d.ellipse((x-3,y-3,x+3,y+3),outline=1);d.point((x,y),fill=1)
 d.line((3,27,3,35),fill=1);d.line((1,33,3,35,5,33),fill=1)
 d.ellipse((2,64,29,91),outline=1);d.ellipse((5,67,26,88),outline=1)
 # winding, hub and rotating spokes
 d.ellipse((8,70,23,85),outline=1);d.ellipse((12,74,19,81),outline=1)
 for a in range(0,360,90):
  t=math.radians(a+n*15)
  d.line((round(15.5+5*math.cos(t)),round(77.5+5*math.sin(t)),round(15.5+10*math.cos(t)),round(77.5+10*math.sin(t))),fill=1)
 d.rectangle((14,76,17,79),fill=1)
 d.line((9,91,6,100,25,100,22,91),fill=1);d.rectangle((3,101,28,104),outline=1)
 d.line((2,111,29,111),fill=1)
 for x in range(3,29,5):d.rectangle((x,118,x+1,120),fill=1)
 return im
im=frame(0);im.save(p/'windak_32x128.png')
im.rotate(90,expand=True).save(p/'windak_128x32_ccw.png')
im.rotate(-90,expand=True).save(p/'windak_128x32_cw.png')
frames=[frame(n).convert('P') for n in range(6)]
frames[0].save(p/'windak_winding_32x128.gif',save_all=True,append_images=frames[1:],duration=140,loop=0,optimize=False)
im.resize((192,768),Image.Resampling.NEAREST).save(p/'windak_preview.png')
# Editable SVG pixel source.
rects=''.join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y in range(128) for x in range(32) if im.getpixel((x,y)))
(p/'windak_32x128.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="32" height="128" viewBox="0 0 32 128" shape-rendering="crispEdges"><rect width="32" height="128" fill="black"/><g fill="white">'+rects+'</g></svg>')
assert im.size==(32,128) and im.mode=='1'
with zipfile.ZipFile(p/'Windak_OLED.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in p.iterdir():
  if f.suffix in ['.png','.gif','.svg']:z.write(f,f.name)
print('Created exact 32x128 1-bit wallpaper, rotated files, animation and preview.')
