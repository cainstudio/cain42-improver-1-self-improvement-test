// One lineage of the matched improver test. rawX: what was proposed before the acceptance check. usage: lineage3 SEED B M GENERATIONS STREAMS GATEWORLDS
// Every upgrade spends exactly M practice episodes of B trials, plus the same fixed acceptance check, which no improver can reach.
// A_k: improver k-1 upgrades ITSELF. F_k: the ORIGINAL improver does every upgrade (same compute, same practice streams).
// CAP_k.j: improver A_k upgrades the same original I0, from practice stream j that is the same for every k. This is improvement capacity.
#include "meta.h"
#include <ctime>
int main(int c,char**v){u64 s=atoi(v[1]);int B=atoi(v[2]),M=atoi(v[3]),K=atoi(v[4]),J=atoi(v[5]),GW=atoi(v[6]);clock_t t0=clock();
 auto out=[&](const string&n,const G&g,const string&by,const string&from,int ok,double ga){for(float z:g)if(!(z>=0&&z<=1))abort();printf("%s %llu by=%s from=%s accepted=%d gate=%.4f cpu=%.1f genome=",n.c_str(),(unsigned long long)s,by.c_str(),from.c_str(),ok,ga,(double)(clock()-t0)/CLOCKS_PER_SEC);for(float x:g)printf("%.9g,",x);printf(" # %s\n",show(g).c_str());fflush(stdout);};
 auto up=[&](const string&n,const G&by,const string&bn,const G&x,const string&xn,int stream,int m){Meta q(x,B);Rng r(mix(s,stream));G y=improve(by,q,m,r);
  double d=0;for(int w=0;w<GW;w++){u64 z=mix(mix(s,stream+5000),w)|1ull<<63;d+=episode(y,w&1,z,B,3)-episode(x,w&1,z,B,3);}d/=GW;bool ok=d>0;G g=ok?y:x;out(n,g,bn,xn,ok,d);out("raw"+n,y,bn,xn,ok,d);return g;};
 auto S=[](string a,int k){return a+to_string(k);};
 G R=prog({{RESET,1},{EVAL,.5},{KEEP,0}},8,0);out("I0",I0(),"-","-",1,0);out("HAND",HAND(),"-","-",1,0);
 vector<G>A{I0()},F{I0()};
 for(int k=1;k<=K;k++){A.push_back(up(S("A",k),A[k-1],S("A",k-1),A[k-1],S("A",k-1),k,M));F.push_back(k==1?A[1]:up(S("F",k),I0(),"I0",F[k-1],S("F",k-1),k,M));}
 for(int j=0;j<J;j++){string e="."+to_string(j);int st=100+j;
  for(int k=0;k<=K;k++)if(k==0||k==K||k==K/2)up(S("CAP",k)+e,A[k],S("A",k),I0(),"I0",st,M);
  up("CAPF"+e,F[K],S("F",K),I0(),"I0",st,M);up("CAPH"+e,HAND(),"HAND",I0(),"I0",st,M);up("CAPR"+e,R,"RANDOM",I0(),"I0",st,M);}
 up("LONG",I0(),"I0",I0(),"I0",200,(K+1)*M);printf("DONE %llu\n",(unsigned long long)s);}
