// Zoekt en meet zalen voor De Planeten (gym 8). g++ -O2 -o zoek planeten_zoek.cpp
//   ./zoek <zaal 1|2|3> <seconden> <zaad>                              zoekt; elke regel die eruit komt is een geldige zaal voor 'meet'
//   ./zoek meet <s0> <s1> <s2> <buiten> <dir0> <dir1> <dir2> <planeten baan:plek[m]...> puin <baan:plek...>      meet één zaal (s = recht stuk per baan)
// Regels staan in planeten.py: tik = alles een plek verder, sprong = precies twee cellen recht, puin = terug naar het plateau. m = bewoner: pas na het gevecht kun je op zijn planeet.
// Domme spelers, vanaf elke klokstand: 'pijl' springt bij elke nieuwe pijl (het gat eerst, dan zo ver mogelijk naar binnen), 'naar binnen' alleen naar een baan dichter bij het gat, 'munt' gooit bij elke pijl een muntje (en springt niet meteen terug), 'leert' springt bij elke nieuwe pijl, maar onthoudt elke sprong (of elk wachten) die fout afliep en probeert dan het volgende.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <queue>
#include <cstring>
#include <string>
#include <numeric>
#include <chrono>
using namespace std; typedef pair<int,int> P;
vector<P> ring(int r,int s){ vector<P> k; for(int y=-s;y<s;y++) k.push_back({r,y}); for(int i=0;i<r-s;i++) k.push_back({r-i,s+i}); int n=k.size(); vector<P> u; for(int q=0;q<4;q++) for(int i=0;i<n;i++){ P p=k[i]; for(int j=0;j<q;j++) p={-p.second,p.first}; u.push_back(p);} return u; }
struct Pl{int r,f; bool m;};
struct Zaal{ vector<P> R[3]; int dir[3],buiten; vector<Pl> p; vector<P> puin; };
struct Meting{ bool goed=false; int hop=0,tik=0,snel=0,vastA=0,pijl=0,binnen=0,terugw=0,laat=0,dubbel=0,keuzes=0,fout=0,opgoed=0,op=0,verst=0,wacht=0; bool nodig=false,uitnodig=false; double kans=0,munt=0,munttik=0,leer=0,leertik=0; int opg=0; vector<int> weg; int standen=0; };
struct Model{ const Zaal&z; int L,M; vector<P> pos; vector<char> dood; vector<vector<int>> sp; vector<char> gat; int br;
  Model(const Zaal&z_):z(z_){ L=1; for(int i=0;i<=z.buiten;i++) L=lcm(L,(int)z.R[i].size()); M=z.p.size(); br=z.buiten==1?5:7; pos.resize(L*M); dood.assign(L*M,0); gat.assign(L*(M+1),0); sp.resize(L*(M+1));
    for(int t=0;t<L;t++) for(int i=0;i<M;i++){ auto&R=z.R[z.p[i].r]; int n=R.size(),q=(((z.p[i].f+z.dir[z.p[i].r]*t)%n)+n)%n; pos[t*M+i]=R[q]; for(auto&b:z.puin) if(b.first==z.p[i].r&&b.second==q) dood[t*M+i]=1; }
    for(int t=0;t<L;t++) for(int i=0;i<=M;i++){ auto&u=sp[t*(M+1)+i]; if(i==M){ for(int j=0;j<M;j++) if(!dood[t*M+j]&&pos[t*M+j].second==br&&abs(pos[t*M+j].first)<=5) u.push_back(j); continue; } if(dood[t*M+i]) continue; P a=pos[t*M+i];
      for(int j=0;j<M;j++) if(j!=i&&!dood[t*M+j]){ int x=abs(pos[t*M+j].first-a.first),y=abs(pos[t*M+j].second-a.second); if(x+y==2&&x*y==0) u.push_back(j);} if(a.second==br&&abs(a.first)<=5) u.push_back(M); if(z.p[i].r==0&&(a.first==0||a.second==0)) gat[t*(M+1)+i]=1; } }
  int id(int t,int i)const{return t*(M+1)+i;} int tik(int s)const{ int t=(s/(M+1)+1)%L,i=s%(M+1); return id(t,i<M&&dood[t*M+i]?M:i);} int baan(int i)const{return i==M?z.buiten+1:z.p[i].r;}
  bool botst()const{ for(int t=0;t<L;t++) for(int i=0;i<M;i++) for(int j=0;j<i;j++){ int x=pos[t*M+i].first-pos[t*M+j].first,y=pos[t*M+i].second-pos[t*M+j].second; if(x*x+y*y<4) return true; } return false; }
  // kortste weg: eerst zo min mogelijk sprongen (W=1000) of zo min mogelijk tikken (W=1/1000 omgekeerd); weg_: planeet die je niet mag gebruiken; binnen: nooit naar buiten springen
  int zoek(int begin,bool tikeerst,int weg_,bool binnen,vector<int>*w)const{ int S=L*(M+1); vector<int> d(S,1<<30),vo(S,-1); int A=tikeerst?1000:1,B=tikeerst?1:1000; typedef pair<int,int> Q; priority_queue<Q,vector<Q>,greater<Q>> q; d[begin]=0; q.push({0,begin});
    while(!q.empty()){ auto [c,s]=q.top(); q.pop(); if(c>d[s]) continue; if(gat[s]){ if(w){ w->clear(); for(int k=s;k>=0;k=vo[k]) w->push_back(k); reverse(w->begin(),w->end()); } return c; } int n=tik(s); if(c+A<d[n]){d[n]=c+A;vo[n]=s;q.push({c+A,n});} int i=s%(M+1),t=s/(M+1);
      for(int j:sp[s]){ if(j==weg_||(binnen&&baan(j)>baan(i))) continue; n=id(t,j); if(c+B<d[n]){d[n]=c+B;vo[n]=s;q.push({c+B,n});} } } return -1; }
  // domme speler: springt bij elke nieuwe pijl; vorige = de planeet waar hij net vandaan komt, zolang die binnen bereik blijft. Haalt hij het binnen 8 rondes van de klok?
  bool dom(int t0,bool alleenbinnen)const{ int s=id(t0,M),vorige=-1; for(int k=0;k<L*8;){ int i=s%(M+1),t=s/(M+1); if(gat[s]) return true; bool nog=false; int b=-1; for(int j:sp[s]){ if(j==vorige) nog=true; else if(j<M&&(!alleenbinnen||baan(j)<baan(i))&&(b<0||baan(j)<baan(b))) b=j; } if(!nog) vorige=-1; if(b>=0){ vorige=i<M?i:-1; s=id(t,b); k++; continue; } s=tik(s); k++; } return false; }
  // leert van zijn fouten: hoe vaak gaat het mis (puin of rondjes draaien) voor hij het gat haalt, en hoeveel tikken kost dat
  pair<int,int> leerling(int t0)const{ int S=L*(M+1); vector<char> slecht(S*(M+2),0); int s=id(t0,M),mis=0,tk=0,vorige=-1,aan=-1; vector<P> pad; vector<char> zag(S,0);
    auto acties=[&](int s,int vorige,bool net){ vector<int> u; int i=s%(M+1); vector<int> v=sp[s]; sort(v.begin(),v.end(),[&](int a,int b){return baan(a)<baan(b);}); for(int j:v) if(j!=vorige&&j<M) u.push_back(j); u.push_back(M+1); if(!net) for(int j:v) if(j==vorige&&j<M) u.push_back(j); (void)i; return u; };
    vector<vector<int>> keus;
    while(mis<60&&tk<20000){ int i=s%(M+1),t=s/(M+1); if(gat[s]) return {mis,tk}; bool fout=false; int n;
      if(vorige>=0&&find(sp[s].begin(),sp[s].end(),vorige)==sp[s].end()) vorige=-1;
      auto u=acties(s,vorige,aan==t); int a=-1; for(int k:u) if(!slecht[s*(M+2)+k]){a=k;break;} if(a<0) a=M+1; if(i==M&&zag[s]&&a==M+1&&pad.empty()) {} pad.push_back({s,a}); keus.push_back(u);
      if(a==M+1){ n=tik(s); tk++; if(i<M&&n%(M+1)==M) fout=true; } else { n=id(t,a); vorige=i<M?i:-1; aan=t; } if(n%(M+1)<M){ if(zag[n]) fout=true; zag[n]=1; }
      s=n; if(fout){ mis++; for(int k=pad.size()-1;k>=0;k--){ auto [q,b]=pad[k]; if(q%(M+1)==M&&b==M+1) break; slecht[q*(M+2)+b]=1; bool nog=false; for(int c:keus[k]) nog|=!slecht[q*(M+2)+c]; if(nog) break; }
        if(s%(M+1)<M) tk+=20,s=id((t+20)%L,M); pad.clear(); keus.clear(); fill(zag.begin(),zag.end(),0); vorige=aan=-1; } }
    return {mis,tk}; }
  Meting meet(int diep)const{ // 0 snel, 1 voor het zoeken, 2 voor een verslag
    Meting m; int S=L*(M+1),mens=-1; for(int i=0;i<M;i++) if(z.p[i].m) mens=i; vector<int> w; int c=zoek(id(0,M),false,-1,false,&w); if(c<0) return m; m.goed=true; m.hop=c/1000; m.tik=c%1000; m.weg=w; m.snel=zoek(id(0,M),true,-1,false,0)/1000; m.nodig=mens<0||zoek(id(0,M),false,mens,false,0)<0; m.uitnodig=zoek(id(0,M),false,-1,true,0)<0;       // op het plateau kun je wachten, dus één begin is genoeg
    for(int t=0;t<L;t++){ m.pijl+=dom(t,false); m.binnen+=dom(t,true); }
    if(!diep) return m;
    // afstand in tikken van elke stand tot het gat, met en zonder terug te vallen naar het plateau
    auto afst=[&](bool zonder){ vector<int> d(S,1<<20); vector<vector<P>> v(S); for(int s=0;s<S;s++){ int n=tik(s); if(!(zonder&&n%(M+1)==M)) v[n].push_back({s,1}); for(int j:sp[s]) if(!(zonder&&j==M)) v[id(s/(M+1),j)].push_back({s,0}); } typedef pair<int,int> Q; priority_queue<Q,vector<Q>,greater<Q>> q; for(int s=0;s<S;s++) if(gat[s]) d[s]=0,q.push({0,s}); while(!q.empty()){ auto [c,s]=q.top(); q.pop(); if(c>d[s]) continue; for(auto [n,g]:v[s]) if(c+g<d[n]) d[n]=c+g,q.push({c+g,n}); } return d; };
    auto d=afst(false),dz=afst(true); vector<char> al(S,0); vector<int> st; for(int t=0;t<L;t++) al[id(t,M)]=1,st.push_back(id(t,M)); for(size_t k=0;k<st.size();k++){ int s=st[k]; auto ga=[&](int n){ if(!al[n]) al[n]=1,st.push_back(n); }; ga(tik(s)); for(int j:sp[s]) ga(id(s/(M+1),j)); } m.standen=st.size(); for(int s:st) m.verst=max(m.verst,d[s]); for(int t=0;t<L;t++) for(int j:sp[id(t,M)]) m.op++,m.opgoed+=dz[id(t,j)]<(1<<20);
    // met de bewoner erop: van overal bij hem te komen?
    if(mens>=0){ vector<vector<int>> v(S); vector<char> k(S,0); vector<int> q; for(int s=0;s<S;s++){ v[tik(s)].push_back(s); for(int j:sp[s]) if(j==mens){ if(!k[s]) k[s]=1,q.push_back(s);} else v[id(s/(M+1),j)].push_back(s); } for(size_t a=0;a<q.size();a++) for(int n:v[q[a]]) if(n%(M+1)!=mens&&!k[n]) k[n]=1,q.push_back(n); for(int s=0;s<S;s++) if(al[s]&&s%(M+1)!=mens&&!k[s]) m.vastA++; }
    // onderweg: tegen het gevoel in, en keuzes die fout zijn (je valt terug of het kost meer dan een halve ronde extra)
    vector<int> op; int zag=-1,zi=-1; for(size_t a=0;a+1<w.size();a++){ int s=w[a],n=w[a+1],i=s%(M+1),j=n%(M+1); bool spr=s/(M+1)==n/(M+1); if(spr){ if(baan(j)>baan(i)) m.terugw++; if(j<M){ if(find(op.begin(),op.end(),j)!=op.end()) m.dubbel++; op.push_back(j);} } if(op.empty()) m.wacht++; int vorige=op.size()>1?op[op.size()-2]:-1, mk=0;
      for(int q:sp[s]) if(q!=(spr?j:-1)&&q!=vorige&&(q<M||i<M)){ if(q==M) continue; mk|=1<<q; if(!spr&&zag>=0&&i==zi&&(zag>>q&1)) continue; m.keuzes++; int e=id(s/(M+1),q); if(dz[e]>=(1<<20)||d[e]>d[s]+L/2) m.fout++; if(baan(q)<baan(i)&&!spr) m.laat++; } zag=spr?-1:mk; zi=i; }
    // muntspeler
    mt19937 g(1); long h=0,tk=0; const int N=diep>1?400:40,CAP=diep>1?20000:3000; for(int r=0;r<N;r++){ int s=id(g()%L,M),k=0,t=0,vo=-1; while(!gat[s]&&t<CAP){ int i=s%(M+1); vector<int> u; bool nog=false; for(int j:sp[s]){ if(j==vo) nog=true; else u.push_back(j); } if(!nog) vo=-1; if(u.size()&&g()%2){ vo=i; s=id(s/(M+1),u[g()%u.size()]); k++; } else s=tik(s),t++; } h+=k; tk+=t; } m.munt=double(h)/N; m.munttik=double(tk)/N;
    { long v=0,tk=0; for(int t=0;t<L;t+=diep>1?1:7){ auto [a,b]=leerling(t); v+=a; tk+=b; m.opg=max(m.opg,a); } int n=diep>1?L:(L+6)/7; m.leer=double(v)/n; m.leertik=double(tk)/n; }
    return m; }
};
void druk(const Zaal&z,const Meting&m,const Model&o){ printf("dir %d %d %d planeten",z.dir[0],z.dir[1],z.dir[2]); for(auto&a:z.p) printf(" %d:%d%s",a.r,a.f,a.m?"m":""); printf(" puin"); for(auto&b:z.puin) printf(" %d:%d",b.first,b.second);
  printf("\n   ronde %d, standen %d | sprongen %d tikken %d (snelste %d), wachten vooraf %d, verste stand %d | pijl %d/%d, naar binnen %d/%d halen het | munt: %.0f sprongen, %.0f tikken; leert: %.1f keer mis (hooguit %d), %.0f tikken | onderweg %d keuzes, %d fout, %d keer naar binnen laten gaan, %d keer naar buiten, %d keer dezelfde | opstappen goed %d/%d | bewoner nodig %d, naar buiten nodig %d, vast %d\n   weg",o.L,m.standen,m.hop+1,m.tik,m.snel,m.wacht,m.verst,m.pijl,o.L,m.binnen,o.L,m.munt,m.munttik,m.leer,m.opg,m.leertik,m.keuzes,m.fout,m.laat,m.terugw,m.dubbel,m.opgoed,m.op,m.nodig,m.uitnodig,m.vastA);
  int l=-1; for(int s:m.weg){ int i=s%(o.M+1); if(i!=l){ if(i==o.M) printf(" L@%d",s/(o.M+1)); else printf(" %d(b%d)@%d",i,z.p[i].r,s/(o.M+1)); } l=i; } printf(" gat@%d\n",m.weg.back()/(o.M+1)); fflush(stdout); }
