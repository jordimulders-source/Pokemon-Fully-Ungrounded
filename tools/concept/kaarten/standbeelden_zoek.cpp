// Gym 4, De Standbeelden: zoekt en bewijst zalen. Regels (gelijk aan src/gym_standbeelden.c):
// n geulen onder elkaar met elk een wagen op rails; een wagen staat op plek 0..3 (steeds 3 cellen verder) en is 5 cellen breed: 4 voor het stuk, 1 looppad.
// Over het looppad steek je de geul over. Stroken tussen de geulen zijn met muurtjes in vakken verdeeld. Een knop schuift een of twee wagens een plek; wie niet verder kan, blijft staan.
// Staan alle wagens op hun merkteken, dan is het beeld heel en gaat de poort (kolom 7, bovenste strook) open.
//   ./z zoek <geulen> <knoppen> <seconden> <zaad>      ./z test < zaal      (zaal: zie druk())
#include <bits/stdc++.h>
using namespace std; typedef unsigned U;
const int W=15,PL=4;
struct Knop{int s,x,a,da,b,db;}; // strook, kolom, wagen a en richting, wagen b (-1: geen)
struct Zaal{int n; int kant[4],start[4],doel[4]; vector<int> muur[5]; vector<Knop> k;};
int pad(const Zaal&z,int w,int p){return z.kant[w]?3*p+4:3*p+1;}
int dichtW=-1,dichtP=-1;                              // proef: deze oversteek (geul, plek) bestaat niet
struct Uit{bool op=false; int druk=0,wissel=0,standen=0,vast=0; vector<int> weg; bool alle=false; double gok=0;};
int vak(const Zaal&z,int s,int x){int v=0; for(int m:z.muur[s]){if(m==x)return -1; if(m<x)v++;} return v;}
Uit los(const Zaal&z,bool gok=false){
  Uit u; int ns=1; for(int i=0;i<z.n;i++)ns*=PL; // stand = wagens; speler = vak-verzameling (samenhangende groep), vertegenwoordigd door bereikbare vakken als bitmasker
  auto bereik=[&](int st,U m){int p[4]; for(int i=0,q=st;i<z.n;i++,q/=PL)p[i]=q%PL; for(bool d=true;d;){d=false; for(int i=0;i<z.n;i++){if(i==dichtW&&p[i]==dichtP)continue; int c=pad(z,i,p[i]),a=vak(z,i,c),b=vak(z,i+1,c); if(a<0||b<0)continue; U A=1u<<(i*5+a),B=1u<<((i+1)*5+b); if((m&A)&&!(m&B)){m|=B;d=true;} if((m&B)&&!(m&A)){m|=A;d=true;}}} return m;};
  auto stap=[&](int st,const Knop&k){int p[4]; for(int i=0,q=st;i<z.n;i++,q/=PL)p[i]=q%PL; p[k.a]=min(PL-1,max(0,p[k.a]+k.da)); if(k.b>=0)p[k.b]=min(PL-1,max(0,p[k.b]+k.db)); int r=0; for(int i=z.n-1;i>=0;i--)r=r*PL+p[i]; return r;};
  int s0=0,g=0; for(int i=z.n-1;i>=0;i--){s0=s0*PL+z.start[i]; g=g*PL+z.doel[i];}
  U in=1u<<(z.n*5+vak(z,z.n,7)),uit=1u<<vak(z,0,7);
  if(!(bereik(g,in)&uit))return u;                                    // later terug naar buiten
  map<pair<int,U>,int> id; vector<pair<int,U>> L; vector<int> d,van,kn; vector<vector<int>> na;
  auto voeg=[&](int st,U m,int dd,int v,int k){auto key=make_pair(st,m); auto it=id.find(key); if(it!=id.end())return it->second; int i=L.size(); id[key]=i; L.push_back(key); d.push_back(dd); van.push_back(v); kn.push_back(k); na.push_back({}); return i;};
  voeg(s0,bereik(s0,in),0,-1,-1); int einde=-1;
  for(int i=0;i<(int)L.size();i++){auto [st,m]=L[i]; if(st==g){ if(!(m&uit)){u.vast=999;return u;} if(einde<0)einde=i; continue;}
    for(int k=0;k<(int)z.k.size();k++){int v=vak(z,z.k[k].s,z.k[k].x); if(!(m>>(z.k[k].s*5+v)&1))continue; int st2=stap(st,z.k[k]); if(st2==st)continue; int j=voeg(st2,bereik(st2,1u<<(z.k[k].s*5+v)),d[i]+1,i,k); na[i].push_back(j);}}
  u.standen=L.size(); if(einde<0)return u; u.op=true; u.druk=d[einde];
  for(int i=einde;van[i]>=0;i=van[i])u.weg.push_back(kn[i]); reverse(u.weg.begin(),u.weg.end()); for(size_t i=0;i<u.weg.size();i++)u.wissel+=!i||u.weg[i]!=u.weg[i-1];
  vector<vector<int>> te(L.size()); for(size_t i=0;i<L.size();i++)for(int q:na[i])te[q].push_back(i); vector<char> ok(L.size(),0); vector<int> r; for(size_t i=0;i<L.size();i++)if(L[i].first==g){ok[i]=1;r.push_back(i);} for(size_t i=0;i<r.size();i++)for(int q:te[r[i]])if(!ok[q]){ok[q]=1;r.push_back(q);} u.vast=L.size()-r.size();
  if(gok&&!u.vast){mt19937 R(1); long t=0; for(int j=0;j<400;j++){int i=0,c=0; while(L[i].first!=g&&c<5000){i=na[i][R()%na[i].size()];c++;} t+=c;} u.gok=t/400.;}
  return u;}
