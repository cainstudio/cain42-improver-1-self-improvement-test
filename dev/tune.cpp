// how fast must one practice episode be, and how much do improver programs differ? (development domains 0,1 only)
#include "../study/domains.h"
#include <ctime>
double P(const G&g,int N,int B,int W,u64 s,double*ms){double a=0;clock_t k=clock();for(int w=0;w<W;w++){World q(w&1,s+w,N);Rng r(mix(s,w));a+=q.heldout(improve(g,q,B,r))-q.heldout(q.start());}if(ms)*ms=1000.*(clock()-k)/CLOCKS_PER_SEC/W;return a/W;}
int main(int c,char**v){int N=atoi(v[1]),B=atoi(v[2]);Rng r(4);double ms;G I0=prog({{BEST,0},{TWEAK1,.5},{EVAL,.5},{REPLACE,0}},2,0),H=prog({{RANK,.4},{CROSS,.4},{MOVE,.4},{TWEAKK,.4},{EVAL,.35},{DROP,.3},{EVAL,.8},{KEEP,0},{RECHECK,.5},{ADAPT,.1}},10,.8);
 printf("N %d B %d | I0 %.3f",N,B,P(I0,N,B,40,4002000,&ms));printf(" hand %.3f",P(H,N,B,40,4002000,0));vector<double>q;vector<G>g;for(int i=0;i<40;i++){G x(IDIM);for(float&z:x)z=r.u();g.push_back(x);q.push_back(P(x,N,B,10,4002000,0));}
 int b=max_element(q.begin(),q.end())-q.begin();double bb=P(g[b],N,B,40,4003000,0);sort(q.begin(),q.end());printf(" random median %.3f top10%% %.3f best, retested %.3f | %.1f ms | %s\n",q[30],q[54],bb,ms,show(g[b]).c_str());}
