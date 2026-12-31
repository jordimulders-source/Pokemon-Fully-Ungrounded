// Zoekt en bewijst zalen voor gym 5 (Poison), De Veelvraat. Dezelfde regels als src/gym_veelvraat.c en veelvraat.py.
//   g++ -O2 -o z veelvraat_zoek.cpp && ./z zoek <1|2|3> <seed> <seconden>   of   ./z test < zaal.txt  (9 regels van 13 tekens)
// . vloer  # wand  K kier (alleen Gulpin, alleen leeg)  A-C poort  a-c drukplaat  G gat (alleen dicht met Gulpin met twee dingen erin)  V vat of trainer (past allebei in Gulpin)
// Gulpin loopt achter je aan of wacht. Slikken: het ding voor je neus. Spugen: jij, Gulpin en een vrije cel op een rij.
// Kier: hij loopt rechtdoor tot iets hem tegenhoudt, en is dat eetbaar dan eet hij het op; met iets erin kan hij niet terug, wel spugen.
// Een poort is open zolang zijn plaat gewicht heeft (een vat, of Gulpin met iets erin), of zolang er iets in de poort staat.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <unordered_map>
#include <algorithm>
#include <string>
#include <ctime>
#include <random>
#include <bitset>
#include <array>
using namespace std; typedef unsigned long long u64;
const int B=13,H=9,N=B*H; const int D[4]={-B,B,-1,1}; enum{VOLG,WACHT,VER};
struct Zaal{char g[N+1];};
struct St{unsigned char p,g,m,n; unsigned char it[4]; bool op(int c)const{for(int i=0;i<4;i++)if(it[i]==c)return 1;return 0;}};
static u64 sl(const St&s){u64 k=s.p|s.g<<7|s.m<<14|s.n<<16;for(int i=0;i<4;i++)k|=(u64)s.it[i]<<(20+8*i);return k;}
static bool buur(int c,int d,int&r){int x=c%B,y=c/B;if(d==0)y--;if(d==1)y++;if(d==2)x--;if(d==3)x++;if(x<0||y<0||x>=B||y>=H)return 0;r=y*B+x;return 1;}
struct Spel{const Zaal&z;int plaat[3];Spel(const Zaal&q):z(q){for(int k=0;k<3;k++){plaat[k]=-1;for(int i=0;i<N;i++)if(z.g[i]=='a'+k)plaat[k]=i;}}
 bool open(const St&s,int c)const{int k=z.g[c]-'A',q=plaat[k];return q>=0&&(s.op(q)||(s.g==q&&s.n))||s.p==c||s.g==c||s.op(c);}
 bool vloer(const St&s,int c)const{char t=z.g[c];return t=='.'||(t>='a'&&t<='c')||(t>='A'&&t<='C'&&open(s,c));}
 static void orde(St&s){sort(s.it,s.it+4);}
 // actie: 0-3 lopen, 4-7 A-knop die kant op, 8-11 wachten/meekomen die kant op. geeft kosten (0 lopen, 1 handeling) of -1
 int doe(St&s,int a)const{int d=a&3,c,c2;if(!buur(s.p,d,c))return -1;
  if(a<4){if(c==s.g){if(s.m==VOLG){if(z.g[c]=='G'){s.p=c;return 0;}swap(s.p,s.g);return 0;}return -1;}
   if(s.op(c)||!vloer(s,c))return -1; int o=s.p;s.p=c;if(s.m==VOLG)s.g=o;return 0;}
  if(a>=8){if(c!=s.g||s.m==VER&&0)return -1;if(z.g[c]=='G')return -1;s.m=s.m==VOLG?WACHT:VOLG;return 1;}
  if(c==s.g){if(!s.n||z.g[c]=='G'||!buur(c,d,c2)||c2==s.p||s.op(c2)||!vloer(s,c2))return -1;int i=0;while(s.it[i]!=255)i++;s.it[i]=c2;s.n--;orde(s);return 1;}
  if(s.op(c)){if(s.m!=VOLG||s.n>1)return -1;for(int i=0;i<4;i++)if(s.it[i]==c)s.it[i]=255;s.n++;orde(s);return 1;}
  if(z.g[c]=='G'){if(s.m!=VOLG||s.n!=2)return -1;s.g=c;return 1;}
  if(z.g[c]=='K'){
   if(s.m==VOLG&&!s.n){int q=c,r;if(!buur(c,d,r)||s.op(r)||!vloer(s,r))return -1;while(buur(q,d,r)&&!s.op(r)&&vloer(s,r))q=r;s.g=q;s.m=VER;if(buur(q,d,r)&&s.op(r)){for(int i=0;i<4;i++)if(s.it[i]==r)s.it[i]=255;s.n=1;orde(s);}return 1;}
   if(s.m==VER){int q=c,r;bool lijn=0;while(buur(q,d,r)&&(r==s.g||(!s.op(r)&&vloer(s,r)))){q=r;if(q==s.g){lijn=1;break;}}if(!lijn)return -1;
    if(!s.n){s.g=s.p;s.m=VOLG;return 1;}if(!buur(s.g,d,r)||s.op(r)||!vloer(s,r))return -1;int i=0;while(s.it[i]!=255)i++;s.it[i]=r;s.n--;orde(s);return 1;}
  }
  return -1;}
};
struct Uit{string weg;int diep=-1;int staten=0;double vast=0;vector<int>pad;int kier=0,gat=0,wacht=0,spuug=0;};
static St begin(const Zaal&z){St s;s.p=8*B+6;s.g=8*B+5;s.m=VOLG;s.n=0;int j=0;for(int i=0;i<4;i++)s.it[i]=255;for(int i=0;i<N;i++)if(z.g[i]=='V'&&j<4)s.it[j++]=i;return s;}
static Uit los(const Zaal&z0,int grens){Zaal z=z0;St b=begin(z);for(int i=0;i<N;i++)if(z.g[i]=='V')z.g[i]='.';
 Spel sp(z);unordered_map<u64,int>nr;nr.reserve(1<<16);vector<St>st;vector<int>af,van,act;vector<vector<int>>terug;Uit u;
 auto nieuw=[&](const St&s,int d,int v,int a){u64 k=sl(s);auto f=nr.find(k);if(f!=nr.end())return f->second;int i=st.size();nr[k]=i;st.push_back(s);af.push_back(d);van.push_back(v);act.push_back(a);terug.emplace_back();return i;};
 vector<vector<int>>laag(1);laag[0].push_back(nieuw(b,0,-1,-1));vector<char>klaar;int win=-1;
 for(size_t L=0;L<laag.size();L++)for(size_t q=0;q<laag[L].size();q++){int i=laag[L][q];if((int)klaar.size()<(int)st.size()+16)klaar.resize(st.size()*2+64);if(klaar[i]||af[i]!=(int)L)continue;klaar[i]=1;
  if((int)st.size()>grens)return u;if(st[i].p==6){if(win<0)win=i;continue;}
  for(int a=0;a<12;a++){St s=st[i];int k=sp.doe(s,a);if(k<0)continue;size_t oud=st.size();int j=nieuw(s,L+k,i,a);terug[j].push_back(i);if(j<(int)oud){if(klaar.size()>(size_t)j&&klaar[j])continue;if(af[j]<=(int)L+k)continue;af[j]=L+k;van[j]=i;act[j]=a;}
   if(laag.size()<=L+k)laag.resize(L+k+1);laag[L+k].push_back(j);}}
 u.staten=st.size();if(win<0)return u;u.diep=af[win];vector<char>goed(st.size());vector<int>w;for(size_t i=0;i<st.size();i++)if(st[i].p==6){goed[i]=1;w.push_back(i);}
 while(w.size()){int i=w.back();w.pop_back();for(int j:terug[i])if(!goed[j]){goed[j]=1;w.push_back(j);}}
 int f=0;for(char c:goed)f+=!c;u.vast=(double)f/st.size();
 for(int i=win;van[i]>=0;i=van[i])u.pad.push_back(act[i]);reverse(u.pad.begin(),u.pad.end());
 St s=b;for(int a:u.pad){int d=a&3,c;buur(s.p,d,c);if(a>=8)u.wacht++;else if(a>=4){if(c==s.g)u.spuug++;else if(z.g[c]=='K'&&!s.op(c))u.kier++;else if(z.g[c]=='G')u.gat++;}sp.doe(s,a);}
 return u;}