void druk(const Zaal&z){printf("%d\n",z.n); for(int i=0;i<z.n;i++)printf("%d %d %d\n",z.kant[i],z.start[i],z.doel[i]); for(int s=0;s<=z.n;s++){printf("%zu",z.muur[s].size()); for(int m:z.muur[s])printf(" %d",m); puts("");} printf("%zu\n",z.k.size()); for(auto&k:z.k)printf("%d %d %d %d %d %d\n",k.s,k.x,k.a,k.da,k.b,k.db);}
bool lees(Zaal&z){if(scanf("%d",&z.n)!=1)return false; for(int i=0;i<z.n;i++)scanf("%d %d %d",&z.kant[i],&z.start[i],&z.doel[i]); for(int s=0;s<=z.n;s++){int c;scanf("%d",&c);z.muur[s].resize(c);for(int&m:z.muur[s])scanf("%d",&m);} int c;scanf("%d",&c);z.k.resize(c);for(auto&k:z.k)scanf("%d %d %d %d %d %d",&k.s,&k.x,&k.a,&k.da,&k.b,&k.db);return true;}
mt19937 R;
bool goed(const Zaal&z){ // vorm: muren niet naast elkaar of op een landing, knoppen niet op een landing en minstens twee cellen uit elkaar, en de knop ziet zijn wagens
  for(int s=0;s<=z.n;s++){ if(vak(z,s,7)<0)return false; for(size_t i=0;i<z.muur[s].size();i++){int m=z.muur[s][i]; if(m<2||m>W-3||(i&&m-z.muur[s][i-1]<3))return false; for(int w=s-1;w<=s;w++)if(w>=0&&w<z.n)for(int p=0;p<PL;p++)if(pad(z,w,p)==m)return false;} }
  if(z.muur[0].size())return false;
  for(size_t i=0;i<z.k.size();i++){auto&k=z.k[i]; if(k.x==7||k.x<0||k.x>=W||vak(z,k.s,k.x)<0)return false; if(k.a==k.b)return false; if(k.s==0&&abs(k.x-7)<6)return false; // bovenaan staat het voetstuk
    for(int q:{k.a,k.b})if(q>=0&&(q<k.s-1||q>k.s))return false;
    if(k.s>0)for(int p=0;p<PL;p++)if(pad(z,k.s-1,p)==k.x)return false; for(size_t j=0;j<i;j++)if(z.k[j].s==k.s&&abs(z.k[j].x-k.x)<2)return false;}
  for(int i=0;i<z.n;i++)if(z.start[i]==z.doel[i])return false; return true;}
