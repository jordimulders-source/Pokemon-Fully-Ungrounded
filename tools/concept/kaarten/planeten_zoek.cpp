// Zoekt zalen voor De Planeten (gym 8). g++ -O2 -o zoek planeten_zoek.cpp; ./zoek <soort 1|2|3> <pogingen> <zaad>
// Regels staan in planeten.py; hier alleen: tik = alles een plek verder, sprong = precies twee cellen recht, puin = terug naar het plateau.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <queue>
#include <cstring>
using namespace std; typedef pair<int,int> P;
vector<P> ring(int r,int s){ vector<P> k; int x=r,y=-s; while(y<s) k.push_back({x,y++}); while(x>s) k.push_back({x--,y++}); int n=k.size(); vector<P> u; for(int q=0;q<4;q++) for(int i=0;i<n;i++){ P p=k[i]; for(int j=0;j<q;j++) p={-p.second,p.first}; u.push_back(p);} return u; }
struct Pl{int r,f; bool mens;}; const int L=240, LED=99;
struct Zaal{ vector<P> R[3]; int dir[3]; int buiten; vector<Pl> p; vector<P> puin; };
int plek(const Zaal&z,const Pl&p,int t){ int n=z.R[p.r].size(); return (((p.f+z.dir[p.r]*t)%n)+n)%n; }
int main(int c,char**v){ int soort=atoi(v[1]); long N=atol(v[2]); mt19937 g(atoi(v[3])); auto R=[&](int a,int b){return a+int(g()%(b-a+1));}; double best=-1e9;
 vector<P> RR[3]={ring(3,1),ring(5,1),ring(7,3)};
 for(long it=0;it<N;it++){ Zaal z; for(int i=0;i<3;i++){z.R[i]=RR[i]; z.dir[i]=R(0,1)?1:-1;} int nr[3]; if(soort==1){nr[0]=1;nr[1]=1;nr[2]=0;} else if(soort==2){nr[0]=1;nr[1]=2;nr[2]=2;} else {nr[0]=R(1,2);nr[1]=R(2,3);nr[2]=R(3,4);}
  z.buiten=soort==1?1:2; bool ok=true; for(int r=0;r<3;r++) for(int i=0;i<nr[r];i++){ int n=z.R[r].size(),f=0,k; for(k=0;k<30;k++){ f=R(0,n-1); bool q=true; for(auto&a:z.p) if(a.r==r){int d=abs(a.f-f); d=min(d,n-d); if(d<4) q=false;} if(q) break; } if(k==30) ok=false; z.p.push_back({r,f,false}); }
  if(!ok) continue; int np=soort==1?0:soort==2?R(2,3):R(3,5); if(soort==3){ int k=R(nr[0],(int)z.p.size()-1); z.p[k].mens=true; }
  for(int i=0;i<np;i++){ int r=soort==3?(i==0?0:R(0,2)):R(1,2); int n=z.R[r].size(),q=R(0,n-1); P a=z.R[r][q]; if(a.second>=5&&r==2&&abs(a.first)<=4) {i--;continue;} bool k=true; for(auto&b:z.puin) {P o=z.R[b.first][b.second]; if(max(abs(o.first-a.first),abs(o.second-a.second))<2) k=false;} if(k) z.puin.push_back({r,q}); }
  int M=z.p.size(); vector<vector<P>> pos(L,vector<P>(M)); vector<vector<char>> dood(L,vector<char>(M,0)); for(int t=0;t<L;t++) for(int i=0;i<M;i++){ int q=plek(z,z.p[i],t); pos[t][i]=z.R[z.p[i].r][q]; for(auto&b:z.puin) if(b.first==z.p[i].r&&b.second==q) dood[t][i]=1; }
  int br=z.buiten==1?5:7; auto id=[&](int t,int i){return t*(M+1)+i;}; int S=L*(M+1); vector<int> d(S,1<<30),vo(S,-1); // i==M: plateau
  typedef pair<int,int> Q; priority_queue<Q,vector<Q>,greater<Q>> q; d[id(0,M)]=0; q.push({0,id(0,M)}); int eind=-1; const int H=1000;
  auto sprongen=[&](int t,int i,vector<int>&u){ u.clear(); if(i==M){ for(int j=0;j<M;j++) if(!z.p[j].mens&&!dood[t][j]&&pos[t][j].second==br&&abs(pos[t][j].first)<=(br==7?3:1)) u.push_back(j); return;} P a=pos[t][i]; for(int j=0;j<M;j++) if(j!=i&&!z.p[j].mens&&!dood[t][j]){ int x=abs(pos[t][j].first-a.first),y=abs(pos[t][j].second-a.second); if(x+y==2&&x*y==0) u.push_back(j);} if(a.second==br&&abs(a.first)<=(br==7?3:1)) u.push_back(M); };
  auto gat=[&](int t,int i){ return i<M&&z.p[i].r==0&&(pos[t][i].first==0||pos[t][i].second==0); };
  vector<int> u; while(!q.empty()){ auto [w,s]=q.top(); q.pop(); if(w>d[s]) continue; int t=s/(M+1),i=s%(M+1); if(gat(t,i)){eind=s;break;} int t2=(t+1)%L,i2=i<M&&dood[t2][i]?M:i; int n=id(t2,i2); if(w+1<d[n]){d[n]=w+1;vo[n]=s;q.push({w+1,n});} sprongen(t,i,u); for(int j:u){ n=id(t,j); if(w+H<d[n]){d[n]=w+H;vo[n]=s;q.push({w+H,n});} } }
  if(eind<0) continue; int hop=d[eind]/H,tik=d[eind]%H; 
  // kans dat een speler die maar wat doet het haalt: per kans om te springen een munt; van achter naar voren itereren
  vector<double> k(S,0); for(int r=0;r<60;r++) for(int t=L-1;t>=0;t--) for(int i=0;i<M;i++){ if(z.p[i].mens||dood[t][i]) continue; if(gat(t,i)){k[id(t,i)]=1;continue;} int t2=(t+1)%L; double a=dood[t2][i]?0:k[id(t2,i)]; sprongen(t,i,u); double b=0;int m=0; for(int j:u){ b+=j==M?0:k[id(t,j)]; m++; } k[id(t,i)]=m?.5*a+.5*b/m:a; }
  double som=0;int m=0,goed=0; for(int t=0;t<L;t++){ sprongen(t,M,u); for(int j:u){som+=k[id(t,j)];m++;goed+=k[id(t,j)]>0;} } double kans=som/max(1,m);
  double sc= soort==1? -abs(tik-14)-abs(hop-2)*50 : soort==2? -abs(hop-4)*20-max(0,tik-45)*.4-max(0,20-tik)-abs(kans-.1)*100 : min(hop,6)*14-max(0,tik-60)*.4-max(0,30-tik)-abs(log10((kans+1e-5)/.015))*9;
  if(soort>1&&(double)goed/max(1,m)>(soort==2?.8:.5)) sc-=20;
  if(sc>best){ best=sc; printf("score %.2f hop %d tik %d kans %.3f goed %d/%d dir %d %d %d planeten",sc,hop,tik,kans,goed,m,z.dir[0],z.dir[1],z.dir[2]); for(auto&a:z.p) printf(" %d:%d%s",a.r,a.f,a.mens?"m":""); printf(" puin"); for(auto&b:z.puin) printf(" %d:%d",b.first,b.second); printf(" weg"); vector<int> w; for(int s=eind;s>=0;s=vo[s]) w.push_back(s); reverse(w.begin(),w.end()); int l=-1; for(int s:w){ int i=s%(M+1),t=s/(M+1); if(i!=l) printf(" %s%d@%d",i==M?"L":"",i==M?0:i,t); l=i; } puts(""); fflush(stdout); }
 } }
