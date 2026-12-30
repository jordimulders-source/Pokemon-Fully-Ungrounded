// Zoekt zalen voor De Zandloper (zandloper.py, ZALEN) en meet hoe zwaar ze zijn, op kamers in plaats van cellen.
// g++ -O2 -w -o zoek zandloper_zoek.cpp
//   ./zoek meet                                         de zalen van nu en van 26 dec, met alle maten
//   ./zoek n v0 k0 vdoel kdoel sec seed zaal0 E 0 pulls  n stoppen, start (v0 -1 = vrij), doel (-1 = vrij), gewenst aantal keuzes van een willekeurige speler, gewenst aantal stoppen in de oplossing
// Maten: pulls = kortste oplossing in stoppen; E = keuzes van iemand die willekeurig trekt en soms de lift neemt; standen = (gebied, stoppen); keuzes/fout = hendels die je onderweg kunt overhalen en hoeveel daarvan de zaal verpesten;
// schijn = stappen waarbij een foute hendel minstens zoveel opent als de goede; gevoel = goede stoppen die niets nieuws openen (alleen iets kosten); wint = volgordes die lukken / alle volgordes; laat = stoppen die moeten blijven zitten; gulzig = opent steeds het meeste en haalt het zo
#include <bits/stdc++.h>
using namespace std; typedef unsigned U;
const int A[7]={0,1,3,4,0,1,2},B[7]={1,2,4,5,3,4,5};
struct K{int n; int g[2][7]; int L; int H[6]; int Z; int s,d;}; // g: -2 w, -1 o, p*2+type ; H,s,d,Z knopen v*6+k
struct M{bool ok=false; int minp=0,states=0,ch=0,wrong=0,gevoel=0,laat=0,rooms=0,schijn=0; double E=0,seqwin=0,seqs=0; bool greedy=false,terug=false; vector<int> pad; double score=-1e9;};
static U comp[64][12];
void comps(const K&q){ for(int m=0;m<1<<q.n;m++){U adj[12]; for(int i=0;i<12;i++)adj[i]=1u<<i;
  for(int v=0;v<2;v++)for(int i=0;i<7;i++){int t=q.g[v][i]; if(t==-1||(t>=0&&((m>>(t/2))&1)==(t&1))){adj[v*6+A[i]]|=1u<<(v*6+B[i]);adj[v*6+B[i]]|=1u<<(v*6+A[i]);}}
  for(int k=0;k<6;k++)if(q.L>>k&1){adj[k]|=1u<<(k+6);adj[k+6]|=1u<<k;}
  U done=0; for(int i=0;i<12;i++)if(!(done>>i&1)){U c=1u<<i,f=c; while(f){int j=__builtin_ctz(f);f&=f-1;U nw=adj[j]&~c;c|=nw;f|=nw;} done|=c; for(U t=c;t;t&=t-1)comp[m][__builtin_ctz(t)]=c;}}}
struct St{U c;int m;};
M meet(const K&q){ M r; comps(q); map<pair<int,U>,int> id; vector<St> S; vector<vector<pair<int,int>>> nb; int N=1<<q.n;
  auto add=[&](U c,int m){auto k=make_pair(m,c);auto it=id.find(k);if(it!=id.end())return it->second;int i=S.size();id[k]=i;S.push_back({c,m});nb.push_back({});return i;};
  add(comp[0][q.s],0); vector<char> ms(N,0); U seen=0;
  for(size_t i=0;i<S.size();i++){St s=S[i]; seen|=s.c; if(!ms[s.m]){ms[s.m]=1; add(comp[s.m][q.s],s.m);}   // ook: terugkomen (white-out) met deze stand
    bool lev=false; for(int p=0;p<q.n;p++)if(!(s.m>>p&1)&&(s.c>>q.H[p]&1)){lev=true;int m2=s.m|1<<p;int j=add(comp[m2][q.H[p]],m2);nb[i].push_back({p,j});}
    if(!lev&&!(s.c>>q.d&1)&&!((s.c&q.Z)&&s.m)) return r; }
  int n=S.size(); vector<int> o(n); iota(o.begin(),o.end(),0); sort(o.begin(),o.end(),[&](int a,int b){return __builtin_popcount(S[a].m)>__builtin_popcount(S[b].m);});
  vector<char> win(n,0),uit(n,0); vector<int> best(n,99); vector<double> a(n),b(n),ws(n,0),ts(n,0);
  for(int i:o){bool g=S[i].c>>q.d&1,l=(S[i].c&q.Z)&&S[i].m; win[i]=g;best[i]=g?0:99;uit[i]=g||l||!S[i].m; ws[i]=ts[i]=g; int c=nb[i].size();
    for(auto&e:nb[i]){int j=e.second;uit[i]|=uit[j];if(!g){win[i]|=win[j];best[i]=min(best[i],best[j]+1);ws[i]+=ws[j];ts[i]+=ts[j];}}
    if(!g){ if(!c)ts[i]=1; double k=c+l; for(auto&e:nb[i]){a[i]+=a[e.second]/k;b[i]+=b[e.second]/k;} a[i]+=1; b[i]+=l/k; }
    if(!uit[i]||(!win[i]&&!l))return r; }
  if(!win[0]||best[0]==0)return r; r.ok=true; r.minp=best[0]; r.E=a[0]/(1-b[0]); r.states=n; r.seqwin=ws[0]; r.seqs=ts[0]; r.rooms=__builtin_popcount(seen);
  int i=0; while(!(S[i].c>>q.d&1)){int j=-1,pj=0; r.ch+=nb[i].size(); for(auto&e:nb[i]){if(!win[e.second])r.wrong++; if(j<0&&best[e.second]==best[i]-1)j=e.second,pj=e.first;} r.pad.push_back(pj);
     if(!(S[j].c&~S[i].c))r.gevoel++;
     int gj=__builtin_popcount(S[j].c); for(auto&e:nb[i])if(!win[e.second]&&__builtin_popcount(S[e.second].c)>=gj){r.schijn++;break;}
     i=j;}
  r.terug=S[i].c>>q.s&1; r.laat=q.n-__builtin_popcount(S[i].m);
  i=0; while(!(S[i].c>>q.d&1)&&nb[i].size()){int b_=-99,j=0;for(auto&e:nb[i]){int ge=__builtin_popcount(S[e.second].c);if(ge>b_)b_=ge,j=e.second;}i=j;} r.greedy=S[i].c>>q.d&1;
  return r;}
