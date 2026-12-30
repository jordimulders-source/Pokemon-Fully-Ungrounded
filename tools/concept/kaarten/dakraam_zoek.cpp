// Zoeker en meter voor de zalen van Het Dakraam; aanroep en uitleg: dakraam_zoek.py
// meet < zaal   |   zoek R dub luiken_west luiken_oost start doel(-1 = vrij) Lmin Lmax seconden seed
#include <bits/stdc++.h>
#include <chrono>
using namespace std; typedef unsigned char u8;
enum{W_,O_,BLAD,HAAG,RANK,LIFT};
struct E{u8 s=W_,k=0,t=0;};
struct Z{int R,n,dub; int side[6],lc[6],lr[6]; int gat[2]; E h[2][4],v[3][3]; vector<int> t[3][4]; int st,go;};
mt19937 rg(1); double rnd(){return (rg()>>5)/134217728.0;} int ri(int n){return rg()%n;}
struct G{int a[2];};
struct Res{bool ok=false;int L=0,M=0,vak=0,tegen=0,dubbel=0,haag=0,keus=0,fout=0,kort=0,sp=0,lift=0; double wild=0,denk=0; vector<string> pad; vector<int> dist; vector<vector<int>> opt; int s0;};
static inline bool ho(const Z&z,const E&e,const int*w){ if(e.s==O_)return 1; if(e.s==W_)return 0; bool o=w[z.side[e.k]]==e.k; return e.s==BLAD?o:!o;}
void eval(const Z&z,Res&r,bool vol){
  int n=z.n, P=3*z.R; int g0=-1,g1=-1; for(int i=0;i<n;i++){ if(z.side[i]==0&&g0<0)g0=i; if(z.side[i]==1&&g1<0)g1=i;}
  int b1=z.dub?n:1; auto enc=[&](int p,int a,int b){return (p*7+a)*7+(z.dub?b:0);};
  static int D[12*49],id[12*49],pr[12*49]; fill(D,D+12*49,-1); fill(id,id+12*49,-1);
  // macrostanden: componenten
  struct MS{vector<int> p;int w[2];}; static vector<MS> ms; ms.clear(); vector<vector<int>> opt; vector<vector<array<int,3>>> how;
  auto comp=[&](int p,int*w)->int{int e=enc(p,w[0],w[1]); if(id[e]>=0)return id[e]; int m=ms.size(); ms.push_back({}); ms[m].w[0]=w[0];ms[m].w[1]=w[1]; vector<int> q={p}; id[e]=m;
    for(size_t i=0;i<q.size();i++){int c=q[i]%3,y=q[i]/3; auto go=[&](int c2,int y2){int e2=enc(y2*3+c2,w[0],w[1]); if(id[e2]<0){id[e2]=m;q.push_back(y2*3+c2);}};
      if(c<2&&ho(z,z.h[c][y],w))go(c+1,y); if(c>0&&ho(z,z.h[c-1][y],w))go(c-1,y);
      auto vo=[&](const E&e){return e.s==O_||(e.s==RANK&&w[z.side[e.k]]==e.k);};
      if(y<z.R-1&&vo(z.v[c][y]))go(c,y+1); if(y>0&&vo(z.v[c][y-1]))go(c,y-1);} ms[m].p=q; return m;};
  int w0[2]={g0,z.dub?g1:0}; r.s0=comp(z.st,w0); 
  for(size_t m=0;m<ms.size();m++){ opt.push_back({}); how.push_back({}); int w[2]={ms[m].w[0],ms[m].w[1]}; vector<int> pp=ms[m].p;
    auto add=[&](int p2,int t,int vk){int x[2]={w[0],w[1]}; x[z.side[t]]=t; int q=comp(p2,x); if(find(opt[m].begin(),opt[m].end(),q)==opt[m].end()){opt[m].push_back(q);how[m].push_back({t,vk,p2});}};
    for(int p:pp){int c=p%3,y=p/3; for(int t:z.t[c][y]) if(w[z.side[t]]!=t) add(p,t,p);
      if(y<z.R-1){const E&e=z.v[c][y]; if(e.s==LIFT&&e.t==e.k&&w[z.side[e.k]]!=e.k)add(p+3,e.k,p);}
      if(y>0){const E&e=z.v[c][y-1]; if(e.s==LIFT&&e.t!=e.k&&w[z.side[e.k]]==e.k)add(p-3,e.t,p);} } if(ms.size()>400)return;}
  int M=ms.size(); r.M=M; vector<char> E_(M,0); for(int m=0;m<M;m++)for(int p:ms[m].p)if(p==z.go)E_[m]=1;
  vector<vector<int>> rv(M); for(int m=0;m<M;m++)if(!E_[m])for(int q:opt[m])rv[q].push_back(m);
  vector<int> d(M,-1),np(M,0); vector<int> q; for(int m=0;m<M;m++)if(E_[m]){d[m]=0;q.push_back(m);} for(size_t i=0;i<q.size();i++)for(int a:rv[q[i]])if(d[a]<0){d[a]=d[q[i]]+1;q.push_back(a);}
  for(int m=0;m<M;m++)if(d[m]<0)return; r.L=d[r.s0]; if(!r.L)return;
  for(int i:q){ if(E_[i])np[i]=1; else for(int b:opt[i])if(d[b]==d[i]-1)np[i]=min(999,np[i]+np[b]);} r.sp=np[r.s0];
  // langs een kortste oplossing
  int m=r.s0; int vorig=-1; int cnt[6]={0}; int mx=0; auto top=[&](int m){int t=0;for(int p:ms[m].p)t=max(t,p/3);return t;}; mx=top(m); int cur=z.st;
  // afstand binnen de component (vakstappen)
  auto dst=[&](int m,int a,int b){ vector<int> dd(12,-1); vector<int> qq={a}; dd[a]=0; const int*w=ms[m].w; for(size_t i=0;i<qq.size();i++){int c=qq[i]%3,y=qq[i]/3; auto go=[&](int p){if(dd[p]<0){dd[p]=dd[qq[i]]+1;qq.push_back(p);}}; if(c<2&&ho(z,z.h[c][y],w))go(qq[i]+1); if(c>0&&ho(z,z.h[c-1][y],w))go(qq[i]-1); auto vo=[&](const E&e){return e.s==O_||(e.s==RANK&&w[z.side[e.k]]==e.k);}; if(y<z.R-1&&vo(z.v[c][y]))go(qq[i]+3); if(y>0&&vo(z.v[c][y-1]))go(qq[i]-3);} return dd[b];};
  set<int> gez; gez.insert(m);
  while(!E_[m]){ int f=0,vrij=0; int beste=-1; for(size_t i=0;i<opt[m].size();i++){int b=opt[m][i]; if(d[b]>=d[m]){f++; if(b!=vorig)vrij++;} else if(beste<0)beste=i;}
    r.keus+=opt[m].size(); r.fout+=f; if(vrij>=1)r.kort++; auto h=how[m][beste]; cnt[h[0]]++; if(cnt[h[0]]==2)r.dubbel++; int b=opt[m][beste]; r.vak+=dst(m,cur,h[1])+1; cur=h[2]; if(h[1]!=h[2])r.lift++;
    if(top(b)<top(m))r.tegen++; char s[64]; sprintf(s,"%c@%d,%d%s[%zu/%d]","ABCDEF"[h[0]],h[1]%3,h[1]/3,h[1]!=h[2]?"~":"",opt[m].size(),f); if(vol)r.pad.push_back(s); vorig=m; m=b; }
  r.vak+=dst(m,cur,z.go);
  // hagen die op de oplossing nodig dicht/open zijn: tel hoe vaak een zet nodig is om een haag weg te krijgen (haag naast huidige component)
  r.ok=true; r.dist=d; r.opt=opt;
  // willekeurige speler
  if(M<=220){ vector<vector<double>> A(M,vector<double>(M+1,0)); for(int i=0;i<M;i++){A[i][i]=1; if(!E_[i]){A[i][M]=1; for(int b:opt[i])A[i][b]-=1.0/opt[i].size();}}
    for(int i=0;i<M;i++){int p=i;for(int j=i+1;j<M;j++)if(fabs(A[j][i])>fabs(A[p][i]))p=j; swap(A[i],A[p]); double x=A[i][i]; if(fabs(x)<1e-12)return; for(int j=i+1;j<M;j++)if(A[j][i]!=0){double y=A[j][i]/x; for(int k=i;k<=M;k++)A[j][k]-=y*A[i][k];}}
    vector<double>x(M); for(int i=M-1;i>=0;i--){double y=A[i][M];for(int k=i+1;k<M;k++)y-=A[i][k]*x[k];x[i]=y/A[i][i];} r.wild=x[r.s0]; }
  // speler met geheugen: kiest iets dat hij nog niet zag, anders terug naar de dichtstbijzijnde stand met iets nieuws
  int N=vol?4000:24; double som=0; for(int it=0;it<N;it++){ vector<char> z_(M,0); int m=r.s0; z_[m]=1; int st=0; while(!E_[m]){ 
      vector<int> dd(M,-1),qq={m},va(M,-1); dd[m]=0; int doel=-1; vector<int> kand; int dl=1e9; for(size_t i=0;i<qq.size()&&dd[qq[i]]<dl;i++){vector<int> o=opt[qq[i]]; for(int b:o){ if(dd[b]<0){dd[b]=dd[qq[i]]+1; va[b]=qq[i]; if(!z_[b]){kand.push_back(b);dl=dd[b];} else qq.push_back(b);} }}
      if(kand.empty())break; doel=kand[ri(kand.size())]; st+=dd[doel]; m=doel; z_[m]=1;} som+=st;} r.denk=som/N;
}
double score(const Z&z,Res&r,int L0,int L1){ if(z.dub)for(int c=0;c<3;c++)for(int y=0;y<z.R-1;y++){int a=0,b=0;for(int t:z.t[c][y])(z.side[t]?b:a)++; if((c==0&&b>1)||(c==1&&(a>1||b>1))||(c==2&&a>1))return -1e6;} eval(z,r,false); if(!r.ok)return -1e9; bool u[6]={0}; int ne=0,hg=0,lf=0,kap=0; for(int y=0;y<z.R;y++)for(int c=0;c<2;c++){auto&e=z.h[c][y]; if(e.s>=BLAD){u[e.k]=1;ne++;hg+=e.s==HAAG;}} for(int y=0;y<z.R-1;y++)for(int c=0;c<3;c++){auto&e=z.v[c][y]; if(e.s>=BLAD){u[e.k]=1;ne++;lf+=e.s==LIFT;}} for(int i=0;i<z.n;i++)if(!u[i])return -1e6;
  for(int c=0;c<3;c++)for(int y=0;y<z.R;y++)kap+=z.t[c][y].size(); if(z.t[z.go%3][z.go/3].size()>1)return -1e6;
  double s=3.0*min(r.L,L1)-6*max(0,r.L-L1)-3*max(0,L0-r.L)+2*min(12.,log2(1+r.wild))+2.0*min(r.denk,60.)+.3*r.M+2.5*r.tegen+2*r.dubbel+2.2*r.kort-1.2*max(0,r.sp-1)-.6*max(0,kap-(z.R*3+1))-.5*max(0,r.vak-2*r.L)+1.5*min(lf,2)+1.0*min(hg,2)+2*min(r.lift,2); return s;}
