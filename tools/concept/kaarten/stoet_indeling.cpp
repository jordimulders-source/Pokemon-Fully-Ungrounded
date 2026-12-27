// Zoekt nette indelingen voor De Stoet uit hele blokken (W wagen, P groot vlak, H schot, V klein), met minstens een vrije cel ertussen: stoet_indeling <zaad> <seconden> <min stappen> <max> <max klem> <begin.txt> < zaal.txt
// zaal.txt = de zaal als tekst zonder obstakels, begin.txt = dezelfde zaal met letters W/P/H/V op de dichte cellen. Uitvoer telt een stap meer dan stoet.py. Gebruikt voor zaal 2 en 3 (27 dec).
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; typedef pair<int,int> pt;
struct S{int p;signed char n;int t[6];int wacht,wie,open;};
struct K{u a;int b;bool operator==(const K&o)const{return a==o.a&&b==o.b;}};struct HK{size_t operator()(const K&k)const{u x=(k.a^k.b*0x9E3779B97F4A7C15ull)*0xff51afd7ed558ccdull;return x^x>>32;}};
size_t CAP=22000;
struct R{int len,klem,kaal,n;};
R zaal(const vector<string>&g){int H=g.size(),W=g[0].size(),s0=-1,X=-1;vector<int> huis(6,-1),poort(W*H,-1),dicht(W*H,1),pad[2];
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){char c=g[y][x];int i=y*W+x;if(c!='#')dicht[i]=0;if(c>='a'&&c<='f')huis[c-'a']=i;if(c=='1'||c=='2')pad[c-'1'].push_back(i);if(c=='A'||c=='B')poort[i]=c-'A';if(c=='X')X=i;if(c=='s')s0=i;}
 unordered_map<K,int,HK> id;id.reserve(30000);vector<S> st;vector<pair<int,int>> rand_;vector<int> ver,eind;
 auto erbij=[&](S s,int f){for(int q=0;q<2;q++)if(pad[q].size()&&!(s.open>>q&1)){bool k=1;for(int c:pad[q]){bool z=c==s.p;for(int i=0;i<s.n;i++)z|=s.t[i]==c;k&=z;}if(k)s.open|=1<<q;}
  u a=s.p;for(int i=0;i<6;i++)a=a<<8|(i<s.n?s.t[i]+1:0);K k{a,s.wacht|s.wie<<6|s.open<<12};auto it=id.find(k);int i;if(it==id.end()){i=st.size();id[k]=i;st.push_back(s);ver.push_back(f<0?0:ver[f]+1);if(s.p==X)eind.push_back(i);}else i=it->second;if(f>=0)rand_.push_back({i,f});};
 S b{};b.p=s0;erbij(b,-1);
 for(size_t i=0;i<st.size();i++){if(st.size()>CAP)return{-2,0,0,(int)st.size()};S s=st[i];if(s.p==X)continue;for(int d:{-W,W,-1,1}){int q=s.p+d;if(q<0||q>=W*H||dicht[q]||(poort[q]>=0&&!(s.open>>poort[q]&1)))continue;int h=-1;for(int k=0;k<6;k++)if(huis[k]==q&&!(s.wie>>k&1))h=k;
  if(h>=0){S t=s;for(int k=t.n;k>0;k--)t.t[k]=t.t[k-1];t.t[0]=q;t.n++;t.wacht=t.wacht<<1|1;t.wie|=1<<h;erbij(t,i);continue;}
  bool z=0;for(int k=0;k<s.n;k++)z|=s.t[k]==q;if(z)continue;S t=s;t.p=q;int o=s.p;for(int k=0;k<t.n;k++){swap(o,t.t[k]);if(t.wacht>>k&1){t.wacht&=~(1<<k);break;}}erbij(t,i);}}
 if(eind.empty())return{-1,0,0,(int)st.size()};
 int N=st.size();vector<int> kop(N+1),lst(rand_.size());for(auto&e:rand_)kop[e.first+1]++;for(int i=0;i<N;i++)kop[i+1]+=kop[i];auto k2=kop;for(auto&e:rand_)lst[k2[e.first]++]=e.second;
 vector<char> ok(N);vector<int> q=eind;for(int e:eind)ok[e]=1;for(size_t i=0;i<q.size();i++)for(int j=kop[q[i]];j<kop[q[i]+1];j++){int r=lst[j];if(!ok[r]){ok[r]=1;q.push_back(r);}}
 int kaal=0;for(int i=0;i<N;i++)if(!ok[i]){if(!st[i].n)kaal++;else{int d=abs(st[i].t[0]-st[i].p);if(d!=1&&d!=W)kaal++;}}
 int m=1e9;for(int e:eind)m=min(m,ver[e]);return{m,N-(int)q.size(),kaal,N};}
