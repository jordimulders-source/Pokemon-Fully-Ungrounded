from PIL import Image
import re,subprocess,io
R='/home/user/Pokemon-Fully-Ungrounded/';I=R+'graphics/items/'
T='normal fighting flying poison ground rock bug ghost steel fire water grass electric psychic ice dragon dark fairy cosmic'.split()
def pal(t):return [tuple(map(int,l.split())) for l in open(I+f'icon_palettes/{t}_tm_hm.pal').read().splitlines()[3:19]]
k={a.lower():tuple(map(int,b.split(','))) for a,b in re.findall(r'\[TYPE_(\w+)\] = \{(\d+, \d+, \d+)\}',open(R+'src/data/fu_battle_ui_types.h').read())}
mix=lambda a,b,t:tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def eigen(t):
    p=pal(t);c=k[t];w=(255,255,255);d=mix(c,(24,16,56),.18)
    for i,f in zip((3,4,5,6,7,8),(.80,.66,.5,.34,.18,.04)):p[i]=mix(c,w,f)
    p[9]=d;p[13]=w;p[14]=mix(c,w,.9);return p
def origineel(n):
    # 162832b03 heeft deze bestanden nooit gewijzigd, dus altijd vanaf de geschiedenis
    return Image.open(io.BytesIO(subprocess.check_output(['git','show','162832b03:graphics/items/icons/%s.png'%n],cwd=R)))
def rand(n):
    im=origineel(n);d=im.load();o=im.copy();q=o.load()
    leeg=lambda x,y:not(0<=x<24 and 0<=y<24) or d[x,y]==0
    buiten={(0,0)};st=[(0,0)]
    while st:
        x,y=st.pop()
        for a,b in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0<=a<24 and 0<=b<24 and (a,b) not in buiten and d[a,b]==0:buiten.add((a,b));st.append((a,b))
    for y in range(24):
        for x in range(24):
            bij=any((x+a,y+b) in buiten for a,b in((1,0),(-1,0),(0,1),(0,-1)))
            if d[x,y]==11:q[x,y]=0 if bij else 1
            elif d[x,y]==15:q[x,y]=1
    return o
if __name__=='__main__':
    oud={n:origineel(n) for n in('tm','hm')};nw={n:rand(n) for n in('tm','hm')}
    v=Image.new('RGB',(19*28+4,6*32+2),(8,8,24))
    for r,(im,f) in enumerate([(oud,pal),(nw,pal),(nw,eigen)]):
        for h,n in enumerate(('tm','hm')):
            d=im[n].load()
            for i,t in enumerate(T):
                p=f(t);X=2+i*28;Y=2+(r*2+h)*32
                v.paste((24,27,43) if i%4 else (91,55,122),(X,Y,X+27,Y+29))
                for y in range(24):
                    for x in range(24):
                        if d[x,y]:v.putpixel((X+1+x,Y+2+y),p[d[x,y]])
    v.resize((v.width*3,v.height*3),0).save(S+'/tm2.png' if (S:='/tmp/claude-0/s/779156571552/scratchpad') else 0)
    for n in nw:nw[n].save(I+f'icons/{n}.png',bits=4)
