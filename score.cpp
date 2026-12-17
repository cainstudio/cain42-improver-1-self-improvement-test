// Quality of every improver in a lineage file, on evaluation worlds no improver has met. usage: score FILE B WORLDS BASE DOMAIN...
#include "meta.h"
#include <fstream>
#include <sstream>
int main(int c,char**v){ifstream f(v[1]);int B=atoi(v[2]),W=atoi(v[3]);u64 base=atoi(v[4]);string l;while(getline(f,l)){size_t p=l.find("genome=");if(p==string::npos||l.compare(0,3,"raw")==0)continue;stringstream h(l.substr(0,p)),q(l.substr(p+7));string n,s;h>>n>>s;G g;string t;while(getline(q,t,',')&&g.size()<(size_t)IDIM)g.push_back(stof(t));
 for(int i=5;i<c;i++)printf("%s %s %s %.5f\n",s.c_str(),n.c_str(),v[i],avg(quality(g,atoi(v[i]),base+stoi(s),W,B)));fflush(stdout);}}