bool past(const K&q,bool z0){
  for(int v=0;v<2;v++)for(int k=0;k<6;k++){int x=v*6+k; int w=(q.L>>k&1); for(int p=0;p<q.n;p++)w+=q.H[p]==x; if(k<3){ if(w>2)return false; if(q.d==x&&(w>1||(w&&(v==0||!(q.L>>k&1)))))return false;} else {if(w>1)return false; if(z0&&x==10&&w)return false;}
    if(q.Z>>x&1){ if(x==q.d)return false; int r=k%3; const int*g=q.g[v]; bool li=r>0&&g[k<3?r-1:r+1]!=-2, re=r<2&&g[k<3?r:r+2]!=-2, on=k<3&&g[4+r]!=-2; if(z0&&x==10)return false; if((li||on)&&re)return false; } }
  if(!z0){int k=q.s%6,r=k%3;const int*g=q.g[q.s/6]; int vrij=(!(r>0&&g[r+1]!=-2))+(!(r<2&&g[r+2]!=-2)); if(vrij<1+(q.Z>>q.s&1))return false;}
  if(z0){ if(q.g[1][2]!=-1)return false; if(q.Z>>9&1)return false; }
  return true;}
mt19937 R; int rn(int n){return R()%n;}
void nieuw(K&q,int kd,int vd){ vector<int> pl{0,1,2,3,4,5,6}; shuffle(pl.begin(),pl.end(),R); for(int v=0;v<2;v++)for(int i=0;i<7;i++)q.g[v][i]=rn(3)?-2:-1; for(int p=0;p<q.n;p++)for(int v=0;v<2;v++)q.g[v][pl[p]]=p*2+rn(2);
  q.L=0; int l=1+rn(3); while(l--)q.L|=1<<rn(6); for(int p=0;p<q.n;p++)q.H[p]=(rn(4)?6:0)+rn(6); q.Z=1<<rn(6)|1<<(6+rn(6)); q.d=(vd<0?rn(2):vd)*6+(kd<0?rn(3):kd);}
void muteer(K&q,int kd,int vd,bool vs){ switch(rn(8)){case 0:case 1:{int i=rn(7),v=rn(2); if(q.g[v][i]<0)q.g[v][i]=-3-q.g[v][i]; else q.g[v][i]^=1;}break; case 2:{int i=rn(7),j=rn(7);for(int v=0;v<2;v++)swap(q.g[v][i],q.g[v][j]);}break;
  case 3:q.L^=1<<rn(6);if(!q.L)q.L=1<<rn(6);break; case 4:case 5:q.H[rn(q.n)]=(rn(3)?6:0)+rn(6);break; case 6:{int x=rn(12);q.Z^=1<<x; while(__builtin_popcount(q.Z)>2)q.Z&=q.Z-1;}break; case 7:if(vs)q.s=(rn(2)*6)+3+rn(3); q.d=(vd<0?rn(2):vd)*6+(kd<0?rn(3):kd);break;}}
void druk(const K&q,const M&r){ auto G=[&](int v){string s="[";for(int i=0;i<7;i++){int t=q.g[v][i];s+=t==-2?"'w'":t==-1?"'o'":"("+to_string(t/2)+","+to_string(t%2)+")";if(i<6)s+=",";}return s+"]";};
  printf("score %.1f pulls %d E %.1f standen %d keuzes %d fout %d schijn %d gevoel %d wint %.0f/%.0f laat %d kamers %d gulzig %d terug %d pad",r.score,r.minp,r.E,r.states,r.ch,r.wrong,r.schijn,r.gevoel,r.seqwin,r.seqs,r.laat,r.rooms,r.greedy,r.terug); for(int p:r.pad)printf(" %d",p);
  printf("\n  dict(b=%s,o=%s,L={",G(1).c_str(),G(0).c_str()); for(int k=0;k<6;k++)if(q.L>>k&1)printf("%d,",k); printf("},H={"); for(int p=0;p<q.n;p++)printf("%d:(%d,%d),",p,q.H[p]/6,q.H[p]%6); printf("},Z={"); for(int x=0;x<12;x++)if(q.Z>>x&1)printf("(%d,%d),",x/6,x%6); printf("},start=(%d,%d),doel=(%d,%d)),\n",q.s/6,q.s%6,q.d/6,q.d%6); fflush(stdout);}
