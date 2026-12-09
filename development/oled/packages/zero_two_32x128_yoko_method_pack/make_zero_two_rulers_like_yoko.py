# Adaptation of /mnt/data/make_yoko_rulers.py; same processing steps and order.
from PIL import Image, ImageDraw, ImageFont
import os, zipfile

OUT='/mnt/data/zero_two_oled'
os.makedirs(OUT,exist_ok=True)
src=Image.open('/mnt/data/a_wide_composite_technical_pixel_art_presentation.png').convert('RGB')
print('source',src.size)
fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
f_big=ImageFont.truetype(fontpath,18)
font=ImageFont.truetype(fontpath,13)
small=ImageFont.truetype(fontpath,12)
scale=8
marginL,marginT,marginR,marginB=72,65,18,48
W,H=32*scale,128*scale
results=[]
for name,box in [
    ('BASE',(126,156,444,944)),
    ('RAISE',(636,156,954,944)),
    ('SLEEP',(1147,156,1465,944)),
]:
    crop=src.crop(box).convert('L')
    # 1. Resample to exactly the physical display dimensions (same Lanczos downsampling as Yoko).
    # 2. Threshold to true monochrome (same threshold as Yoko).
    native=crop.resize((32,128),Image.Resampling.LANCZOS).point(lambda v:255 if v>=128 else 0).convert('1')
    native_path=f'{OUT}/zero_two_{name.lower()}_32x128.png'
    native.save(native_path)
    # 3. Nearest-neighbour 8x enlargement, same as Yoko.
    enlarged=native.convert('RGB').resize((W,H),Image.Resampling.NEAREST)
    bg=Image.new('RGB',(W+marginL+marginR,H+marginT+marginB),'#10131a')
    d=ImageDraw.Draw(bg)
    dx,dy=marginL,marginT
    bg.paste(enlarged,(dx,dy))
    # 4. Pixel-accurate rulers and grid: copy of Yoko parameters.
    for x in range(33):
        off=dx+x*scale
        major=x%4==0
        d.line([(off,dy),(off,dy+H)], fill='#4e6473' if major else '#2b3643',width=1)
        d.line([(off,dy-8 if major else dy-4),(off,dy-1)],fill='#c7e8e9' if major else '#617780',width=1)
    for y in range(129):
        off=dy+y*scale
        major=y%8==0
        d.line([(dx,off),(dx+W,off)],fill='#4e6473' if major else '#2b3643',width=1)
        d.line([(dx-8 if major else dx-4,off),(dx-1,off)],fill='#c7e8e9' if major else '#617780',width=1)
    d.rectangle((dx,dy,dx+W,dy+H),outline='#d9f2f0',width=2)
    for x in range(0,33,4):
        px=dx+x*scale
        t=str(x)
        tb=d.textbbox((0,0),t,font=font)
        d.text((px-(tb[2]-tb[0])/2,dy-27),t,font=font,fill='white',stroke_width=0)
    for y in list(range(0,129,8)):
        py=dy+y*scale
        t=str(y)
        tb=d.textbbox((0,0),t,font=font)
        d.text((dx-15-(tb[2]-tb[0]),py-7),t,font=font,fill='white')
    d.text((dx,8),f'{name}   •   32 × 128',font=f_big,fill='white')
    d.text((dx,dy+H+15),'1 square = 1 OLED pixel',font=small,fill='#b4c5ca')
    path=f'{OUT}/zero_two_{name.lower()}_32x128_ruler.png'
    bg.save(path)
    results.append((name,bg,path,native_path))

# 5. Compose the same side-by-side composite and ZIP.
sheet=Image.new('RGB',(sum(im.width for _,im,_,_ in results)+2*20,max(im.height for _,im,_,_ in results)),'#0e1117')
xx=0
for name,im,_,_ in results:
    sheet.paste(im,(xx,0));xx+=im.width+20
out=f'{OUT}/zero_two_three_32x128_pixel_rulers.png'
sheet.save(out)
zip_out=f'{OUT}/zero_two_32x128_yoko_method_pack.zip'
with zipfile.ZipFile(zip_out,'w',zipfile.ZIP_DEFLATED) as z:
    for _,_,a,b in results:
        z.write(a,os.path.basename(a));z.write(b,os.path.basename(b))
    z.write(out,os.path.basename(out))
    z.write(__file__,os.path.basename(__file__))
print('RESULT',out,sheet.size,zip_out)
for _,_,a,b in results:
    assert Image.open(b).size==(32,128)
    assert Image.open(b).mode=='1'
