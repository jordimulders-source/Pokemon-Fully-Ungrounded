// Zoekt en meet zalen voor gym 2, De Ontdooiers.  g++ -O2 -o zoek ontdooiers_zoek.cpp; ./zoek <zaal 1-3> <zaad> <seconden>  |  ./zoek meet < zaal.txt
// Eén regel voor iedereen in het ijs: ontdooid loopt hij rechtdoor tot iets hem tegenhoudt. Is dat een hendel, dan trekt een mens eraan; is dat een slee, dan duwt een Pokémon hem weg, ook rechtdoor tot iets hem
// tegenhoudt; een slee die in het water komt is een brug. Een trainer vecht eerst en loopt dan door. Een zwemmer ligt in het water: zijn schots is een brug zolang hij bevroren is.
// Kaart 13x9 (rij 0 = achter): . vloer  # hekje  ~ water  A-C poort dicht  a-c poort open  1-3 hendel  O kachel  S slee;  figuren apart: soort (P mens, M Pokémon, T trainer, Z zwemmer) x y richting(0 op,1 neer,2 links,3 rechts)
#pragma GCC diagnostic ignored "-Wmisleading-indentation"
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
#include <random>
#include <string>
#include <chrono>
using namespace std;
const int W=13,H=9,N=W*H; const int DX[4]={0,0,-1,1},DY[4]={-1,1,0,0}; const int KX=6,KY=7,GX=6,GY=0;      // plek voor de kachel, en de cel onder de uitgang
struct Fig{char s;int x,y,d;};
struct Zaal{char g[N];vector<Fig> f;int K;};
struct Stand{char g[N];int px[8],py[8];bool in[8];};                       // px: waar elke figuur nu staat
static inline int I(int x,int y){return y*W+x;}
static inline bool binnen(int x,int y){return x>=0&&y>=0&&x<W&&y<H;}
bool poortdicht(char c){return c>='A'&&c<='C';}
struct Uit{bool goed;bool won;};
int bezet(const Zaal&z,const Stand&s,int x,int y){for(size_t i=0;i<z.f.size();i++)if(s.px[i]==x&&s.py[i]==y)return i;return -1;}
bool vast(const Zaal&z,const Stand&s,int x,int y){                          // houdt dit een loper tegen?
    if(!binnen(x,y))return true; char c=s.g[I(x,y)]; if(!(c=='.'||(c>='a'&&c<='c')))return true; return bezet(z,s,x,y)>=0;}
static bool geenschots=false;
void vul(const Zaal&z,const Stand&s,int x,int y,bool*b){                     // waar kan de speler lopen; een bevroren zwemmer is een schots en dus begaanbaar
    memset(b,0,N); auto open=[&](int a,int c){ if(!binnen(a,c))return false; char q=s.g[I(a,c)]; int f=bezet(z,s,a,c); if(f>=0)return z.f[f].s=='Z'&&s.in[f]&&!geenschots; return q=='.'||(q>='a'&&q<='c');};
    if(!open(x,y))return; int q[N],n=0; q[n++]=I(x,y); b[q[0]]=1;
    for(int i=0;i<n;i++){int a=q[i]%W,c=q[i]/W; for(int d=0;d<4;d++){int u=a+DX[d],v=c+DY[d]; if(open(u,v)&&!b[I(u,v)]){b[I(u,v)]=1;q[n++]=I(u,v);}}}
}
struct Effect{int stap;bool hendel,slee,brug,sluit,open,niets;};
bool ontdooi(const Zaal&z,Stand&s,int i,Effect&e){                           // false = indeling ongeldig (poort op iemand)
    const Fig&f=z.f[i]; memset(&e,0,sizeof e); int x=f.x,y=f.y; s.in[i]=false; int u,v;
    while(true){ u=x+DX[f.d];v=y+DY[f.d]; bool st;
        if(f.s=='Z')st=!(binnen(u,v)&&s.g[I(u,v)]=='~'&&bezet(z,s,u,v)<0); else st=vast(z,s,u,v);
        if(st)break; x=u;y=v; s.px[i]=x;s.py[i]=y; e.stap++; }
    char c=binnen(u,v)?s.g[I(u,v)]:'#';
    if((f.s=='P'||f.s=='Z')&&c>='1'&&c<='3'){ e.hendel=true; char A='A'+c-'1',a='a'+c-'1';
        for(int k=0;k<N;k++)if(s.g[k]==A||s.g[k]==a){ if(bezet(z,s,k%W,k/W)>=0)return false; if(s.g[k]==A){s.g[k]=a;e.open=true;}else{s.g[k]=A;e.sluit=true;} } }
    if(f.s=='M'&&c=='S'){ int a=u,b=v; s.g[I(a,b)]='.';
        while(true){ int p=a+DX[f.d],q=b+DY[f.d]; if(binnen(p,q)&&s.g[I(p,q)]=='~'&&bezet(z,s,p,q)<0){a=p;b=q;e.brug=true;break;} if(vast(z,s,p,q))break; a=p;b=q;e.slee=true; }
        if(e.brug){s.g[I(a,b)]='.';e.slee=true;} else s.g[I(a,b)]='S'; }
    e.niets=!e.stap&&!e.hendel&&!e.slee; return true;}
