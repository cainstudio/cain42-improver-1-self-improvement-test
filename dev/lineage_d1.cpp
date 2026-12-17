// One lineage. Every upgrade spends exactly M practice episodes of B trials, plus the same fixed acceptance check, which no improver can reach.
// CAP_k : the improver of generation k upgrades the SAME original improver from the same practice stream. This is improvement capacity.
#include "meta.h"
#include <ctime>
int main(int c,char**v){u64 s=atoi(v[1]);int B=atoi(v[2]),M=atoi(v[3]),GW=60;clock_t k=clock();
 auto out=[&](const char*n,const G&g,const char*by,const char*from,int ok,double ga){printf("%s %llu by=%s from=%s accepted=%d gate=%.4f cpu=%.1f genome=",n,(unsigned long long)s,by,from,ok,ga,(double)(clock()-k)/CLOCKS_PER_SEC);for(float x:g)printf("%.9g,",x);printf(" # %s\n",show(g).c_str());fflush(stdout);};
 auto up=[&](const char*n,const G&by,const char*bn,const G&x,const char*xn,int stream,int m){Meta q(x,B);Rng r(mix(s,stream));G y=improve(by,q,m,r);
  double d=0;for(int w=0;w<GW;w++){u64 z=mix(mix(s,stream+5000),w)|1ull<<63;d+=episode(y,w&1,z,B,3)-episode(x,w&1,z,B,3);}d/=GW;bool ok=d>0;G g=ok?y:x;out(n,g,bn,xn,ok,d);return g;};
 G R=prog({{RESET,1},{EVAL,.5},{KEEP,0}},8,0);
 out("I0",I0(),"-","-",1,0);out("HAND",HAND(),"-","-",1,0);
 G A1=up("A1",I0(),"I0",I0(),"I0",1,M),A2=up("A2",A1,"A1",A1,"A1",2,M),A3=up("A3",A2,"A2",A2,"A2",3,M);       // self-improving chain
 G F2=up("F2",I0(),"I0",A1,"A1",2,M),F3=up("F3",I0(),"I0",F2,"F2",3,M);                                        // the original does every upgrade
 up("CAP0",I0(),"I0",I0(),"I0",9,M);up("CAP1",A1,"A1",I0(),"I0",9,M);up("CAP2",A2,"A2",I0(),"I0",9,M);up("CAP3",A3,"A3",I0(),"I0",9,M); // the matched test
 up("CAPF",F3,"F3",I0(),"I0",9,M);up("CAPH",HAND(),"HAND",I0(),"I0",9,M);up("CAPR",R,"RANDOM",I0(),"I0",9,M);  // controls
 up("LONG",I0(),"I0",I0(),"I0",7,3*M);printf("DONE %llu\n",(unsigned long long)s);}
