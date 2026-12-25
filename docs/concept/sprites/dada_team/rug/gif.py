"""Worp in gametempo (60 beelden/s, sAnimCmd_Hoenn) als bondgenoot naast een protagonist: speler x 32, bondgenoot x 90 (battle_controller_player*.c)."""
from PIL import Image
D='docs/concept/sprites/dada_team/rug/'; BG=(152,208,160)
def vak(p,k):
    i=Image.open(p); m=i.point(lambda v:255 if v else 0,'L'); b=(0,64*k,64,64*k+64); return i.convert('RGB').crop(b),m.crop(b)
S=[(3,900),(0,267),(1,100),(2,267),(0,100),(3,833)]; G=[]
for f,_ in S:
    V=Image.new('RGB',(300,66),BG)
    for w,n in enumerate(('achterstevoren','laten_vallen')):
        for x,p in ((58,D+n+'_64.png'),(0,'docs/concept/sprites/protagonist/af/m3_rug.png')):
            a,m=vak(p,f); V.paste(a,(w*150+x+8,2),m)
    G.append(V.resize((1200,264),0))
G[0].save(D+'worp_r1.gif',save_all=True,append_images=G[1:],duration=[t for _,t in S],loop=0); G[3].save('/tmp/claude-0/s/938552979186/scratchpad/g.png')
