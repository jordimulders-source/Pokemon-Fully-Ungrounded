from PIL import Image, ImageDraw, ImageFont
import sys, os
OUT=os.path.abspath(sys.argv[1]); R0=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../.."))+"/"
os.chdir(R0+"docs/concept/sprites")
S=3; C=6
# Bron: docs/concept/NAMEN.md (de enige naamlijst); daar soorten toevoegen of hernoemen.
SECTIES=[]
for r in open(R0+"docs/concept/NAMEN.md",encoding="utf-8"):
    if r.startswith("## "): SECTIES.append((r[3:].rsplit(" (",1)[0].strip(),[]))
    elif SECTIES and r.startswith("| ") and not r.startswith("| Naam"):
        c=[x.strip() for x in r.strip().strip("|").split("|")]
        SECTIES[-1][1].append((c[3].strip("`"),c[0],"/".join({"fighting":"fight"}.get(t,t) for t in c[1].lower().split("/"))))
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR=F.replace("-Bold","")
ft=ImageFont.truetype(F,36); fn=ImageFont.truetype(F,19); fy=ImageFont.truetype(FR,16)
def icon(t):
    eigen=R0+f"docs/concept/sprites/showcase/types/{t}.png"  # nieuwe types (Cosmic) die nog niet in graphics/types staan
    i=Image.open(eigen if os.path.exists(eigen) else R0+f"graphics/types/{t}.png"); a=i.convert("RGBA")
    if i.mode=="P":
        px=i.load(); ap=a.load()
        for y in range(i.height):
            for x in range(i.width):
                if px[x,y]==0: ap[x,y]=(0,0,0,0)
    return a.resize((a.width*3,a.height*3),Image.NEAREST)
cw=64*S+28; ch=64*S+92; top=95; pad=28; kop=58
W=pad*2+C*cw; H=top+sum(kop+((len(it)+C-1)//C)*ch for _,it in SECTIES)+pad+24
img=Image.new("RGB",(W,H),(246,242,233)); d=ImageDraw.Draw(img)
d.text((pad,28),"Pokémon Fully Ungrounded — nieuwe Pokémon (frontsprites af)",font=ft,fill=(50,40,35))
fs=ImageFont.truetype(F,28); y0=top
for titel,items in SECTIES:
    d.text((pad,y0+12),f"{titel} ({len(items)})",font=fs,fill=(90,60,40)); d.line((pad,y0+50,W-pad,y0+50),fill=(200,185,165),width=2)
    y0+=kop
    for k,(p,n,t) in enumerate(items):
        s=Image.open(p).crop((0,0,64,64))
        if s.mode=="P":
            a=s.convert("RGBA"); px=s.load(); ap=a.load()
            for yy in range(64):
                for xx in range(64):
                    if px[xx,yy]==0: ap[xx,yy]=(0,0,0,0)
        else: a=s.convert("RGBA")
        a=a.resize((64*S,64*S),Image.NEAREST)
        x=pad+(k%C)*cw; y=y0+(k//C)*ch
        d.rounded_rectangle((x+4,y,x+cw-4,y+ch-12),14,fill=(255,253,248),outline=(220,212,198),width=2)
        img.paste(a,(x+14,y+6),a)
        f=fn; z=19
        while d.textlength(n,font=f)>cw-20 and z>11: z-=1; f=ImageFont.truetype(F,z)
        tw=d.textlength(n,font=f); d.text((x+(cw-tw)/2,y+64*S+10),n,font=f,fill=(40,35,30))
        ty=y+64*S+34
        if t=="?":
            tw=d.textlength("type open",font=fy); d.text((x+(cw-tw)/2,ty+12),"type open",font=fy,fill=(120,110,100))
        else:
            ic=[icon(z) for z in t.split("/")]; tot=sum(i.width for i in ic)+6*(len(ic)-1); ix=x+(cw-tot)//2
            for i in ic: img.paste(i,(ix,ty),i); ix+=i.width+6
    y0+=((len(items)+C-1)//C)*ch
d.text((pad,H-34),"Werknamen; rond tot ze ooit worden aangepast. Starterfasen 1–2 tonen het type van de lijn.",font=fy,fill=(140,130,120))
img.save(OUT)
