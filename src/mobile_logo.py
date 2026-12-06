# لوگوی حسابداری موبایل پیمان: برش کاشی و ساخت نسخه‌های وب
import pathlib
from PIL import Image, ImageDraw
ROOT=pathlib.Path(__file__).resolve().parent.parent
im=Image.open(ROOT/'src/mobile-logo-original.png').convert('RGB')
sat=im.convert('HSV').split()[1].point(lambda v:255 if v>140 else 0)
bb=sat.getbbox(); print(bb)
im=im.crop(bb).convert('RGBA'); W,H=im.size; S=4
m=Image.new('L',(W*S,H*S),0)
ImageDraw.Draw(m).rounded_rectangle([0,0,W*S-1,H*S-1],radius=int(min(W,H)*0.2)*S,fill=255)
im.putalpha(m.resize((W,H),Image.LANCZOS))
sq=max(W,H); c=Image.new('RGBA',(sq,sq),(0,0,0,0)); c.paste(im,((sq-W)//2,(sq-H)//2)); im=c
A=ROOT/'dist/assets'
for s in (96,640): im.resize((s,s),Image.LANCZOS).save(A/f'mobile-{s}.webp',quality=88,method=6)
im.resize((64,64),Image.LANCZOS).save(A/'mobile-favicon.png',optimize=True)