E rh(Z&z,int c,int y){E e; vector<int>k; for(int i=0;i<z.n;i++)if(z.lc[i]==c&&(z.lr[i]==y||z.lr[i]==y-1))k.push_back(i); if(k.size()&&rnd()<.65){e.s=z.gat[c]?HAAG:BLAD;e.k=k[ri(k.size())];} else e.s=ri(3)==0?O_:W_; return e;}
E rv_(Z&z,int c,int y){E e; vector<int>k; for(int i=0;i<z.n;i++)if(z.lr[i]==y&&(z.lc[i]==c||z.lc[i]==c-1))k.push_back(i); double q=rnd(); if(k.size()&&q<.42){e.s=RANK;e.k=k[ri(k.size())];} else if(k.size()&&q<.72){e.s=LIFT;e.k=k[ri(k.size())]; if(rnd()<.6)e.t=e.k; else {vector<int>o;for(int i=0;i<z.n;i++)if(z.side[i]==z.side[e.k])o.push_back(i); e.t=o[ri(o.size())];}} else e.s=ri(5)==0?O_:W_; return e;}
void fix(Z&z){for(int c=0;c<3;c++)for(int y=0;y<z.R-1;y++)if(z.v[c][y].s==LIFT){auto&t=z.t[c][y];int k=z.v[c][y].t; t.erase(remove(t.begin(),t.end(),k),t.end()); t.insert(t.begin(),k); if(t.size()>2)t.resize(2);}}
void rt(Z&z,int c,int y){auto&t=z.t[c][y]; t.clear(); for(int i=0;i<2;i++)if(rnd()<.42){int k=ri(z.n); if(t.empty()||t[0]!=k)t.push_back(k);}}
void druk(const Z&z){ printf("{'R':%d,'n':%d,'dub':%d,'luik':[",z.R,z.n,z.dub); for(int i=0;i<z.n;i++)printf("(%d,%d),",z.lc[i],z.lr[i]); printf("],'gat':['%s','%s'],'hor':{",z.gat[0]?"bed":"water",z.gat[1]?"bed":"water");
  auto pe=[&](const E&e){ if(e.s==W_)printf("'w'"); else if(e.s==O_)printf("'o'"); else if(e.s==LIFT)printf("('lift',%d,%d)",e.k,e.t); else printf("('%s',%d)",e.s==BLAD?"blad":e.s==HAAG?"haag":"rank",e.k);};
  for(int y=0;y<z.R;y++)for(int c=0;c<2;c++){printf("(%d,%d):",c,y);pe(z.h[c][y]);printf(",");} printf("},'ver':{"); for(int y=0;y<z.R-1;y++)for(int c=0;c<3;c++){printf("(%d,%d):",c,y);pe(z.v[c][y]);printf(",");} printf("},'touw':{"); for(int y=0;y<z.R;y++)for(int c=0;c<3;c++){printf("(%d,%d):[",c,y);for(int t:z.t[c][y])printf("%d,",t);printf("],");} printf("},'start':(%d,0),'doel':(%d,%d)}\n",z.st%3,z.go%3,z.go/3);}
