#include <bits/stdc++.h>
using namespace std;
const double r2=sqrt(2.0),s2=1.0/sqrt(2.0);
inline double coord(int v){return copysign(1.0+r2*abs(v), v==0?1:v);}
inline double one(int i,int ti){return max(1.0+r2*i,1.0+r2*abs(ti));}
inline double pairv(int i,int j,int ti,int tj){double a=1+r2*i,b=1+r2*j, c=(ti<0?-1:1)*(1+r2*abs(ti)),d=(tj<0?-1:1)*(1+r2*abs(tj));return s2*(max(abs(a+b),abs(c+d))+max(abs(a-b),abs(c-d)));}
double score(vector<int> const&t){int n=t.size();double s=0;for(int i=0;i<n;i++){s+=one(i,t[i]);for(int j=i+1;j<n;j++)s+=pairv(i,j,t[i],t[j]);}return s;}
double diff(vector<int> const&t,int i,int j,bool flip){int n=t.size();double dif=0;int ni=flip?-t[i]:t[j],nj=flip?t[j]:t[i];if(!flip && i>j){swap(i,j);ni=t[j];nj=t[i];}
if(flip){dif+=one(i,ni)-one(i,t[i]);for(int k=0;k<n;k++)if(k!=i)dif+=pairv(min(i,k),max(i,k),i<k?ni:t[k],i<k?t[k]:ni)-pairv(min(i,k),max(i,k),t[min(i,k)],t[max(i,k)]);}
else{dif+=one(i,ni)-one(i,t[i])+one(j,nj)-one(j,t[j]);for(int k=0;k<n;k++)if(k!=i&&k!=j){dif+=pairv(min(i,k),max(i,k),i<k?ni:t[k],i<k?t[k]:ni)-pairv(min(i,k),max(i,k),t[min(i,k)],t[max(i,k)]);dif+=pairv(min(j,k),max(j,k),j<k?nj:t[k],j<k?t[k]:nj)-pairv(min(j,k),max(j,k),t[min(j,k)],t[max(j,k)]);}dif+=pairv(i,j,ni,nj)-pairv(i,j,t[i],t[j]);}
return dif;}
int main(int argc,char**argv){int lo=argc>1?atoi(argv[1]):3,hi=argc>2?atoi(argv[2]):12,bat=argc>3?atoi(argv[3]):80, steps=argc>4?atoi(argv[4]):35000;mt19937_64 rng(20261127);uniform_real_distribution<double> uniform(0,1);
for(int n=lo;n<=hi;n++){double best=-1;vector<int>arg;for(int batch=0;batch<bat;batch++){vector<int> t(n);iota(t.begin(),t.end(),0);shuffle(t.begin(),t.end(),rng);for(int&x:t)if(rng()&1)x=-x;double cur=score(t);for(int st=0;st<steps;st++){int i=rng()%n,j=rng()%n;if(i==j)continue;bool sw=(rng()%100)<76;if(sw && i>j)swap(i,j);double df=diff(t,i,j,!sw);double temp=.7*pow(.01/.7,(double)st/steps);
if(df>0||uniform(rng)<exp(df/temp)){if(sw)swap(t[i],t[j]);else t[i]=-t[i];cur+=df;if(cur>best+1e-8){best=cur;arg=t;}}}}
double H=n+r2*n*(n-1)+(double)n*(n-1)*(2*n-1)/3;
cout<<n<<" lower="<<fixed<<setprecision(8)<<best<<" cauchy="<<r2*H<<" Q="<<n*n*n<<" witness=";for(int i:arg)cout<<i<<',';cout<<endl;
}}
