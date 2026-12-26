// Zoekt zalen voor De Stoet (heuvelklimmen op willekeurige plattegronden): stoet_maak <2|3> <seed> <seconden>; 2 = vier dansers, 3 = zes dansers met een hek halverwege. De gekozen zalen staan in stoet.py.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; mt19937 R;int rnd(int a,int b){return a+R()%(b-a+1);}
struct K{u a;u b;bool operator==(const K&o)const{return a==o.a&&b==o.b;}};struct HK{size_t operator()(const K&k)const{u x=(k.a^k.b*0x9E3779B97F4A7C15ull)*0xff51afd7ed558ccdull;return x^x>>32;}};
struct S{int p;int n;int t[6];int pend,mask,lat;u ord;};
struct Uit{bool op=0;int st=0,vast=0,nul=0,stap=0,win=0,tot=0;set<int> em;string vol;};
int W,H;
Uit los(const vector<string>&g,size_t lim,bool orde){Uit o;vector<int> home(6,-1),poort(W*H,-1),muur(W*H,1);vector<int> pad[3];int s0=0,X=0,n=0;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){char ch=g[y][x];int i=y*W+x;if(ch!='#')muur[i]=0;if(ch>='a'&&ch<='f'){home[ch-'a']=i;n++;}if(ch>='1'&&ch<='3')pad[ch-'1'].push_back(i);if(ch>='A'&&ch<='C')poort[i]=ch-'A';if(ch=='X')X=i;if(ch=='s')s0=i;}
 unordered_map<K,int,HK> id;id.reserve(lim);vector<S> st;vector<int> van,dist,eind;vector<pair<int,int>> e;
 auto add=[&](S s,int f){for(int q=0;q<3;q++)if(pad[q].size()&&!(s.lat>>q&1)){bool k=1;for(int c:pad[q])k&=c==s.p||count(s.t,s.t+s.n,c);if(k)s.lat|=1<<q;}u a=s.p;for(int i=0;i<6;i++)a=a<<8|(i<s.n?s.t[i]+1:0);K k{a,(u)(s.pend|s.mask<<6|s.lat<<12)|(orde?s.ord<<16:0)};auto it=id.find(k);int i;if(it==id.end()){i=st.size();id[k]=i;st.push_back(s);van.push_back(f);dist.push_back(f<0?0:dist[f]+1);if(s.p==X){eind.push_back(i);o.em.insert(s.mask);}}else i=it->second;if(f>=0)e.push_back({i,f});};
 S b{};b.p=s0;add(b,-1);int D[4]={-W,W,-1,1};size_t i=0;
 for(;i<st.size()&&st.size()<lim;i++){S s=st[i];if(s.p==X)continue;for(int d:D){int q=s.p+d;if(q<0||q>=W*H||muur[q])continue;if(poort[q]>=0&&!(s.lat>>poort[q]&1))continue;int h=-1;for(int k=0;k<6;k++)if(home[k]==q&&!(s.mask>>k&1))h=k;
  if(h>=0){S t=s;for(int k=t.n;k;k--)t.t[k]=t.t[k-1];t.t[0]=q;t.n++;t.pend=t.pend<<1|1;t.mask|=1<<h;t.ord=t.ord<<3|(h+1);add(t,i);continue;}
  if(count(s.t,s.t+s.n,q))continue;S t=s;t.p=q;int w=s.p;for(int k=0;k<t.n;k++){swap(w,t.t[k]);if(t.pend>>k&1){t.pend&=~(1<<k);break;}}add(t,i);}}
 o.st=st.size();if(i<st.size()||eind.empty())return o;o.op=1;
 vector<int> kop(st.size()+1);for(auto&q:e)kop[q.first+1]++;for(size_t j=0;j<st.size();j++)kop[j+1]+=kop[j];vector<int> r(e.size()),c2(kop);for(auto&q:e)r[c2[q.first]++]=q.second;
 vector<char> ok(st.size());vector<int> q=eind;for(int x:eind)ok[x]=1;for(size_t j=0;j<q.size();j++)for(int k=kop[q[j]];k<kop[q[j]+1];k++)if(!ok[r[k]]){ok[r[k]]=1;q.push_back(r[k]);}
 o.vast=st.size()-q.size();for(size_t j=0;j<st.size();j++)if(!ok[j]&&!st[j].mask)o.nul++;o.stap=1e9;int be=0;for(int x:eind)if(dist[x]<o.stap)o.stap=dist[x],be=x;
 {u w=st[be].ord;while(w){o.vol=char('a'+(w&7)-1)+o.vol;w>>=3;}}
 if(orde){set<u> A,B;for(size_t j=0;j<st.size();j++)if(st[j].n==n){A.insert(st[j].ord);if(ok[j])B.insert(st[j].ord);}o.win=B.size();o.tot=A.size();}
 return o;}