int main(int c,char**v){ if(c>1&&string(v[1])=="meet"){ Zaal z; for(int i=0;i<3;i++) z.R[i]=ring(3+2*i,atoi(v[2+i])),z.dir[i]=atoi(v[6+i]); z.buiten=atoi(v[5]); bool p=false; for(int i=9;i<c;i++){ string s=v[i]; if(s=="planeten") continue; if(s=="puin"){p=true;continue;} int a,b; sscanf(v[i],"%d:%d",&a,&b); if(p) z.puin.push_back({a,b}); else z.p.push_back({a,b,s.back()=='m'}); } Model o(z); if(o.botst()) puts("BOTSING"); auto m=o.meet(2); if(!m.goed){ puts("geen oplossing"); return 1; } druk(z,m,o); return 0; }
  int soort=atoi(v[1]); double tijd=atof(v[2]); mt19937 g(atoi(v[3])); auto R=[&](int a,int b){return a+int(g()%(b-a+1));}; double best=-1e9; long n=0,ok=0; vector<P> RR[3]={ring(3,1),ring(5,1),ring(7,5)}; auto t0=chrono::steady_clock::now();
  auto deel=[&](Zaal&z){ z.puin.clear(); z.p.clear(); z.buiten=soort==1?1:2; for(int i=0;i<3;i++) z.R[i]=RR[i],z.dir[i]=R(0,1)?1:-1; int nr[3]={soort==1?1:R(1,2),soort==1?R(1,2):R(2,3),soort==1?0:soort==2?R(1,2):R(2,3)}; if(soort==2&&nr[0]+nr[1]+nr[2]>6) nr[2]=1; for(int r=0;r<3;r++) for(int i=0;i<nr[r];i++) z.p.push_back({r,R(0,z.R[r].size()-1),false}); int np=soort==1?R(1,2):soort==2?R(3,5):R(5,6); for(int i=0;i<np;i++){ int r=soort==1?R(0,1):R(0,2); z.puin.push_back({r,R(0,z.R[r].size()-1)}); } if(soort>1) z.p[R(0,z.p.size()-1)].m=true; };
  auto mag=[&](Zaal&z){ for(size_t i=0;i<z.puin.size();i++){ auto a=z.puin[i]; P q=z.R[a.first][a.second]; if(q.second>=(soort==1?5:7)) return false; if(a.first==0&&q.second==0) return false; for(size_t j=0;j<i;j++){ P o=z.R[z.puin[j].first][z.puin[j].second]; if(max(abs(o.first-q.first),abs(o.second-q.second))<2) return false; } } for(size_t i=0;i<z.p.size();i++){ if(z.p[i].m&&z.p[i].r>1) return false; for(size_t j=0;j<i;j++) if(z.p[i].r==z.p[j].r){ int n=z.R[z.p[i].r].size(),d=abs(z.p[i].f-z.p[j].f); if(min(d,n-d)<4) return false; } } for(size_t i=0;i<z.p.size();i++) for(auto&b:z.puin) if(b.first==z.p[i].r&&b.second==z.p[i].f) return false; return true; };
  auto cijfer=[&](const Zaal&z,Meting&m,bool diep){ if(!m.goed) return -1e8; double s=0; int L=48; if(soort==1){ s-=abs(m.hop-3)*40+max(0,m.tik-22)*3+m.pijl*.5; if(diep) s+=min(m.fout,2)*8+min(m.laat,2)*8-max(0,m.wacht-6)*3-max(0,m.verst-60)+min(m.munt,8.)-max(0.,m.munt-15); return s; }
    s-=(m.pijl+m.binnen)*2; if(!m.nodig) s-=60; if(soort==3&&!m.uitnodig) s-=60; int H=soort==2?5:7; s-=max(0,H-m.hop)*15; s-=max(0,m.hop-(H+2))*10; s-=max(0,m.tik-(soort==2?48:60))*3+max(0,m.snel-(soort==2?48:60))*3;
    if(diep){ s-=max(0,m.wacht-10)*3+max(0,m.verst-100)*.7+(m.vastA?200:0); s+=min(m.fout,6)*6+min(m.keuzes,8)*2+min(m.laat,4)*5+min(m.terugw,2)*8+min(m.dubbel,2)*6+(soort==2?6*min(6.,m.leer)-4*max(0.,m.leer-9):4*min(14.,m.leer)-3*max(0.,m.leer-20)); s-=20.*max(0.,double(m.opgoed)/max(1,m.op)-.4); } (void)L; return s; };
  Zaal z; double nu=-1e9; auto klok=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; int stil=0; double top=-1e9; Zaal bz; auto toon=[&]{ if(best>top-15){ top=max(top,best); Model o(bz); printf("%.1f ",best); druk(bz,o.meet(2),o); } };      // de beste van elke klim
  while(klok()<tijd){ n++; Zaal y; if(nu<-1e7||stil>2500){ if(stil>2500) toon(),best=-1e9; deel(y); nu=-1e9; stil=0; } else { y=z; for(int k=R(1,2);k--;){ int q=R(0,9); if(q<4){ auto&a=y.p[R(0,y.p.size()-1)]; a.f=R(0,y.R[a.r].size()-1); } else if(q<7&&y.puin.size()){ auto&a=y.puin[R(0,y.puin.size()-1)]; a.first=soort==1?R(0,1):R(0,2); a.second=R(0,y.R[a.first].size()-1); } else if(q==7){ int r=R(0,2); y.dir[r]*=-1; } else if(q==8&&soort>1){ for(auto&a:y.p) a.m=false; y.p[R(0,y.p.size()-1)].m=true; } else { Zaal x; deel(x); y.p=x.p; } } }
    stil++; if(!mag(y)) continue; Model o(y); if(o.botst()) continue; ok++; auto m=o.meet(0); double s=cijfer(y,m,false); if(s>nu-25&&m.goed){ m=o.meet(1); s=cijfer(y,m,true); } if(s>=nu||(s>-1e7&&g()%1000<1000*exp((s-nu)/3))) { if(s>nu) stil=0; nu=s; z=y; } if(s>best&&m.goed){ best=s; bz=y; } if(klok()>=tijd) toon(); }
  fprintf(stderr,"%ld geprobeerd, %ld geldig\n",n,ok); }