Stand begin(const Zaal&z){Stand s;memcpy(s.g,z.g,N);for(size_t i=0;i<8;i++){s.px[i]=s.py[i]=-9;s.in[i]=false;}for(size_t i=0;i<z.f.size();i++){s.px[i]=z.f[i].x;s.py[i]=z.f[i].y;s.in[i]=true;}return s;}
struct Meet{bool ok;int L;int wins;int standen;double kans,poging,keuzes;vector<int> opl;int fout,echt;int tegen;int sets;int nodigT;int dood;int beginkeus;int nut;bool schots,zwemt;int dodehendel,dodeslee,sleeopl;};
struct Zoek{const Zaal*z;Meet m;vector<int> rij;double som_len;int fouten;vector<vector<int>> w;vector<char> gedaan;bool stuk;vector<vector<int>> winset;int effect[8];int trek[3];int duw;};
double loop(Zoek&k,const Stand&s,double p,int diep){                         // kans dat een willekeurige speler vanaf hier wint; telt ook standen
    const Zaal&z=*k.z; k.m.standen++; bool b[N]; vul(z,s,KX,KY,b); 
    if(b[I(GX,GY)]){ k.som_len+=p*diep; k.w.push_back(k.rij); return p; }
    if(diep>=z.K){k.som_len+=p*diep;return 0;}
    vector<int> kan; for(size_t i=0;i<z.f.size();i++)if(s.in[i]){ bool t=false; for(int d=0;d<4;d++){ if(d==z.f[i].d)continue; int x=z.f[i].x+DX[d],y=z.f[i].y+DY[d]; if(binnen(x,y)&&b[I(x,y)]){t=true;} } if(t)kan.push_back(i);}
    if(kan.empty()){k.som_len+=p*diep;return 0;}
    if(!diep)k.m.beginkeus=kan.size(); double r=0;
    for(int i:kan){ Stand t=s; Effect e; if(!ontdooi(z,t,i,e)){k.stuk=true;return 0;} if(!e.niets)k.effect[i]++; if(e.slee){ k.duw|=1<<diep; } if(e.hendel)k.trek[z.g[I(t.px[i]+DX[z.f[i].d],t.py[i]+DY[z.f[i].d])]-'1']++;
        bool c[N]; vul(z,t,KX,KY,c); if(!c[I(KX,KY)]){k.stuk=true;return 0;}
        for(int d=0;d<4;d++){ if(d==z.f[i].d)continue; int x=z.f[i].x+DX[d],y=z.f[i].y+DY[d]; if(binnen(x,y)&&b[I(x,y)]&&!c[I(x,y)]){ k.stuk=true; return 0; } }   // altijd terug naar de kachel (en nooit ingesloten of een schots onder je voeten weg)
        k.rij.push_back(i); r+=loop(k,t,p/kan.size(),diep+1); k.rij.pop_back(); if(k.stuk)return 0; }
    return r;}