// ---- blokken
struct B{char s;vector<pt> c;};   // W wagen, w 2x2, H hek, V hoekje aan de wand
int BW=13,BH;vector<string> T;int fence=-1;mt19937 rng;int rn(int n){return rng()%n;}
B maak(){B b;int k=rn(120);
 if(k>=100){b.s='P';int w=2+rn(5),h=2+rn(3),x=rn(BW-w+1),y=1+rn(BH-h-1);int z=rn(4);if(z<2)x=z?0:BW-w;else if(z==2)y=1;for(int i=0;i<w;i++)for(int j=0;j<h;j++)b.c.push_back({x+i,y+j});return b;}
 if(k<45){int w=3+rn(3),x=rn(BW-w+1),y=1+rn(BH-3);b.s='W';for(int i=0;i<w;i++)for(int j=0;j<2;j++)b.c.push_back({x+i,y+j});}
 else if(k<52){int x=rn(BW-1),y=1+rn(BH-3);b.s='w';for(int i=0;i<2;i++)for(int j=0;j<2;j++)b.c.push_back({x+i,y+j});}
 else if(k<60){int w=3+rn(2),x=rn(BW-w+1),y=1+rn(BH-4);b.s='W';for(int i=0;i<w;i++)for(int j=0;j<3;j++)b.c.push_back({x+i,y+j});}
 else if(k<90){b.s='H';set<pt> c;int x=rn(BW),y=1+rn(BH-1),n=1+rn(3);bool h=rn(4)>0;c.insert({x,y});for(int i=0;i<n;i++,h=!h){int l=h?1+rn(4):1+rn(3),o=rn(2)?1:-1;while(l--){h?x+=o:y+=o;c.insert({x,y});}}b.c.assign(c.begin(),c.end());}
 else{b.s='V';int w=1+rn(2);if(rn(2)){int x=rn(BW-w+1);for(int i=0;i<w;i++)b.c.push_back({x+i,1});}else{int y=1+rn(BH-1),x=rn(2)?0:BW-w;for(int i=0;i<w;i++)b.c.push_back({x+i,y});}}
 return b;}
bool goed(const vector<B>&L){static int g[20][20];memset(g,0,sizeof g);for(size_t i=0;i<L.size();i++){auto&b=L[i];for(auto[x,y]:b.c){if(x<0||x>=BW||y<1||y>=BH||y==fence)return 0;char c=T[y][x];if(c!='.')return 0;if(T[y-1][x]=='A'||T[y-1][x]=='B')return 0;if(fence>0&&y+1<BH&&T[y+1][x]=='A')return 0;
   if(b.s!='H'&&b.s!='P'&&fence>0&&y-1==fence)return 0;if(b.s!='H'&&y>1&&T[y-1][x]!='.'&&T[y-1][x]!='#')return 0;                 // niets verstoppen achter een hoog ding
   g[y][x]=i+1;}}
 for(size_t i=0;i<L.size();i++)for(auto[x,y]:L[i].c)for(int a=-1;a<2;a++)for(int b=-1;b<2;b++){int X=x+a,Y=y+b;if(X<0||X>=BW||Y<0||Y>=BH)continue;if(g[Y][X]&&g[Y][X]!=(int)i+1)return 0;}
 return 1;}
vector<string> kaart(const vector<B>&L){vector<string> t=T;for(auto&b:L)for(auto[x,y]:b.c)t[y][x]='#';vector<string> o;string r(BW+2,'#');for(int x=0;x<BW;x++)if(T[0][x]=='A'||T[0][x]=='B')r[x+1]='X';o.push_back(r);for(auto&q:t)o.push_back("#"+q+"#");string z(BW+2,'#');int c=o.back().find('s');o.back()[c]='.';z[c]='s';o.push_back(z);return o;}
int LO,HI,KM;
vector<string> T0;double kosten(const vector<B>&L,R&r){r=zaal(kaart(L));double k=0;if(r.len==-2){int vr=0;for(auto&q:kaart(L))vr+=count(q.begin(),q.end(),'.');k+=60+vr;}else if(r.len<0)k+=160;else k+=max(0,LO-r.len)+.6*max(0,r.len-HI)+max(0.,(double)r.klem/KM-1)*25+min(10,r.kaal)*5;
 int W=0,w=0,H=0,V=0;for(auto&b:L){W+=b.s=='W';w+=b.s=='w';H+=b.s=='H';V+=b.s=='V';if(b.s=='H')k+=.35*b.c.size();if(b.s=='V'&&b.c.size()==1)k+=1;}
 int P=0;for(auto&b:L)P+=b.s=='P';k+=1.8*P+.0+1.5*max(0,(int)L.size()-6)+1.5*w+1.6*H+1.2*V+(W<2?8*(2-W):0)+(W>4?3*(W-4):0);return k;}