int meetalles(){ const int w=-2,o=-1; K z[6]={
 {1,{{w,w,1,o,w,w,o},{o,o,0,o,o,o,o}},1<<3,{7},0,10,2},{2,{{1,w,o,o,o,2,o},{0,w,w,o,w,3,o}},(1<<3)|(1<<5),{8,8},(1<<6)|(1<<3),5,6},{3,{{w,w,5,1,3,o,o},{o,o,4,1,2,w,o}},1<<3,{11,8,8},(1<<3)|(1<<11),9,0},
 {3,{{2,w,w,1,o,o,5},{3,o,o,0,o,w,4}},33,{6,8,8},1<<8,10,2},{4,{{w,5,o,w,3,1,6},{o,4,o,o,2,1,7}},1<<5,{8,8,10,9},1<<9,5,0},{5,{{9,2,1,7,w,w,5},{9,3,1,6,o,o,4}},1<<3,{6,11,7,7,8},1<<9,3,0}};
 for(int i=0;i<6;i++){printf("%s zaal %d: ",i<3?"26 dec":"30 dec",i%3+1);druk(z[i],meet(z[i]));} return 0;}
int main(int c,char**a){ if(c==2)return meetalles(); int n=atoi(a[1]),sv=atoi(a[2]),sk=atoi(a[3]),vd=atoi(a[4]),kd=atoi(a[5]); double sec=atof(a[6]); R.seed(atoi(a[7])); bool z0=c>8&&atoi(a[8]); double Emax=c>9?atof(a[9]):60; int maxben=c>10?atoi(a[10]):1; int maxp=c>11?atoi(a[11]):9;
  double doelE=Emax; int laat=c>12?atoi(a[12]):1;
  auto sc=[&](K&q)->M{M r; if(!past(q,z0))return r; int ben=0; for(int p=0;p<n;p++)ben+=q.H[p]<6; if(ben>maxben||__builtin_popcount(q.L)>3)return r; r=meet(q); if(!r.ok)return r;
    double b=0; if(r.minp!=maxp)b-=8*abs(r.minp-maxp); b-=6*abs(r.laat-laat); b-=12*fabs(log(r.E/doelE)); b+=r.wrong*1.5+r.schijn*3+min(r.gevoel,2)*4-log2(r.seqwin)*4+(r.rooms-12)*2-r.greedy*8+r.terug*3-(__builtin_popcount(q.Z)-1)*1.5-ben*2;
    if(b>-15){ K t=q; for(int v=0;v<2;v++)for(int i=0;i<7;i++)if(q.g[v][i]>=0){ t.g[v][i]=-2; M x=meet(t); bool an=!x.ok||x.minp!=r.minp||fabs(x.E-r.E)>.01; bool nodig=!x.ok||x.minp!=r.minp; if(!an||1){t.g[v][i]=-1; M y=meet(t); an|=!y.ok||y.minp!=r.minp||fabs(y.E-r.E)>.01;} t.g[v][i]=q.g[v][i]; if(!an)b-=2.5; if(nodig&&v==0)b+=3; } int open=0; for(int v=0;v<2;v++)for(int i=0;i<7;i++)open+=q.g[v][i]==-1; b+=min(open,4)*.7; }
    r.score=b; return r;};
  auto t0=chrono::steady_clock::now(); auto T=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; vector<pair<double,pair<K,M>>> top; 
  while(T()<sec){ K q; q.n=n; M m; do{q.s=sv<0?rn(2)*6+3+rn(3):sv*6+sk;nieuw(q,kd,vd);m=sc(q);}while(!m.ok&&T()<sec); if(!m.ok)break; int it=60000; K b=q;M bm=m; for(int i=0;i<it&&T()<sec+5;i++){double t=3*(1-(double)i/it)+.05; K w=q; muteer(w,kd,vd,sv<0); if(rn(3)==0)muteer(w,kd,vd,sv<0); M r=sc(w); if(!r.ok)continue; if(r.score>=m.score||exp((r.score-m.score)/t)*4294967295.0>R()){q=w;m=r;if(m.score>bm.score)b=q,bm=m;}} top.push_back({bm.score,{b,bm}}); }
  sort(top.begin(),top.end(),[](auto&x,auto&y){return x.first>y.first;}); fprintf(stderr,"%zu starts\n",top.size()); for(size_t i=0;i<top.size()&&i<4;i++)druk(top[i].second.first,top[i].second.second); }