Meet meet(const Zaal&z,bool diep=true){ Zoek k; k.z=&z; k.m=Meet(); k.som_len=0; k.stuk=false; memset(k.effect,0,sizeof k.effect); memset(k.trek,0,sizeof k.trek); k.duw=0; Stand s=begin(z); double p=loop(k,s,1,0); k.m.ok=!k.stuk&&!k.w.empty(); if(!k.m.ok)return k.m;
    k.m.wins=k.w.size(); k.m.kans=p; k.m.poging=k.som_len; sort(k.w.begin(),k.w.end(),[](const vector<int>&a,const vector<int>&b){return a.size()!=b.size()?a.size()<b.size():a<b;}); k.m.opl=k.w[0]; k.m.L=k.w[0].size(); k.m.keuzes=k.som_len/p;
    vector<vector<int>> q; for(auto v:k.w){sort(v.begin(),v.end());q.push_back(v);} sort(q.begin(),q.end()); q.erase(unique(q.begin(),q.end()),q.end()); k.m.sets=q.size();
    Stand t=s; for(int i:k.m.opl){ Effect e; bool b[N],c[N]; vul(z,t,KX,KY,b); ontdooi(z,t,i,e); vul(z,t,KX,KY,c); int minder=0; for(int j=0;j<N;j++)minder+=b[j]&&!c[j]; if(e.sluit||minder>2)k.m.tegen++; k.m.sleeopl+=e.slee; if(z.f[i].s=='T'){ k.m.nodigT++; } }
    for(size_t i=0;i<z.f.size();i++){ k.m.nut+=k.effect[i]>0; if(z.f[i].s=='Z'&&k.effect[i])k.m.zwemt=true; }
    for(int i=0;i<N;i++)if(z.g[i]>='1'&&z.g[i]<='3'&&!k.trek[z.g[i]-'1'])k.m.dodehendel++;
    if(diep){ for(char h='1';h<='3';h++){ Zaal q=z; bool ja=false; for(int i=0;i<N;i++)if(q.g[i]==h){q.g[i]='#';ja=true;} if(ja){Meet a=meet(q,false); if(a.ok&&a.wins==k.m.wins&&a.standen==k.m.standen)k.m.dodehendel++;} }
      for(size_t i=0;i<z.f.size();i++)if(z.f[i].s=='Z'){ geenschots=true; Meet a=meet(z,false); geenschots=false; if(!a.ok||a.L>k.m.L)k.m.schots=true; } }   // zonder deze schots kom je er niet: hij is echt een brug
    return k.m;}
void druk(const Zaal&z,const Meet&m){ printf("K %d  oplossing",z.K); for(int i:m.opl)printf(" %d%c",i,z.f[i].s); printf("  %swinnend %d (sets %d)  standen %d  willekeurig %.1f keuzes  begin %d  tegen %d  T nodig %d  schots %d\n",m.zwemt?"zwemt  ":"",m.wins,m.sets,m.standen,m.keuzes,m.beginkeus,m.tegen,m.nodigT,m.schots);
    for(int y=0;y<H;y++){ for(int x=0;x<W;x++){ int f=-1; for(size_t i=0;i<z.f.size();i++)if(z.f[i].x==x&&z.f[i].y==y)f=i; if(f>=0)printf("%d%c%c",f,z.f[f].s,"^v<>"[z.f[f].d]); else printf(" %c ",z.g[I(x,y)]); } puts(""); }
    printf("Z "); for(auto&f:z.f)printf("%c %d %d %d  ",f.s,f.x,f.y,f.d); printf("\nG "); fwrite(z.g,1,N,stdout); puts("\n"); }