static void druk(const Zaal&z,const Uit&u){for(int y=0;y<H;y++)printf("%.13s\n",z.g+y*B);printf("handelingen %d standen %d vast %.4f kier %d gat %d wacht %d spuug %d pad ",u.diep,u.staten,u.vast,u.kier,u.gat,u.wacht,u.spuug);for(int a:u.pad)printf("%c","udlrUDLRwxyz"[a]);puts("\n");fflush(stdout);}

// ---- het samengevatte model voor het zoeken: de speler is een gebied, neerzetten telt alleen op plekken die iets doen
struct Snel{Spel sp;const Zaal&z;vector<int>plek;Snel(const Zaal&q):sp(q),z(q){for(int i=0;i<N;i++)if(strchr("abcABC",z.g[i]))plek.push_back(i);}
 int gebied(const St&s,bitset<N>&b)const{b.reset();b[s.p]=1;int q[N],n=0,m=s.p;q[n++]=s.p;for(int i=0;i<n;i++)for(int d=0;d<4;d++){int c;if(!buur(q[i],d,c)||b[c]||s.op(c)||(s.m!=VOLG&&s.g==c)||!sp.vloer(s,c))continue;b[c]=1;q[n++]=c;if(c<m)m=c;}return m;}
 St norm(St s)const{bitset<N>b;if(s.m==VOLG)s.g=127;s.p=gebied(s,b);Spel::orde(s);return s;}
bool vol=0;
 // geeft diepte; u krijgt het aantal standen, het deel waarin je vastzit en wat de kortste oplossing gebruikt. vol = elke cel mag, dus een bewijs
 int diepvan(St b,int grens,Uit&u)const{if(b.m==VOLG)b.g=127;unordered_map<u64,int>nr;vector<St>r;vector<int>L,van;vector<char>hoe;vector<vector<int>>terug;b=norm(b);nr[sl(b)]=0;r.push_back(b);L={0};van={-1};hoe={'.'};terug.resize(1);int win=-1;vector<int>w;u=Uit();
  for(size_t i=0;i<r.size();i++){St s=r[i];bitset<N>b;gebied(s,b);if(b[6]){if(win<0)win=i;w.push_back(i);if(!vol)continue;}if((int)r.size()>grens)return -1;
   auto zet=[&](St t,char h){t=norm(t);auto f=nr.emplace(sl(t),(int)r.size());if(f.second){r.push_back(t);L.push_back(L[i]+1);van.push_back(i);hoe.push_back(h);terug.emplace_back();}terug[f.first->second].push_back(i);};
   for(int p=0;p<N;p++)if(b[p]){St t=s;t.p=p;if(s.m==VOLG)t.g=127;for(int d=0;d<4;d++){int c,x;if(!buur(p,d,c))continue;
     if(s.op(c)||z.g[c]=='K'){St u=t;if(sp.doe(u,4+d)>=0)zet(u,s.op(c)?'e':'k');continue;}
     if(z.g[c]=='G'){if(s.m==VOLG&&s.n==2&&buur(c,d,x)&&!s.op(x)&&sp.vloer(s,x)){St u=t;u.p=x;zet(u,'g');}continue;}
     if(s.m!=VOLG){if(c==s.g){St u=t;u.m=VOLG;u.g=127;zet(u,'r');u=t;u.m=WACHT;if(sp.doe(u,4+d)>=0)zet(u,'s');}continue;}
     if(!b[c])continue; if(vol||find(plek.begin(),plek.end(),c)!=plek.end()){St u=t;u.m=WACHT;u.g=c;zet(u,'w');}
     if(s.n&&buur(c,d,x)&&!s.op(x)&&sp.vloer(s,x)){St u=t;int i=0;while(u.it[i]!=255)i++;u.it[i]=x;u.n--;
       if(!vol&&find(plek.begin(),plek.end(),x)==plek.end()){int e;bool vast=0;for(int q=0;q<4;q++)if(!buur(x,q,e)||z.g[e]=='#')vast=1;for(int q=0;q<4;q++)if(buur(x,q,e)&&strchr("KGABC",z.g[e]))vast=0;if(!vast||(x*7)%4)continue;}Spel::orde(u);zet(u,'s');}
   }}}
  u.staten=r.size();if(win<0)return -1;vector<char>goed(r.size());for(int i:w)goed[i]=1;while(w.size()){int i=w.back();w.pop_back();for(int j:terug[i])if(!goed[j]){goed[j]=1;w.push_back(j);}}
  int f=0;for(char c:goed)f+=!c;u.vast=(double)f/r.size();for(int i=win;van[i]>=0;i=van[i]){u.weg+=hoe[i];}reverse(u.weg.begin(),u.weg.end());u.diep=L[win];
  for(char c:u.weg){u.kier+=c=='k';u.gat+=c=='g';u.wacht+=c=='w';u.spuug+=c=='s';}return u.diep;}
};
// een plaat ligt minstens 4 stappen van zijn poort, een kier minstens 3 cellen van een poort: dan is het gebiedsmodel precies het echte spel
static bool ver(const Zaal&z){auto af=[](int a,int b){return abs(a%B-b%B)+abs(a/B-b/B);};for(int i=0;i<N;i++)if(z.g[i]>='A'&&z.g[i]<='C')for(int j=0;j<N;j++)if(z.g[j]==z.g[i]+32&&af(i,j)<4||z.g[j]=='K'&&af(i,j)<3)return 0;return 1;}
static void drukz(const Zaal&z,const Uit&u){for(int y=0;y<H;y++)printf("%.13s\n",z.g+y*B);printf("handelingen %d standen %d vast %.4f weg %s\n\n",u.diep,u.staten,u.vast,u.weg.c_str());fflush(stdout);}
static Uit bewijs(const Zaal&z,bool vol,int grens){Zaal k=z;for(int i=0;i<N;i++)if(k.g[i]=='V')k.g[i]='.';Snel s(k);s.vol=vol;Uit u;s.diepvan(begin(z),grens,u);return u;}
struct Gen{int soort;vector<int>hor;vector<array<int,3>>ver;vector<pair<int,char>>op;vector<pair<int,char>>los;};
static bool maakzaal(const Gen&g,Zaal&z){memset(z.g,'.',N);z.g[N]=0;for(int y:g.hor)for(int x=0;x<B;x++)z.g[y*B+x]='#';for(auto&v:g.ver)for(int y=v[1];y<v[2];y++)z.g[y*B+v[0]]='#';
 for(auto&o:g.op){int i=o.first,x=i%B,y=i/B;if(z.g[i]!='#')return 0;auto w=[&](int a,int b){return a<0||b<0||a>=B||b>=H||z.g[b*B+a]=='#';};auto l=[&](int a,int b){return a>=0&&b>=0&&a<B&&b<H&&z.g[b*B+a]=='.';};
  if(!(w(x-1,y)&&w(x+1,y)&&l(x,y-1)&&l(x,y+1)||w(x,y-1)&&w(x,y+1)&&l(x-1,y)&&l(x+1,y)))return 0;}
 for(auto&o:g.op)z.g[o.first]=o.second;for(auto&o:g.los){if(z.g[o.first]!='.')return 0;z.g[o.first]=o.second;}
 for(int i:{6,6+B,8*B+6,8*B+5,7*B+6})if(z.g[i]!='.')return 0;return 1;}
