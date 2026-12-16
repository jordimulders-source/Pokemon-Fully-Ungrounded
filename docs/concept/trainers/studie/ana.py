from PIL import Image,ImageDraw;import glob,os,sys,collections
EXC='colress ghetsis zinzolin shadow_triad neo_plasma_grunt_f neo_plasma_grunt_m champion_cynthia champion_blue mustard petrel rood zinnia mimikyu kecleon guest_burglar guest_ditto red leaf oak boss_giovanni brock none birch_ex'.split()
fs=[f for f in sorted(glob.glob('*.png')) if '_frlg' not in f and f[:-4] not in EXC]
rows=[]
for f in fs:
  im=Image.open(f);p=im.getpalette();px=im.load()
  W,H=im.size;used=collections.Counter(px[x,y] for y in range(H) for x in range(W) if px[x,y]!=0)
  xs=[x for y in range(H) for x in range(W) if px[x,y]];ys=[y for y in range(H) for x in range(W) if px[x,y]]
  bb=(min(xs),min(ys),max(xs),max(ys))
  bottom=sum(1 for x in range(W) if px[x,H-1])
  lum=lambda i:0.3*p[3*i]+0.59*p[3*i+1]+0.11*p[3*i+2]
  dark=min(used,key=lum); 
  # outline share: border pixels colors
  border=collections.Counter()
  for y in range(H):
    for x in range(W):
      if px[x,y] and any(not(0<=x+dx<W and 0<=y+dy<H) or px[x+dx,y+dy]==0 for dx,dy in((1,0),(-1,0),(0,1),(0,-1))): border[px[x,y]]+=1
  bc=border.most_common(1)[0][0]
  cx=(sum(xs)/len(xs))
  rows.append((f[:-4],len(used),bb,bb[2]-bb[0]+1,bb[3]-bb[1]+1,bottom,tuple(p[3*dark:3*dark+3]),tuple(p[3*bc:3*bc+3]),round(border[bc]/sum(border.values()),2),round(cx,1),len(xs)))
for r in rows: print(*r,sep='\t')
import statistics as s
print('N',len(rows),'kleuren med',s.median(r[1] for r in rows),'w med',s.median(r[3] for r in rows),'h med',s.median(r[4] for r in rows),'cut',sum(1 for r in rows if r[5]>0),'cx',s.median(r[9] for r in rows),'px',s.median(r[10] for r in rows))
# sheet
sc=3;cols=8;cw=64*sc+8;ch=64*sc+20
sh=Image.new('RGB',(cols*cw,((len(fs)+cols-1)//cols)*ch),(255,255,255));d=ImageDraw.Draw(sh)
for i,f in enumerate(fs):
  im=Image.open(f).convert('RGBA');bg=Image.new('RGBA',im.size,(200,220,200,255));bg.alpha_composite(Image.open(f).convert('RGBA') if False else im)
  # transparency index 0
  im2=Image.open(f);t=im2.copy().convert('RGB');m=Image.eval(im2.point(lambda v:0 if v==0 else 255),lambda v:v).convert('L')
  base=Image.new('RGB',im2.size,(230,236,230));base.paste(t,mask=m)
  sh.paste(base.resize((64*sc,64*sc),Image.NEAREST),((i%cols)*cw+4,(i//cols)*ch+16));d.text(((i%cols)*cw+4,(i//cols)*ch+2),f[:-4],fill=0)
sh.save(sys.argv[1])