// ---- indelingen maken: een dwarsbarrière (water of hekje) en rechte schotten, poorten, hendels, sleeën en figuren
mt19937 R; int r(int a,int b){return a+R()%(b-a+1);}
struct Bouw{int hr,ht;int vc[3],vt[3],va[3];int vo[3];vector<pair<int,char>> pt;vector<int> hd;vector<int> sl;vector<Fig> f;int K;};  // va: 0 onder de dwarsbarrière, 1 erboven; vo: opening (rij) of -1
bool maak(const Bouw&b,Zaal&z){ memset(z.g,'.',N); z.K=b.K; char t[2]={'#','~'};
    for(int x=0;x<W;x++)z.g[I(x,b.hr)]=t[b.ht];
    for(int i=0;i<3;i++)if(b.vc[i]>=0){ int y0=b.va[i]?0:b.hr+1,y1=b.va[i]?b.hr-1:H-1; if(!b.va[i]&&b.vc[i]>=4&&b.vc[i]<=8)return false; if(b.vc[i]==GX)return false; for(int y=y0;y<=y1;y++)z.g[I(b.vc[i],y)]=t[b.vt[i]]; if(b.vo[i]>=y0&&b.vo[i]<=y1)z.g[I(b.vc[i],b.vo[i])]='.'; }
    for(int y=5;y<=6;y++)for(int x=5;x<=7;x++)z.g[I(x,y)]='O'; if(b.hr>=4)return false;
    for(auto&p:b.pt){ char c=z.g[p.first]; if(c!='#'&&c!='~')return false; int x=p.first%W,y=p.first/W; bool h=x>0&&x<W-1&&strchr("#~",z.g[p.first-1])&&strchr("#~",z.g[p.first+1]); bool v=(y==0||z.g[p.first-W]=='#'||z.g[p.first-W]=='~')&&(y==H-1||z.g[p.first+W]=='#'||z.g[p.first+W]=='~'); if(c=='~')return false; if(!h&&!(v&&x>0&&x<W-1&&z.g[p.first-1]=='.'&&z.g[p.first+1]=='.'))return false; if(h&&!(y>0&&y<H-1&&z.g[p.first-W]=='.'&&z.g[p.first+W]=='.'))return false; z.g[p.first]=p.second; }
    for(size_t i=0;i<b.hd.size();i++){ char c=z.g[b.hd[i]]; if(c!='.'&&c!='#'&&!(c=='~'&&(b.hd[i]%W==0||b.hd[i]%W==W-1)))return false; if(b.hd[i]/W==4&&abs(b.hd[i]%W-6)<=1)return false; z.g[b.hd[i]]='1'+i; }
    for(int s:b.sl){ if(z.g[s]!='.'||(s/W==4&&abs(s%W-6)<=1))return false; z.g[s]='S'; }
    z.f=b.f; vector<pair<int,int>> d; if(z.g[I(GX,GY)]!='.'||z.g[I(KX,KY)]!='.')return false;
    for(auto&f:z.f){ char c=z.g[I(f.x,f.y)]; if(f.s=='Z'?c!='~':c!='.')return false; if((f.x==KX&&f.y>=KY)||(f.x==GX&&f.y==GY)||(f.x==KX&&f.y==H-1))return false; if(abs(f.x-KX)<=1&&(f.y==KY||f.y==4))return false; d.push_back({f.x,f.y});
        if(f.s=='Z'&&!((f.y==b.hr&&f.d>=2)||(f.y!=b.hr&&f.d<2)))return false;
        for(int k=0;k<4;k++){int x=f.x+DX[k],y=f.y+DY[k]; if(binnen(x,y)){char q=z.g[I(x,y)]; if((q>='A'&&q<='C')||(q>='a'&&q<='c'))return false; if(q>='1'&&q<='3'&&k>=2)return false; if(k<2&&q>='1'&&q<='3')return false; if(q=='S')return false; if(q=='O')return false;}} }
    for(int i=0;i<N;i++)if((z.g[i]>='1'&&z.g[i]<='3')||z.g[i]=='S')d.push_back({i%W,i/W});
    int nf=z.f.size(); for(size_t i=0;i<d.size();i++)for(size_t j=0;j<i;j++){ int a=abs(d[i].first-d[j].first),c=abs(d[i].second-d[j].second); if((int)j<nf&&(int)i<nf&&((a<=1&&c<=1)||(a==0&&c<=2)))return false; if(a+c==0)return false; if(((int)i>=nf)&&((int)j>=nf)&&a+c<=1)return false; }
    // bovenaan (rij 0) staat iedereen tegen de achterwand: hendels daar mogen, figuren ook
    for(char g='A';g<'A'+(int)b.hd.size();g++){ bool h=false; for(int i=0;i<N;i++)h|=z.g[i]==g||z.g[i]==g+32; if(!h)return false; }
    for(auto&p:b.pt)if((p.second&~32)-'A'>=(int)b.hd.size())return false;
    return true;}