int main(int c,char**v){
 if(!strcmp(v[1],"test")){Zaal z;memset(&z,0,sizeof z);char r[64];while(1){for(int y=0;y<H;y++){if(scanf("%63s",r)!=1)return 0;memcpy(z.g+y*B,r,B);}if(!ver(z))puts("PLAAT OF KIER TE DICHTBIJ");drukz(z,bewijs(z,c>2,30000000));}}
 if(!strcmp(v[1],"pad")){Zaal z;memset(&z,0,sizeof z);char r[64];for(int y=0;y<H;y++){if(scanf("%63s",r)!=1)return 1;memcpy(z.g+y*B,r,B);}druk(z,los(z,60000000));return 0;}   // de kortste oplossing stap voor stap, voor veelvraattest.py
 int soort=atoi(v[2]);mt19937 R(atoi(v[3])*7919+soort);time_t eind=time(0)+atoi(v[4]);auto r=[&](int n){return (int)(R()%n);};double best=-1;long nt=0;
 int np=soort==1?1:2,nk=soort==1?1:1+(soort>2),ng=1,nv=soort==1?2:3;
 auto maak=[&](){Gen g;g.soort=soort;if(soort==1)g.hor={2+r(4)};else{int a=2+r(2);g.hor={a,a+2+r(2)};}
  int band=g.hor.size()+1,k=soort==1?1+r(2):2+r(2);for(int i=0;i<k;i++){int b=r(band);g.ver.push_back({1+r(11),b?g.hor[b-1]+1:0,b<(int)g.hor.size()?g.hor[b]:H});}
  for(int i=0;i<np;i++){g.op.push_back({r(N),(char)('A'+i)});g.los.push_back({r(N),(char)('a'+i)});}for(int i=0;i<nk;i++)g.op.push_back({r(N),'K'});for(int i=0;i<ng;i++)g.op.push_back({r(N),'G'});for(int i=0;i<nv;i++)g.los.push_back({r(N),'V'});return g;};
 int doel=soort==1?5:soort==2?7:15;Uit uu;
 auto punt=[&](const Gen&g)->double{Zaal z;if(!maakzaal(g,z)||!ver(z))return -1;nt++;uu=bewijs(z,0,8000);if(uu.diep<0||uu.vast>0)return -1;double p=min(uu.diep,doel)+(uu.kier>0)*6+(uu.gat>0)*1.5+(uu.wacht>0)+(uu.diep>doel?.1:0);int a=0;for(char c:string("AB")){int i=string(z.g).find(c);if(i>=0){char w=z.g[i];z.g[i]='#';Uit t=bewijs(z,0,8000);z.g[i]=w;a+=t.diep<0;}}return p+a;};
 Gen nu;double pn=-1;int stil=0;
 while(time(0)<eind){if(pn<0||stil>1500){do{nu=maak();for(int t=0;t<60&&(pn=punt(nu))<0;t++){for(auto&o:nu.op)if(r(2))o.first=r(N);for(auto&o:nu.los)if(r(2))o.first=r(N);}}while(pn<0&&time(0)<eind);stil=0;}
  Gen q=nu;int k=1+r(2);for(int i=0;i<k;i++){int w=r(10);if(w<4)q.op[r(q.op.size())].first=r(N);else if(w<8)q.los[r(q.los.size())].first=r(N);else if(w==8){auto&a=q.ver[r(q.ver.size())];a[0]=1+r(11);}else{int b=r(q.hor.size()+1);q.ver[r(q.ver.size())]={1+r(11),b?q.hor[b-1]+1:0,b<(int)q.hor.size()?q.hor[b]:H};}}
  double p=punt(q);if(p>=pn){if(p>pn)stil=0;nu=q;pn=p;if(p>best&&(soort==1||uu.kier)){best=p;Zaal z;maakzaal(q,z);printf("score %.1f na %ld\n",p,nt);drukz(z,uu);}}stil++;}
}
