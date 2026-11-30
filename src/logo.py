import pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
from PIL import Image, ImageDraw, ImageFont
im=Image.open(ROOT/'src/logo-original.png').convert('RGBA')
# crop the rounded tile and drop the black corners
w,h=im.size
bb=im.convert('RGB').point(lambda v:255 if v>45 else 0).getbbox()
print(bb)
im=im.crop(bb); W,H=im.size; S=4
m=Image.new('L',(W*S,H*S),0)
ImageDraw.Draw(m).rounded_rectangle([3*S,3*S,(W-3)*S,(H-3)*S],radius=int(W*0.185)*S,fill=255)
im.putalpha(m.resize((W,H),Image.LANCZOS))
a=str(ROOT/'dist/assets')+'/'
for s in (96,640): im.resize((s,s),Image.LANCZOS).save(a+f'logo-{s}.webp',quality=88,method=6)
im.resize((64,64),Image.LANCZOS).save(a+'favicon.png',optimize=True)
im.resize((180,180),Image.LANCZOS).save(a+'apple-touch-icon.png',optimize=True)
og=Image.new('RGB',(1200,630),(4,32,37))
t=im.resize((520,520),Image.LANCZOS); og.paste(t,(340,55),t); og.save(a+'og.jpg',quality=88)