Bouw willekeurig(int zaal){ Bouw b; b.hr=r(2,3); b.ht=zaal==1?1:r(0,2)>0; for(int i=0;i<3;i++){b.vc[i]=-1;b.vt[i]=0;b.va[i]=0;b.vo[i]=-1;} int nv=zaal==1?1:r(1,3); for(int i=0;i<nv;i++){b.vc[i]=r(2,W-3);b.vt[i]=r(0,3)==0;b.va[i]=r(0,1);b.vo[i]=r(0,3)?r(0,H-1):-1;}
    int nh=zaal==1?1:r(1,3); for(int i=0;i<nh;i++){b.hd.push_back(r(0,N-1)); b.pt.push_back({r(0,N-1),(char)((r(0,2)?'A':'a')+i)}); if(zaal>1&&r(0,1))b.pt.push_back({r(0,N-1),(char)((r(0,1)?'A':'a')+i)});}
    int ns=zaal==1?1:r(1,2); for(int i=0;i<ns;i++)b.sl.push_back(r(0,N-1));
    int nf=zaal==1?3:zaal==2?r(5,6):7; for(int i=0;i<nf;i++){ Fig f; f.s=zaal==1?"PMT"[i]:i==0?'T':"PPMMZT"[r(0,5)]; f.x=r(0,W-1);f.y=r(0,H-1);f.d=r(0,3); b.f.push_back(f);} if(zaal>1)b.f[1].s='Z'; b.K=zaal==1?2:zaal==2?3:4; return b;}
void muteer(Bouw&b,int zaal){ int n=r(1,2); while(n--)switch(r(0,9)){ case 0:b.hr=r(2,3);if(zaal>1)b.ht=r(0,2)>0;break; case 1:{int i=r(0,zaal==1?0:2);if(r(0,3)==0&&zaal>1)b.vc[i]=-1;else{b.vc[i]=r(2,W-3);b.vt[i]=r(0,3)==0;b.va[i]=r(0,1);b.vo[i]=r(0,3)?r(0,H-1):-1;}break;}
    case 2:case 3:{if(b.pt.empty())break;auto&p=b.pt[r(0,b.pt.size()-1)]; if(r(0,3)==0)p.second^=32; else p.first=r(0,N-1); break;} case 4:b.hd[r(0,b.hd.size()-1)]=r(0,N-1);break; case 5:b.sl[r(0,b.sl.size()-1)]=r(0,N-1);break;
    default:{Fig&f=b.f[r(0,b.f.size()-1)]; int q=r(0,9); if(q<3)f.d=r(0,3); else if(q<8){f.x=r(0,W-1);f.y=r(0,H-1);} else if(zaal>1&&&f!=&b.f[0]&&!(&f==&b.f[1]))f.s="PPMMZT"[r(0,5)]; } } }