int main(int c,char**v){int soort=atoi(v[1]);R.seed(atoi(v[2]));double T=atof(v[3]);auto t0=chrono::steady_clock::now();W=13;H=soort==2?11:14;double best=0;
 if(soort==0){vector<string> g;string l;while(getline(cin,l))g.push_back(l);W=g[0].size();H=g.size();Uit o=los(g,8000000,atoi(v[2]));printf("op %d standen %d vast %d (%.0f%%) nul %d stap %d volg %s win %d/%d\n",o.op,o.st,o.vast,100.*o.vast/max(1,o.st),o.nul,o.stap,o.vol.c_str(),o.win,o.tot);return 0;}

 struct L{int ex,gx;vector<array<int,4>> b;vector<int> d;vector<vector<int>> t;};int my=7,n=soort==2?4:6;static int B[][2]={{2,2},{3,2},{2,2},{4,2},{2,3},{3,3},{1,1},{1,2},{1,3},{3,2},{2,1},{3,1}};
 auto blok=[&]{auto&q=B[rnd(0,11)];return array<int,4>{rnd(0,W-q[0]),rnd(2,H-1-q[1]),q[0],q[1]};};
 auto slang=[&](int m,int y0,int y1){for(;;){vector<int> r{rnd(y0,y1)*W+rnd(0,W-1)};while((int)r.size()<m){vector<int> o;for(int d:{-1,1,-W,W}){int q=r.back()+d,y=q/W,x=q%W;if(q<0||y<y0||y>y1||abs(x-r.back()%W)>1)continue;if(!count(r.begin(),r.end(),q))o.push_back(q);}if(o.empty())break;r.push_back(o[R()%o.size()]);}if((int)r.size()==m)return r;}};
 auto dans=[&](int i){int y=soort==2?rnd(2,H-3):i<2?rnd(2,my-1):rnd(my+1,H-3);return y*W+rnd(0,W-1);};
 auto maak=[&]{L l;l.ex=rnd(2,10);l.gx=rnd(1,11);int k=soort==2?rnd(5,9):rnd(6,11);while(k--)l.b.push_back(blok());for(int i=0;i<n;i++)l.d.push_back(dans(i));if(soort==2)l.t={slang(5,2,H-2)};else l.t={slang(5,my+1,H-2),slang(7,2,my-1)};return l;};
 auto teken=[&](const L&l,vector<string>&g){g.assign(H,string(W,'.'));for(int x=0;x<W;x++)g[0][x]=g[1][x]='#';if(soort==3){for(int x=0;x<W;x++)g[my][x]='#';}
  for(auto&q:l.b)for(int y=q[1];y<q[1]+q[3];y++)for(int x=q[0];x<q[0]+q[2];x++){if(g[y][x]=='#')return false;g[y][x]='#';}
  g[0][l.ex]='X';g[1][l.ex]=soort==2?'A':'B';if(soort==3)g[my][l.gx]='A';if(g[2][l.ex]=='#'||g[H-1][6]=='#')return false;g[H-1][6]='s';if(soort==3&&(g[my-1][l.gx]=='#'||g[my+1][l.gx]=='#'))return false;
  vector<char> z(W*H);vector<int> q{(H-1)*W+6};z[q[0]]=1;for(size_t i=0;i<q.size();i++)for(int d:{-1,1,-W,W}){int p=q[i]+d;if(p<0||p>=W*H||z[p]||g[p/W][p%W]=='#')continue;if(abs(d)==1&&p/W!=q[i]/W)continue;z[p]=1;q.push_back(p);}int gat=0;for(int i=0;i<W*H;i++)if(!z[i]&&g[i/W][i%W]!='#'){g[i/W][i%W]='#';gat++;}if(gat>6||g[0][l.ex]=='#')return false;
  for(size_t t=0;t<l.t.size();t++)for(size_t i=0;i<l.t[t].size();i++){int p=l.t[t][i];if(g[p/W][p%W]=='#')return false;if(i%2==0){if(g[p/W][p%W]!='.')return false;g[p/W][p%W]='1'+t;}}
  for(int i=0;i<n;i++){int p=l.d[i];if(g[p/W][p%W]!='.')return false;g[p/W][p%W]='a'+i;}return true;};
 auto punt=[&](const L&l,vector<string>&g,Uit&o){if(!teken(l,g))return -1.;int vr=0;for(auto&r:g)for(char c:r)vr+=c!='#';double vf=min(1.,vr/(soort==2?82.:104.));vf*=vf*vf;if(soort==3)for(int i=0;i<5;i+=2)if(abs(l.t[0][i]%W-l.gx)>6)return -1.;for(int i=0;i<(int)l.t.back().size();i+=2)if(abs(l.t.back()[i]%W-l.ex)>6||l.t.back()[i]/W>6)return -1.;o=los(g,soort==2?120000:900000,soort==2);if(!o.op)return o.st>=(soort==2?120000:900000)?-1.:0.;double f=(double)o.vast/o.st,sc=min(1.,o.stap/(soort==2?55.:95.));if(o.nul||o.em.size()>1||*o.em.begin()!=(1<<n)-1)return .1*sc*vf;
  if(soort==2)return vf*sc*(1-fabs(f-.4))*(1.1-(double)o.win/max(1,o.tot))*min(1.,o.tot/14.)*min(1.,(1+o.win)/3.);return vf*sc*(1-fabs(f-.5))*(o.st>9e5?.95:1);};
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){L l;vector<string> g;Uit o;double p=-1;while(p<0){l=maak();p=punt(l,g,o);}
  for(int it=0,dood=0;dood<(soort==2?500:220)&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T;it++){L m=l;for(int k=rnd(1,2);k;k--)switch(rnd(0,6)){case 0:if(m.b.size())m.b.erase(m.b.begin()+R()%m.b.size());break;case 1:m.b.push_back(blok());break;case 2:case 3:if(m.b.size())m.b[R()%m.b.size()]=blok();break;case 4:{int i=R()%n;m.d[i]=dans(i);break;}case 5:{int i=R()%m.t.size();m.t[i]=soort==2?slang(5,2,H-2):i?slang(7,2,my-1):slang(5,my+1,H-2);break;}case 6:if(rnd(0,1))m.ex=rnd(2,10);else m.gx=rnd(1,11);}
   vector<string> g2;Uit o2;double q=punt(m,g2,o2);if(q<0)continue;if(q>=p){if(q>p)dood=0;p=q;l=m;g=g2;o=o2;}else dood++;}
  if(p>best*.93){best=max(best,p);printf("== %.3f standen %d vast %.0f%% stap %d volg %s win %d/%d\n",p,o.st,100.*o.vast/o.st,o.stap,o.vol.c_str(),o.win,o.tot);for(auto&r:g)puts(r.c_str());fflush(stdout);}
 }}
