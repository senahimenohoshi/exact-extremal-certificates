#include <bits/stdc++.h>
using namespace std;
inline int edge(int i,int j,int x,int y){return max(abs(j-i), abs(x-y));}
int value(const vector<int>&p){int n=p.size(),v=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)v+=edge(i,j,p[i],p[j]);return v;}
int delta(const vector<int>& p,int i,int j){if(i>j)swap(i,j);int n=p.size(),d=0;for(int k=0;k<n;k++)if(k!=i&&k!=j){d+=edge(i,k,p[j],p[k])-edge(i,k,p[i],p[k]);d+=edge(j,k,p[i],p[k])-edge(j,k,p[j],p[k]);}return d;}
int main(int argc,char**argv){int low=argc>1?atoi(argv[1]):10, high=argc>2?atoi(argv[2]):22,batches=argc>3?atoi(argv[3]):70,steps=argc>4?atoi(argv[4]):30000;mt19937_64 rng(2026112704);uniform_real_distribution<double> unif(0.,1.);
for(int n=low;n<=high;n++){int best=-1;vector<int>arg;
for(int batch=0;batch<batches;batch++){vector<int>p(n);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),rng);int v=value(p);
for(int k=0;k<steps;k++){int i=rng()%n,j=rng()%n;if(i==j)continue;double theta=(double)k/steps;double T=2.3*pow(.008/2.3,theta);int d=delta(p,i,j);if(d>=0 || unif(rng)<exp((double)d/T)){swap(p[i],p[j]);v+=d;if(v>best){best=v;arg=p;}}}
}
cout<<n<<" "<<best<<" ";for(int x:arg)cout<<x<<",";cout<<endl;
}
}