double doel(const Zaal&z,const Meet&m,int zaal){ if(!m.ok)return -1e9; int nt=0,nz=0,nm=0; for(auto&f:z.f){nt+=f.s=='T';nz+=f.s=='Z';nm+=f.s=='M';}
    double w=zaal==1?9:zaal==2?48:130; double s=-fabs(log(m.keuzes/w))*8; s-=abs(m.L-z.K)*20; s-=(m.sets-1)*4+max(0,m.wins-2)*1.5; s-=(int)(z.f.size()-m.nut)*6; s+=min(m.beginkeus,(int)z.f.size())*.8;
    if(zaal>1){ s+=min(m.tegen,2)*4; if(m.nodigT!=1)s-=14; s-=abs(nt-(zaal==2?1:2))*8; s+=(m.schots&&m.zwemt)*(zaal==2?24:4);      /* een schots die je ook echt kunt verspelen */ if(nz>1)s-=4*(nz-1); if(zaal==2&&m.schots&&nz)s+=2; s-=m.dodehendel*8; s+=min(m.sleeopl,2)*5; int ns=0; for(int i=0;i<N;i++)ns+=z.g[i]=='S'; s-=max(0,ns-max(1,m.sleeopl))*3; int np=0; for(int i=0;i<N;i++)np+=(z.g[i]>='A'&&z.g[i]<='C')||(z.g[i]>='a'&&z.g[i]<='c'); s-=max(0,np-2)*3; if(m.sleeopl<(zaal==2?1:2))s-=6; s-=abs(nm-2)*2; int hs=0; for(int i:m.opl)hs|=z.f[i].s=='P'?1:z.f[i].s=='M'?2:z.f[i].s=='Z'?4:0; if(!(hs&5))s-=4; s+=__builtin_popcount(hs)*2; }
    else if(m.nodigT)s-=20; return s;}
int main(int c,char**v){ setvbuf(stdout,0,_IOLBF,0);
    if(!strcmp(v[1],"meet")){ char l[4096]; Zaal z; z.K=atoi(v[2]); while(fgets(l,4096,stdin)){ if(l[0]=='Z'){char*p=l+1;z.f.clear();Fig f;int n;while(sscanf(p," %c %d %d %d%n",&f.s,&f.x,&f.y,&f.d,&n)==4){z.f.push_back(f);p+=n;}} if(l[0]=='G'){memcpy(z.g,l+2,N);Meet m=meet(z); if(!m.ok)puts("ONGELDIG"); druk(z,m);} } return 0; }
    int zaal=atoi(v[1]); R.seed(atoi(v[2])); double sec=atof(v[3]); auto t0=chrono::steady_clock::now(); auto tijd=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; long gem=0; vector<pair<double,Zaal>> top;
    while(tijd()<sec){ Bouw b; Zaal z; int n=0; do b=willekeurig(zaal); while(!maak(b,z)&&++n<200000&&tijd()<sec); Meet m=meet(z); double s=doel(z,m,zaal); double T=6;
        for(int i=0;i<60000&&tijd()<sec;i++){ Bouw b2=b; muteer(b2,zaal); Zaal z2; if(!maak(b2,z2))continue; Meet m2=meet(z2); gem++; double s2=doel(z2,m2,zaal); T=6*(1-i/60000.)+.05; if(s2>=s||(s2>-1e8&&exp((s2-s)/T)>r(0,9999)/1e4)){b=b2;z=z2;m=m2;s=s2;} }
        if(s>-1e8){ top.push_back({s,z}); sort(top.begin(),top.end(),[](const pair<double,Zaal>&a,const pair<double,Zaal>&b){return a.first>b.first;}); if(top.size()>4)top.pop_back(); } }
    printf("gemeten %ld\n",gem); for(auto&t:top){printf("score %.1f  ",t.first);druk(t.second,meet(t.second));} }
