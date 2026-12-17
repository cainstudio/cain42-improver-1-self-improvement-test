#include "../study/meta.h"
#include <ctime>
int main(int c,char**v){int B=atoi(v[1]),M=atoi(v[2]);u64 s=atoi(v[3]);int W=c>4?atoi(v[4]):60;clock_t k=clock();
 auto P=[&](const G&g){return (avg(quality(g,0,s,W,B))+avg(quality(g,1,s,W,B)))/2;};
 auto up=[&](const G&by,const G&x,int round){Meta q(x,B);Rng r(mix(s,100+round));return improve(by,q,M,r);};
 G a=up(I0(),I0(),1),h=up(HAND(),I0(),1);
 printf("seed %llu B %d M %d | I0 %.3f hand %.3f | I0 improved by I0 %.3f, by hand %.3f | %.0fs\n   %s\n   %s\n",(unsigned long long)s,B,M,P(I0()),P(HAND()),P(a),P(h),(double)(clock()-k)/CLOCKS_PER_SEC,show(a).c_str(),show(h).c_str());}
