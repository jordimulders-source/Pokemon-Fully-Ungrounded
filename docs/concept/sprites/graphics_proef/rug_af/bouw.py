# Rugsprites uit de werkbank (status af) -> 64x64 in het frontpalet, onderkant op y 63.
# python3 bouw.py (vanuit rug_af). Invoer: gemini/<stam>.png (Jordi's goedgekeurde Gemini-beeld),
# nat/<stam>.png (gereedschap/natief.py). Uit: <stam>.png (geindexeerd, kleur 0 transparant) + 8x/<stam>.png.
import re, numpy as np
from PIL import Image
from scipy import ndimage
SP='../../'
NAMEN=open('../../../NAMEN.md').read()
KNIP={'purrpillar':46,'bootoo':46,'singulord':54,'errorlog':37,'missingraph':36,'capybarrel':38,'dundragoon':43,'hummlet':39,'baltoy_regional':48,'oddish_regional':42,'glyptot':27,'harvestilt':47,'rufflet_regional':43,'yakuray':56,'hitmonlee_regional':54,'cosmodome':36,'hexpress':51}   # Jordi: purrpillar "degene waar het meest is geknipt"; 19 dec middag: bootoo 46, pitaleap 38, pyrowyrm 46; blasphlamous halverwege de staartvlam (vlam y 39-48 in nat, knip na y 44); picaraio tot halverwege het donderschokje (geel y 48-56 in nat, knip na y 52); singulord halverwege de buik (romp y 33-53 in nat, knip na y 43); errorlog halverwege de glitch-pixelarm (arm y 34-62 in nat, knip na y 53, Jordi: "errorlog 53"); missingraph 8 px onder de nek (nek y 36, knip na y 44, Jordi: "missingraph 8"); 20 dec: shuppetto 46, dundragoon 43, alphyena 43, bibuilder 42 (Jordi); lunacrim 36, dustly 41 (Jordi); hummlet 39, glyptot 39 (A/B-proef, Jordi: "hummlet en glyptot prima"); cuyby 54, baltoy_regional 48, oddish_regional 42 (in een gevecht gekozen, Jordi: "cuyby en baltoy de 2e en oddish de 4e"); zijkant vrij door knippen: glyptot 27 ("glyptot de rechtse"), harvestilt 47, rufflet_regional 43 ("de rest prima zo na het knippen"); krassault ongeknipt ("krassault de eerste"); yakuray 56, hitmonlee_regional 54, cosmodome 36 ("alle drie de meest linkse geknipte versies zijn goed"); 20 dec avond: nieuwe Gemini-beelden (hele breedte) voor o.a. picaraio, bibuilder, lunacrim, dustly, shuppetto, pitaleap: hun oude KNIP vervalt, oude beelden in gemini/oud + nat/oud; 21 dec: hexpress 50 (Jordi: "hexpress knipvariant no 2", niet zweven boven het tekstvak); 21 dec: hexpress 51 = zelfde onderkant als 50 na herstel natief.py (bovenste rij terug)
GEEN_GATEN={'globsnail','sputnot','orbiwatch','lotad_gaucho'}   # ingesloten zuiver wit is hier lijf (glimlicht in de bol), geen gat
WIT={}   # achtergrond = zuiver wit (min > 251); lijfwit van Gemini is gebroken wit (236-250). Was 225: wit van het lijf viel weg (19 dec)
SOORTEN=sys_args=None
import sys
SPIEGEL={'staryu_regional'}   # horizontaal gespiegeld vóór de bouw (Jordi 19 dec: "orbiwatch gespiegeld keur ik goed"); orbiwatch 21 dec eruit: nieuw beeld, niet spiegelen (Jordi: "De panelen zijn verkeerd om, maar prima")
HAND={'stellet','blasphlamous','cholucha','rowmate','capybarrel','hoatoxin'}   # met de hand gerepareerd na bouw (Jordi 19 dec: rietje in de kop van de kano weg, oog zwart met witte pupil); alleen opnieuw bouwen als je het expliciet noemt; claydol_regional: handversie afgekeurd (Jordi 20 dec), nieuwe Gemini-versie gebruikt; kunturay: witte gaatjes tussen de veerpunten transparant, regicosmo: lichte pixels in de planeetrand donker (kleurfix, 20 dec); volugo: nat/volugo.png is de handcollage (kop uit gemini/volugo_kop.png op gemini/volugo.png), gewoon opnieuw te bouwen; cholucha: oog met de hand uit de front gespiegeld (Jordi 21 dec: "Op het oog na is die goed, kan jij dat aanpassen"); blasphlamous: staarteind (krul + vlam) gespiegeld uit de front overgenomen, front x49-59 y34-53 naar rug x=61-x, y+6 (Jordi 21 dec: "ja met spiegelen is blasphlamous goed"; de eerdere verschuiving van de vlam gaf geen verschil); regicosmo 21 dec: nieuw Gemini-beeld, middenstuk (de bol) vervangen door de ronde bol uit de front zonder ogen (Jordi: "het middenstuk is niet rond. Kan je dat niet fixen met wat handig copy paste werk?"); stellet 21 dec: mond rechtgezet, (51,30) weg en (54,31) donker (Jordi: "Alleen de mond is teveel een lach nu, licht fixen"); regicosmo 21 dec laat: nieuw beeld met voeten, gewoon omgezet, uit HAND
soorten=sys.argv[1:] or sorted(f[:-4] for f in __import__('os').listdir('nat') if f[:-4] not in HAND)
def bouw(s,nat='nat/%s.png',uit='%s.png',acht='8x/%s.png',knip=True,midden=False):
    nat,uit,acht=(p.replace('%s',s) for p in (nat,uit,acht))
    f=re.findall(r'`([^`]+af/'+s+r'\.png)`',NAMEN)[0]
    fr=Image.open(SP+f)
    if fr.mode!='P': fr=fr.quantize(16)
    pal=fr.getpalette()[:48]; front=np.array(fr)
    used=sorted(set(np.unique(front))-{0})
    a=np.array(Image.open(nat).convert('RGB')).astype(int)
    if s in SPIEGEL: a=a[:,::-1]
    wit=a.min(2)>WIT.get(s,251)
    # achtergrond = wit dat de rand raakt + ingesloten witte gaten groter dan 8 px (tussen poten e.d.)
    lab,n=ndimage.label(wit); bg=np.zeros_like(wit)
    for k in range(1,n+1):
        m=lab==k; ys,xs=np.where(m)
        if ys.min()==0 or xs.min()==0 or ys.max()==a.shape[0]-1 or xs.max()==a.shape[1]-1 or (m.sum()>8 and s not in GEEN_GATEN): bg|=m
    P=np.array(pal).reshape(-1,3)[used]
    idx=np.array(used)[((a[:,:,None,:]-P[None,None])**2).sum(3).argmin(2)]; idx[bg]=0
    # losse snippers (< 6 px) weg
    lab,n=ndimage.label(idx>0,structure=np.ones((3,3)))
    if n>1:
        sz=ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
        for k in range(1,n+1):
            if sz[k-1]<6: idx[lab==k]=0
    ys,xs=np.where(idx>0)
    k=knip if type(knip) is int else (KNIP.get(s) if knip else None)   # knip=getal: zoveel rijen houden (proef)
    if k: idx[ys.min()+k:]=0; ys,xs=np.where(idx>0)
    dy=63-ys.max(); dx=0
    if midden or xs.min()<0 or xs.max()>63: dx=(64-(xs.max()-xs.min()+1))//2-xs.min()
    out=np.zeros((64,64),int)
    for y,x in zip(ys,xs):
        if 0<=y+dy<64 and 0<=x+dx<64: out[y+dy,x+dx]=idx[y,x]
    im=Image.fromarray(out.astype('uint8'),'P'); im.putpalette(pal+[0]*(768-len(pal))); im.save(uit,transparency=0)
    p=list(pal); p[0:3]=[255,255,255]; v=Image.fromarray(out.astype('uint8'),'P'); v.putpalette(p+[0]*(768-len(p)))
    __import__('os').makedirs(__import__('os').path.dirname(acht) or '.',exist_ok=True); v.convert('RGB').resize((512,512),Image.NEAREST).save(acht)
    print(s,'kleuren',len(set(np.unique(out))-{0}),'bbox y',ys.min()+dy,'-',63,'x',xs.min()+dx,'-',xs.max()+dx)
    return out

if __name__=='__main__':
    for s in soorten: bouw(s)