int main(int c,char**a){int seed=atoi(a[1]);double sec=atof(a[2]);LO=atoi(a[3]);HI=atoi(a[4]);KM=atoi(a[5]);rng.seed(seed);string l;while(getline(cin,l))if(l.size())T.push_back(l);BH=T.size();T0=T;for(int y=1;y<BH;y++)if(count(T[y].begin(),T[y].end(),'#')>=12)fence=y;
 auto t0=chrono::steady_clock::now();auto nu=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 set<string> zag;vector<B> L0;vector<string> TZ=T0;{ifstream f(a[6]);vector<string> G;string l;while(getline(f,l))if(l.size())G.push_back(l);for(int y=0;y<BH;y++)for(int x=0;x<BW;x++){char ch=G[y][x];TZ[y][x]=strchr("WPHVw",ch)?'.':ch;if(!strchr("WPHVw",ch))continue;B b;b.s=ch;vector<pt> q{{x,y}};G[y][x]='.';for(size_t i=0;i<q.size();i++)for(auto[c,d]:vector<pt>{{1,0},{-1,0},{0,1},{0,-1}}){int X=q[i].first+c,Y=q[i].second+d;if(X>=0&&Y>=0&&X<BW&&Y<BH&&G[Y][X]==ch){G[Y][X]='.';q.push_back({X,Y});}}b.c=q;L0.push_back(b);}}
 while(nu()<sec){T=TZ;vector<B> L=L0;R r;for(int i=0;i<0;i++){auto M=L;M.push_back(maak());if(goed(M))L=M;}double k=kosten(L,r);double e=nu(),dur=min(sec-e,sec/4);
  double bk=1e9;vector<string> bT=T;vector<B> bL;R br;
  while(nu()<e+dur){double f=(nu()-e)/dur,T_=5*(1-f)*(1-f)+.3;auto M=L;auto Tk=T;int z=rn(12);if(z>=10){char ch='a'+rn(6);int ox=-1,oy=0;for(int y=1;y<BH;y++)for(int x=0;x<BW;x++)if(T[y][x]==ch)ox=x,oy=y;int nx=ox+rn(5)-2,ny=oy+rn(5)-2;if(nx<0||nx>=BW||ny<1||ny>=BH-1||ny==fence||(ny<fence)!=(oy<fence)||T[ny][nx]!='.'||T[ny-1][nx]=='A'||T[ny-1][nx]=='B')continue;T[oy][ox]='.';T[ny][nx]=ch;}else if(z<3||M.empty())M.push_back(maak());else if(z<5)M.erase(M.begin()+rn(M.size()));else if(z<7)M[rn(M.size())]=maak();else{auto&b=M[rn(M.size())];int dx=rn(3)-1,dy=rn(3)-1;if(b.s=='V'||b.s=='P')continue;for(auto&p:b.c)p.first+=dx,p.second+=dy;}
   if(!goed(M)){T=Tk;continue;}R q;double n=kosten(M,q);if(n<=k||exp((k-n)/T_)>(rng()%100000)/1e5){L=M;k=n;r=q;if(k<bk)bk=k,bL=L,br=r,bT=T;
    if(r.len>=LO&&r.klem<=KM&&!r.kaal){auto g=kaart(L);string s;for(int y=1;y<(int)g.size()-1;y++){for(int x=1;x<=BW;x++){char ch=g[y][x];if(ch=='#'&&y>1&&y-1!=fence)for(auto&b:L)for(auto p:b.c)if(p==pt{x-1,y-1})ch=b.s;s+=ch;}s+='\n';}if(zag.insert(s).second&&k<40)printf("%.1f len %d klem %d standen %d\n%s\n",k,r.len,r.klem,r.n,s.c_str());}}else T=Tk;}
 T=bT;fprintf(stderr,"BEST %.1f len %d klem %d kaal %d n %d\n",bk,br.len,br.klem,br.kaal,br.n);auto g=kaart(bL);for(int y=1;y<(int)g.size()-1;y++)fprintf(stderr,"%s\n",g[y].c_str());}
}
