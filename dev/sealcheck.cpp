// Are the sealed problems valid? Start score and the spread of random artifacts only. No improver is run here.
#include "../study/meta.h"
#include <ctime>
int main(){for(int d=2;d<5;d++){double s=0,b=0,m=0;clock_t k=clock();for(int w=0;w<12;w++){auto q=mk(d,4900+w);s+=q->heldout(q->start());Rng r(w);vector<double>v;for(int i=0;i<30;i++){G g(q->dim());for(float&x:g)x=r.u();v.push_back(q->heldout(g));}sort(v.begin(),v.end());m+=v[15];b+=v[29];}printf("kind %d: start %.3f | random artifacts median %.3f, best of 30 %.3f | %.2f us a trial\n",d,s/12,m/12,b/12,1e6*(clock()-k)/CLOCKS_PER_SEC/(12*31*(d==2?500:300)));}}