// oversteken waar je niet omheen kunt: daar staan de trainers
vector<array<int,2>> verplicht(const Zaal&z){vector<array<int,2>> r; for(int w=0;w<z.n;w++)for(int p=0;p<PL;p++){dichtW=w;dichtP=p; if(!los(z).op)r.push_back({w,p});} dichtW=dichtP=-1; return r;}
double score(const Zaal&z,int maxd){ if(!goed(z))return -1; Uit u=los(z); if(!u.op||u.vast)return -1; set<int> g(u.weg.begin(),u.weg.end()); double nut=0; 
  for(size_t i=0;i<z.k.size();i++){Zaal y=z; y.k.erase(y.k.begin()+i); Uit v=los(y); nut+=!v.op;} // elke knop nodig
  return 2.*min<size_t>(3,verplicht(z).size())+min(u.wissel,maxd)*3-4.*max(0,u.wissel-maxd)+min(u.druk,maxd)-2.*max(0,u.druk-maxd)+nut*3+min(200,u.standen)*.03;}
Zaal loot(int n,int nk){Zaal z; z.n=n; for(int i=0;i<n;i++){z.kant[i]=R()%2;z.start[i]=R()%PL;z.doel[i]=R()%PL;} for(int s=1;s<=n;s++){int c=R()%4; set<int> q; while((int)q.size()<c)q.insert(2+R()%11); z.muur[s].assign(q.begin(),q.end());} for(int i=0;i<nk;i++){Knop k; k.s=R()%(n+1); k.x=R()%W; k.a=k.s==0?0:k.s==n?n-1:k.s-1+R()%2; k.da=R()%2?1:-1; k.b=-1;k.db=0; if(k.s>0&&k.s<n&&R()%4){k.b=k.a==k.s?k.s-1:k.s;k.db=R()%2?1:-1;} z.k.push_back(k);} return z;}
void muteer(Zaal&z){Zaal q=loot(z.n,z.k.size()); for(int t=1+R()%3;t--;)switch(R()%5){case 0:{int i=R()%z.n; z.kant[i]=q.kant[i];}break; case 1:{int i=R()%z.n;z.start[i]=q.start[i];}break; case 2:{int i=R()%z.n;z.doel[i]=q.doel[i];}break; case 3:{int s=1+R()%z.n; z.muur[s]=q.muur[s];}break; default:{int i=R()%z.k.size(); if(R()%2)z.k[i]=q.k[i]; else {z.k[i].x=R()%W; }}}}
int main(int c,char**v){ string m=v[1];
  if(m=="zoek"){int n=atoi(v[2]),nk=atoi(v[3]); double sec=atof(v[4]); R.seed(atoi(v[5])); int maxd=c>6?atoi(v[6]):14; auto t0=chrono::steady_clock::now(); auto tijd=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; Zaal B; B.n=0; double bs=-1;
    while(tijd()<sec){Zaal z; double s=-1; while(s<0&&tijd()<sec){z=loot(n,nk); s=score(z,maxd);} for(int i=0;i<6000&&tijd()<sec;i++){Zaal y=z; muteer(y); double e=score(y,maxd); if(e>=s||(e>0&&R()%1000<1000*exp((e-s)/(1.5*(1-i/6000.)+.01)))){z=y;s=e;} if(s>bs){bs=s;B=z;}}}
    if(bs<0){puts("niets");return 0;} Uit u=los(B,true); printf("score %.1f druk %d wissel %d standen %d gok %.0f\n",bs,u.druk,u.wissel,u.standen,u.gok); druk(B);}
  else {Zaal z; if(!lees(z))return 1; bool g=goed(z); Uit u=los(z,true); int nodig=0; for(size_t i=0;i<z.k.size();i++){Zaal y=z;y.k.erase(y.k.begin()+i);nodig+=!los(y).op;} printf("vorm %d op %d druk %d wissel %d standen %d vast %d nodig %d/%zu gok %.0f weg",g,u.op,u.druk,u.wissel,u.standen,u.vast,nodig,z.k.size(),u.gok); for(int k:u.weg)printf(" %d",k); printf(" verplicht"); for(auto&q:verplicht(z))printf(" %d:%d",q[0],q[1]); puts("");}
}