void toon(const Res&r){printf("  L %d M %d wild %.0f denk %.1f tegen %d dubbel %d keuzes %d fout %d lokstap %d kortste-paden %d vakken %d lift %d |",r.L,r.M,r.wild,r.denk,r.tegen,r.dubbel,r.keus,r.fout,r.kort,r.sp,r.vak,r.lift); for(auto&s:r.pad)printf(" %s",s.c_str()); puts("");}
Z lees(){Z z; int nw; cin>>z.R>>z.n>>z.dub; for(int i=0;i<z.n;i++){cin>>z.lc[i]>>z.lr[i]; z.side[i]=z.dub?z.lc[i]:0;} cin>>z.gat[0]>>z.gat[1]; auto le=[&](){E e;int a,b,c;cin>>a>>b>>c;e.s=a;e.k=b;e.t=c;return e;}; for(int y=0;y<z.R;y++)for(int c=0;c<2;c++)z.h[c][y]=le(); for(int y=0;y<z.R-1;y++)for(int c=0;c<3;c++)z.v[c][y]=le(); for(int y=0;y<z.R;y++)for(int c=0;c<3;c++){cin>>nw;z.t[c][y].resize(nw);for(int&t:z.t[c][y])cin>>t;} cin>>z.st>>z.go; return z;}
int main(int n,char**a){ if(string(a[1])=="meet"){Z z=lees();Res r;eval(z,r,true);if(!r.ok)puts("  niet goed");else toon(r);return 0;}
  int R=atoi(a[2]),dub=atoi(a[3]),nw=atoi(a[4]),no=atoi(a[5]),st=atoi(a[6]),go=atoi(a[7]),L0=atoi(a[8]),L1=atoi(a[9]); double T=atof(a[10]); rg.seed(atoi(a[11])); auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  vector<pair<double,Z>> B; while(el()<T){ Z z; z.R=R;z.dub=dub;z.n=nw+no; z.st=st; z.go=3*(R-1)+(go<0?ri(3):go); vector<pair<int,int>> h; if(dub){ vector<int> a_,b_; for(int i=0;i<R-1;i++){a_.push_back(i);b_.push_back(i);} shuffle(a_.begin(),a_.end(),rg);shuffle(b_.begin(),b_.end(),rg); for(int i=0;i<nw;i++)h.push_back({0,a_[i]}); for(int i=0;i<no;i++)h.push_back({1,b_[i]});} else {for(int c=0;c<2;c++)for(int y=0;y<R-1;y++)h.push_back({c,y}); shuffle(h.begin(),h.end(),rg);}
    for(int i=0;i<z.n;i++){z.lc[i]=h[i].first;z.lr[i]=h[i].second;z.side[i]=dub?z.lc[i]:0;} z.gat[0]=ri(2);z.gat[1]=1-z.gat[0]; double s; int tr=0; do{for(int y=0;y<R;y++)for(int c=0;c<2;c++)z.h[c][y]=rh(z,c,y); for(int y=0;y<R-1;y++)for(int c=0;c<3;c++)z.v[c][y]=rv_(z,c,y); for(int y=0;y<R;y++)for(int c=0;c<3;c++)rt(z,c,y); fix(z); Res r; s=score(z,r,L0,L1);}while(s<-9e5&&++tr<20000&&el()<T);
    if(s<-9e5)continue; int stil=0; double tt=el(); while(stil<6000&&el()<T){ Z y=z; int k=1+(rnd()<.5)+(rnd()<.25)+(rnd()<.2); while(k--){int d=ri(3); if(d==0){int c=ri(2),q=ri(R);y.h[c][q]=rh(y,c,q);} else if(d==1){int c=ri(3),q=ri(R-1);y.v[c][q]=rv_(y,c,q);} else rt(y,ri(3),ri(R));} fix(y); Res r; double q=score(y,r,L0,L1); stil++; if(q>=s){if(q>s+1e-9+(r.denk*0))stil=max(0,stil-3000); s=q;z=y;}}
    Res r; eval(z,r,true); B.push_back({s,z}); sort(B.begin(),B.end(),[](auto&p,auto&q){return p.first>q.first;}); if(B.size()>5)B.resize(5);}
  for(auto&b:B){printf("%.1f ",b.first);druk(b.second);Res r;eval(b.second,r,true);toon(r);} }
