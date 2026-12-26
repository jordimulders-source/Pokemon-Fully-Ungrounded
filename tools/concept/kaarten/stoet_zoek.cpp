// Bewijst dat je in de zalen van De Stoet nooit vastloopt en geeft de kortste oplossing. Gebruikt door stoet.py; zalen gevonden met stoet_maak.cpp.
// Invoer (stdin): zalen als tekst, gescheiden door een lege regel. # dicht, a-f danser, 1 2 trom van groep 1/2, A B poort van die groep, X uitgang, s start.
// Een stand = plek van de speler + plek van iedereen in de staart + wie er al bij is + wie nog naast de rij staat + welke poorten open zijn; zelfde regels als src/gym_stoet.c.
// Elke stand waaruit de uitgang niet meer haalbaar is, moet een staart hebben: dan staat er altijd een danser naast je die je kunt aanspreken om opnieuw te beginnen.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u;
struct S{int p;vector<int> t;int wacht,wie,open;};
struct K{u a;int b;bool operator==(const K&o)const{return a==o.a&&b==o.b;}};struct HK{size_t operator()(const K&k)const{u x=(k.a^k.b*0x9E3779B97F4A7C15ull)*0xff51afd7ed558ccdull;return x^x>>32;}};
int zaal(const vector<string>&g,int nr){int H=g.size(),W=g[0].size(),s0=-1,X=-1,n=0;vector<int> huis(6,-1),poort(W*H,-1),dicht(W*H,1),pad[2];
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){char c=g[y][x];int i=y*W+x;if(c!='#')dicht[i]=0;if(c>='a'&&c<='f'){huis[c-'a']=i;n++;}if(c=='1'||c=='2')pad[c-'1'].push_back(i);if(c=='A'||c=='B')poort[i]=c-'A';if(c=='X')X=i;if(c=='s')s0=i;}
 unordered_map<K,int,HK> id;vector<S> st;vector<vector<int>> rug;vector<int> van,ver,eind;
 auto erbij=[&](S s,int f){for(int q=0;q<2;q++)if(pad[q].size()&&!(s.open>>q&1)){bool k=1;for(int c:pad[q])k&=c==s.p||count(s.t.begin(),s.t.end(),c);if(k)s.open|=1<<q;}
  u a=s.p;for(int i=0;i<6;i++)a=a<<8|(i<(int)s.t.size()?s.t[i]+1:0);K k{a,s.wacht|s.wie<<6|s.open<<12};auto it=id.find(k);int i;if(it==id.end()){i=st.size();id[k]=i;st.push_back(s);rug.push_back({});van.push_back(f);ver.push_back(f<0?0:ver[f]+1);if(s.p==X)eind.push_back(i);}else i=it->second;if(f>=0)rug[i].push_back(f);};
 erbij({s0,{},0,0,0},-1);
 for(size_t i=0;i<st.size();i++){S s=st[i];if(s.p==X)continue;for(int d:{-W,W,-1,1}){int q=s.p+d;if(q<0||q>=W*H||(abs(d)==1&&q/W!=s.p/W)||dicht[q]||(poort[q]>=0&&!(s.open>>poort[q]&1)))continue;int h=-1;for(int k=0;k<6;k++)if(huis[k]==q&&!(s.wie>>k&1))h=k;
  if(h>=0){S t=s;t.t.insert(t.t.begin(),q);t.wacht=t.wacht<<1|1;t.wie|=1<<h;erbij(t,i);continue;}                              // aanspreken: vooraan in de rij, stapt er bij de volgende stap in
  if(count(s.t.begin(),s.t.end(),q))continue;S t=s;t.p=q;int o=s.p;for(size_t k=0;k<t.t.size();k++){swap(o,t.t[k]);if(t.wacht>>k&1){t.wacht&=~(1<<k);break;}}erbij(t,i);}}
 vector<char> ok(st.size());vector<int> q=eind;for(int e:eind)ok[e]=1;for(size_t i=0;i<q.size();i++)for(int r:rug[q[i]])if(!ok[r]){ok[r]=1;q.push_back(r);}
 int kaal=0;for(size_t i=0;i<st.size();i++){kaal+=!ok[i]&&st[i].t.empty();if(!ok[i]&&st[i].t.size()){int d=abs(st[i].t[0]-st[i].p);if(d!=1&&d!=W)kaal++;}}
 printf("ZAAL %d dansers %d standen %zu klem %zu klem_zonder_uitweg %d\n",nr,n,st.size(),st.size()-q.size(),kaal);if(eind.empty())return 1;
 int e=*min_element(eind.begin(),eind.end(),[&](int a,int b){return ver[a]<ver[b];});vector<int> w;for(int i=e;i>=0;i=van[i])w.push_back(i);printf("PAD");for(int i=w.size()-1;i>=0;i--){int k=w[i],nieuw=i+1<(int)w.size()?st[k].wie&~st[w[i+1]].wie:0,l=-1;for(int j=0;j<6;j++)if(nieuw>>j&1)l=j;printf(" %d,%d,%d",st[k].p%W,st[k].p/W,l);}puts("");return kaal;}
int main(){vector<vector<string>> Z(1);string l;while(getline(cin,l)){if(l.empty())Z.push_back({});else Z.back().push_back(l);}int f=0,n=0;for(auto&z:Z)if(z.size())f|=zaal(z,n++);return f;}
